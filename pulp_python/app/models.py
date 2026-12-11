import hashlib
import json
from logging import getLogger
from pathlib import PurePath

from aiohttp.web import json_response
from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from django.core.exceptions import ObjectDoesNotExist
from django.db import models, transaction
from django_lifecycle import (
    AFTER_UPDATE,
    BEFORE_DELETE,
    BEFORE_SAVE,
    hook,
)
from rest_framework.serializers import ValidationError

from pulpcore.plugin.models import (
    AutoAddObjPermsMixin,
    BaseModel,
    Content,
    Distribution,
    ProgressReport,
    Publication,
    Remote,
    Repository,
)
from pulpcore.plugin.repo_version_utils import (
    collect_duplicates,
    remove_duplicates,
    validate_repo_version,
)
from pulpcore.plugin.responses import ArtifactResponse
from pulpcore.plugin.util import get_domain, get_domain_pk

from .provenance import Provenance
from .utils import (
    PULL_THROUGH_PARAM,
    PYPI_LAST_SERIAL,
    PYPI_SERIAL_CONSTANT,
    artifact_to_metadata_artifact,
    artifact_to_python_content_data,
    canonicalize_name,
    clear_pull_through_entries,
    lookup_pull_through_entry,
    python_content_to_json,
    unsign_pull_through_token,
)

log = getLogger(__name__)


PACKAGE_TYPES = (
    ("bdist_dmg", "bdist_dmg"),
    ("bdist_dumb", "bdist_dumb"),
    ("bdist_egg", "bdist_egg"),
    ("bdist_msi", "bdist_msi"),
    ("bdist_rpm", "bdist_rpm"),
    ("bdist_wheel", "bdist_wheel"),
    ("bdist_wininst", "bdist_wininst"),
    ("sdist", "sdist"),
)

PLATFORMS = (
    ("windows", "windows"),
    ("macos", "macos"),
    ("freebsd", "freebsd"),
    ("linux", "linux"),
)


class PythonDistribution(Distribution, AutoAddObjPermsMixin):
    """
    Distribution for 'Python' Content.
    """

    TYPE = "python"

    allow_uploads = models.BooleanField(default=True)

    def content_handler(self, path):
        """
        Handler to serve extra, non-Artifact content for this Distribution

        Args:
            path (str): The path being requested
        Returns:
            None if there is no content to be served at path. Otherwise a
            aiohttp.web_response.Response with the content.
        """
        path = PurePath(path)
        name = None
        version = None
        domain = get_domain()
        if path.match("pypi/*/*/json"):
            version = path.parts[2]
            name = path.parts[1]
        elif path.match("pypi/*/json"):
            name = path.parts[1]
        elif len(path.parts) and path.parts[0] == "simple":
            # Keep index pages on the distribution origin so their relative links work.
            # The content handler already serves local storage directly.
            # https://github.com/pulp/pulp_python/issues/413
            # Older pulpcore versions expose only the storage class path.
            backend = getattr(domain, "storage_backend", domain.storage_class)
            if backend not in ("filesystem", "pulpcore.app.models.storage.FileSystem"):
                if self.publication or self.repository:
                    try:
                        publication = self.publication or Publication.objects.filter(
                            repository_version=self.repository.latest_version()
                        ).latest("pulp_created")
                    except ObjectDoesNotExist:
                        return None
                    if len(path.parts) == 2:
                        path = PurePath(f"simple/{canonicalize_name(path.parts[1])}")
                    rel_path = f"{path}/index.html"
                    try:
                        ca = (
                            publication.published_artifact.select_related(
                                "content_artifact",
                                "content_artifact__artifact",
                                "content_artifact__artifact__pulp_domain",
                            )
                            .get(relative_path=rel_path)
                            .content_artifact
                        )
                    except ObjectDoesNotExist:
                        return None
                    headers = {"Content-Type": "text/html"}
                    return ArtifactResponse(ca.artifact, headers=headers)

        if name:
            normalized = canonicalize_name(name)
            package_content = PythonPackageContent.objects.filter(
                pk__in=self.publication.repository_version.content, name_normalized=normalized
            )
            # TODO Change this value to the Repo's serial value when implemented
            headers = {PYPI_LAST_SERIAL: str(PYPI_SERIAL_CONSTANT)}
            if not settings.DOMAIN_ENABLED:
                domain = None
            json_body = python_content_to_json(
                self.base_path,
                package_content,
                version=version,
                domain=domain,
                repository_version=self.publication.repository_version,
            )
            if json_body:
                return json_response(json_body, headers=headers)

        return None

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        permissions = [
            ("manage_roles_pythondistribution", "Can manage roles on python distributions"),
        ]


