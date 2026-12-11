from pulp_glue.python.context import (
    PulpPythonDistributionContext,
    PulpPythonPublicationContext,
    PulpPythonRepositoryContext,
)

from pulpcore.plugin.replica import Replicator

from pulp_python.app.models import PythonDistribution, PythonRemote, PythonRepository
from pulp_python.app.tasks import sync as python_sync


class PythonReplicator(Replicator):
    repository_ctx_cls = PulpPythonRepositoryContext
    distribution_ctx_cls = PulpPythonDistributionContext
    publication_ctx_cls = PulpPythonPublicationContext
    app_label = "python"
    remote_model_cls = PythonRemote
    repository_model_cls = PythonRepository
    distribution_model_cls = PythonDistribution
    distribution_serializer_name = "PythonDistributionSerializer"
    repository_serializer_name = "PythonRepositorySerializer"
    remote_model_serializer_name = "PythonRemoteSerializer"
    sync_task = python_sync

    def remote_extra_fields(self, upstream_distribution, **kwargs):
        fields = super().remote_extra_fields(upstream_distribution, **kwargs)
        # This could be dangerous since python remotes are default 'on_demand'
        # Upstream sources could be entirely 'on_demand' and this replicator policy would heavily
        # strain the upstream Pulp.
        fields.update({"policy": "immediate", "prereleases": True})
        return fields

    def url(self, upstream_distribution):
        # Ignore distributions that are only pull-through
        repo, pub = upstream_distribution["repository"], upstream_distribution["publication"]
        repo_ver = upstream_distribution.get("repository_version")
        if repo or pub or repo_ver:
            return super().url(upstream_distribution)

        return None

    def repository_extra_fields(self, remote, **kwargs):
        fields = super().repository_extra_fields(remote, **kwargs)
        fields.update({"autopublish": False})
        return fields

    def sync_params(self, repository, remote):
        return {"remote_pk": str(remote.pk), "repository_pk": str(repository.pk), "mirror": True}


REPLICATION_ORDER = [PythonReplicator]