class PythonPackageContent(Content):
    """
    A Content Type representing Python's Distribution Package.

    Core Metadata:
        https://packaging.python.org/en/latest/specifications/core-metadata/

    Release metadata (JSON API):
        https://docs.pypi.org/api/json/

    File Formats:
        https://packaging.python.org/en/latest/specifications/source-distribution-format/
        https://packaging.python.org/en/latest/specifications/binary-distribution-format/
    """

    # Core metadata
    # Version 1.0
    author = models.TextField()
    author_email = models.TextField()
    description = models.TextField()
    home_page = models.TextField()  # Deprecated in favour of Project-URL
    keywords = models.TextField()
    license = models.TextField()  # Deprecated in favour of License-Expression
    metadata_version = models.TextField()
    name = models.TextField()
    platform = models.TextField()
    summary = models.TextField()
    version = models.TextField()
    # Version 1.1
    classifiers = models.JSONField(default=list)
    download_url = models.TextField()  # Deprecated in favour of Project-URL
    supported_platform = models.TextField()
    # Version 1.2
    maintainer = models.TextField()
    maintainer_email = models.TextField()
    obsoletes_dist = models.JSONField(default=list)
    project_url = models.TextField()
    project_urls = models.JSONField(default=dict)
    provides_dist = models.JSONField(default=list)
    requires_external = models.JSONField(default=list)
    requires_dist = models.JSONField(default=list)
    requires_python = models.TextField()
    # Version 2.1
    description_content_type = models.TextField()
    provides_extras = models.JSONField(default=list)
    # Version 2.2
    dynamic = models.JSONField(default=list)
    # Version 2.4
    license_expression = models.TextField()
    license_file = models.JSONField(default=list)

    # Stored normalized name for indexed lookups
    name_normalized = models.TextField(db_index=True, default="")

    # Release metadata
    filename = models.TextField(db_index=True)
    packagetype = models.TextField(choices=PACKAGE_TYPES)
    python_version = models.TextField()
    sha256 = models.CharField(db_index=True, max_length=64)
    metadata_sha256 = models.CharField(max_length=64, null=True)
    size = models.BigIntegerField(default=0)
    # From pulpcore
    PROTECTED_FROM_RECLAIM = False
    TYPE = "python"
    _pulp_domain = models.ForeignKey("core.Domain", default=get_domain_pk, on_delete=models.PROTECT)
    repo_key_fields = ("filename",)

    @hook(BEFORE_SAVE)
    def set_name_normalized(self):
        """Pre-compute the normalized package name for indexed lookups."""
        self.name_normalized = canonicalize_name(self.name)

    @staticmethod
    def init_from_artifact_and_relative_path(artifact, relative_path):
        """Used when downloading package from pull-through cache."""
        path = PurePath(relative_path)
        data = artifact_to_python_content_data(path.name, artifact, domain=get_domain())
        artifacts = {path.name: artifact}
        if metadata_artifact := artifact_to_metadata_artifact(path.name, artifact):
            artifacts[f"{path.name}.metadata"] = metadata_artifact
        return PythonPackageContent(**data), artifacts

    def __str__(self):
        """
        Provide more useful repr information.

        Overrides Content.str to provide the distribution version and type at
        the end.

        e.g. <PythonPackageContent: shelf-reader [version] (whl)>

        """
        return "<{obj_name}: {name} [{version}] ({type})>".format(
            obj_name=self._meta.object_name,
            name=self.name,
            version=self.version,
            type=self.packagetype,
        )

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        unique_together = ("sha256", "_pulp_domain")
        permissions = [
            ("upload_python_packages", "Can upload Python packages using synchronous API."),
        ]


class PackageProvenance(Content):
    """
    PEP 740 provenance objects.
    """

    TYPE = "provenance"
    repo_key_fields = ("package_id",)

    package = models.ForeignKey(
        PythonPackageContent, on_delete=models.CASCADE, related_name="provenances"
    )
    provenance = models.JSONField(null=False)
    sha256 = models.CharField(max_length=64, null=False)

    _pulp_domain = models.ForeignKey("core.Domain", default=get_domain_pk, on_delete=models.PROTECT)

    @staticmethod
    def calculate_sha256(provenance):
        """Calculates the sha256 from the provenance."""
        provenance_json = json.dumps(provenance, sort_keys=True).encode("utf-8")
        hasher = hashlib.sha256(provenance_json)
        return hasher.hexdigest()

    @hook(BEFORE_SAVE)
    def set_sha256_hook(self):
        """Ensure that sha256 is set before saving."""
        self.sha256 = self.calculate_sha256(self.provenance)

    @property
    def as_model(self):
        return Provenance.model_validate(self.provenance)

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        unique_together = ("sha256", "_pulp_domain")


class PackageYank(Content):
    """
    A marker content type indicating a package version is yanked in a repository (PEP 592).

    Its presence in a repository version means all files for the matching
    (name_normalized, version) pair are yanked. Yank/unyank operations
    add/remove this marker, creating new repository versions.
    """

    TYPE = "python_yank"
    repo_key_fields = ("name_normalized", "version")

    name_normalized = models.TextField()
    version = models.TextField()
    yanked_reason = models.TextField(default="")

    _pulp_domain = models.ForeignKey("core.Domain", default=get_domain_pk, on_delete=models.PROTECT)

    def __str__(self):
        return f"<{self._meta.object_name}: {self.name_normalized} [{self.version}]>"

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        unique_together = ("name_normalized", "version", "yanked_reason", "_pulp_domain")


class PythonPublication(Publication, AutoAddObjPermsMixin):
    """
    A Publication for PythonContent.
    """

    TYPE = "python"

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        permissions = [
            ("manage_roles_pythonpublication", "Can manage roles on python publications"),
        ]


class PythonRemote(Remote, AutoAddObjPermsMixin):
    """
    A Remote for Python Content.

    Fields:

        prereleases (models.BooleanField): Whether to sync pre-release versions of packages.
    """

    TYPE = "python"
    DEFAULT_DOWNLOAD_CONCURRENCY = 10
    prereleases = models.BooleanField(default=False)
    includes = models.JSONField(default=list)
    excludes = models.JSONField(default=list)
    package_types = ArrayField(
        models.CharField(max_length=15, blank=True), choices=PACKAGE_TYPES, default=list
    )
    keep_latest_packages = models.IntegerField(default=0)
    exclude_platforms = ArrayField(
        models.CharField(max_length=10, blank=True), choices=PLATFORMS, default=list
    )
    provenance = models.BooleanField(default=False)
    vulnerabilities = models.BooleanField(default=False)

    def get_remote_artifact_url(self, relative_path=None, request=None):
        """Get url for remote_artifact, content app requests need a stored or signed entry."""
        if request is None:
            return super().get_remote_artifact_url(relative_path)
        filename = PurePath(relative_path or "").name
        if token := request.query.get(PULL_THROUGH_PARAM):
            # pip adds ".metadata" to the end of the url (the token) instead of the url path
            if token.endswith(".metadata"):
                token = token.removesuffix(".metadata")
                if not filename.endswith(".metadata"):
                    filename = f"{filename}.metadata"
                    setattr(self, "_real_relative_path", filename)
            resolved = unsign_pull_through_token(self, token, filename)
        else:
            resolved = lookup_pull_through_entry(self, filename)
        if resolved:
            url, sha256 = resolved
            if sha256:
                self.__dict__.setdefault("_pull_through_digests", {})[url] = sha256
            return url
        return None

    def get_remote_artifact_content_type(self, relative_path=None):
        """Return PythonPackageContent, except for metadata artifacts."""
        if hasattr(self, "_real_relative_path"):
            relative_path = getattr(self, "_real_relative_path")
        if relative_path and relative_path.endswith(".metadata"):
            return None
        return PythonPackageContent

    def get_downloader(self, remote_artifact=None, url=None, download_factory=None, **kwargs):
        """Validate pull-through downloads against the sha256 from their pull-through entry."""
        digests = self.__dict__.get("_pull_through_digests", {})
        if remote_artifact and not remote_artifact.sha256:
            remote_artifact.sha256 = digests.get(remote_artifact.url)
        return super().get_downloader(
            remote_artifact=remote_artifact, url=url, download_factory=download_factory, **kwargs
        )

    @hook(AFTER_UPDATE, when_any=["url", "includes", "excludes"], has_changed=True)
    def invalidate_pull_through_cache(self):
        """Rebuild the pull-through simple pages and entries when the files they list change."""

        def invalidate():
            self.invalidate_cache()
            clear_pull_through_entries(self.pk)

        transaction.on_commit(invalidate)

    @hook(BEFORE_DELETE)
    def clear_pull_through_cache(self):
        """Drop the pull-through entries of a deleted remote."""
        # The pk is cleared on delete before the transaction commits
        remote_pk = self.pk
        transaction.on_commit(lambda: clear_pull_through_entries(remote_pk))

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        permissions = [
            ("manage_roles_pythonremote", "Can manage roles on python remotes"),
        ]


class PythonRepository(Repository, AutoAddObjPermsMixin):
    """
    Repository for "python" content.
    """

    TYPE = "python"
    CONTENT_TYPES = [PythonPackageContent, PackageProvenance, PackageYank]
    REMOTE_TYPES = [PythonRemote]
    PULL_THROUGH_SUPPORTED = True

    autopublish = models.BooleanField(default=False)
    allow_package_substitution = models.BooleanField(default=True)
    error_on_reject = models.BooleanField(default=True)

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
        permissions = [
            ("sync_pythonrepository", "Can start a sync task"),
            ("modify_pythonrepository", "Can modify content of the repository"),
            ("manage_roles_pythonrepository", "Can manage roles on python repositories"),
            ("repair_pythonrepository", "Can repair repository versions"),
        ]

    def on_new_version(self, version):
        """
        Called when new repository versions are created.

        Args:
            version: The new repository version
        """
        super().on_new_version(version)

        # avoid circular import issues
        from pulp_python.app import tasks

        if self.autopublish:
            tasks.publish(repository_version_pk=version.pk)

    def finalize_new_version(self, new_version):
        """
        Remove duplicate packages that have the same filename.

        Enforces package substitution and blocklist policies on newly added content.
        When error_on_reject is True (default), a ValidationError is raised and the version
        fails. When False, rejected packages are skipped and recorded in a progress report.
        """
        if not self.allow_package_substitution:
            self._check_for_package_substitution(new_version)
        self._check_blocklist(new_version)
        remove_duplicates(new_version)
        validate_repo_version(new_version)

    def _check_for_package_substitution(self, new_version):
        """
        Handle packages that would replace existing packages with the same filename but a
        different sha256 checksum.

        When error_on_reject is True, raise a ValidationError. When False, remove the
        newly added conflicting packages from the version and record them in a progress report.
        """
        qs = PythonPackageContent.objects.filter(pk__in=new_version.content)
        duplicates = collect_duplicates(qs, ("filename",))
        if not duplicates:
            return

        if self.error_on_reject:
            raise ValidationError(
                "Found duplicate packages being added with the same filename but different "
                "checksums. To allow this, set 'allow_package_substitution' to True on the "
                f"repository. Conflicting packages: {duplicates}"
            )

        added_content = PythonPackageContent.objects.filter(
            pk__in=new_version.added(base_version=new_version.base_version)
        )
        added_pks = {str(pkg.pk): pkg.filename for pkg in added_content.only("pk", "filename")}
        to_remove_pks = []
        messages = []
        # Skip every newly added package in a conflicting filename group, including when
        # multiple new packages share a filename and none of them remain in the version.
        for dup in duplicates:
            for pk in dup.duplicate_pks:
                if pk in added_pks:
                    to_remove_pks.append(pk)
                    messages.append(f"{added_pks[pk]} ({pk})")

        if to_remove_pks:
            new_version.remove_content(PythonPackageContent.objects.filter(pk__in=to_remove_pks))
            self._report_rejected_packages(
                messages,
                message="Skipping packages rejected by package substitution policy",
                code="python.reject.substitution",
            )

    def _check_blocklist(self, new_version):
        """
        Check newly added content in a repository version against the blocklist.

        When error_on_reject is True, raise a ValidationError. When False, remove the
        blocklisted packages from the version and record them in a progress report.
        """
        added_content = PythonPackageContent.objects.filter(
            pk__in=new_version.added(base_version=new_version.base_version)
        ).only("pk", "filename", "name_normalized", "version")
        if not added_content.exists():
            return

        blocked = self.find_blocklisted_packages(added_content)
        if not blocked:
            return

        if self.error_on_reject:
            raise ValidationError(
                "Blocklisted packages cannot be added to this repository: {}".format(
                    ", ".join(pkg.filename for pkg in blocked)
                )
            )

        new_version.remove_content(
            PythonPackageContent.objects.filter(pk__in=[p.pk for p in blocked])
        )
        self._report_rejected_packages(
            [f"{pkg.filename} ({pkg.pk})" for pkg in blocked],
            message="Skipping packages rejected by blocklist policy",
            code="python.reject.blocklist",
        )

    def find_blocklisted_packages(self, packages):
        """
        Return the packages from `packages` that match a blocklist entry.
        """
        entries = list(PythonBlocklistEntry.objects.filter(repository=self))
        if not entries:
            return []

        blocked = []
        for pkg in packages:
            for entry in entries:
                if entry.filename and entry.filename == pkg.filename:
                    blocked.append(pkg)
                    break
                if entry.name == pkg.name_normalized:
                    if not entry.version or entry.version == pkg.version:
                        blocked.append(pkg)
                        break
        return blocked

    def _report_rejected_packages(self, details, message, code):
        """
        Record skipped packages in a task progress report.
        """
        log.info("%s (%s package(s))", message, len(details))
        with ProgressReport(
            message=message,
            code=code,
            total=len(details),
            suffix="; ".join(details),
        ) as pb:
            pb.increase_by(len(details))


class PythonBlocklistEntry(BaseModel):
    """
    An entry in a PythonRepository's package blocklist.

    Blocklist entries prevent packages from being added to the repository.
    Entries can match by package `name` (all versions), package `name` + `version`,
    or exact `filename`. Exactly one of `name` or `filename` must be provided.
    """

    name = models.TextField(null=True, default=None)
    version = models.TextField(null=True, default=None)
    filename = models.TextField(null=True, default=None)
    added_by = models.TextField(default="")
    repository = models.ForeignKey(
        PythonRepository, on_delete=models.CASCADE, related_name="blocklist_entries"
    )

    def __str__(self):
        if self.filename:
            return f"<{self._meta.object_name}: {self.filename}>"
        return f"<{self._meta.object_name}: {self.name} [{self.version or 'all'}]>"

    class Meta:
        default_related_name = "%(app_label)s_%(model_name)s"
