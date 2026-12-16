# Changelog

[//]: # (You should *NOT* be adding new change log entries to this file, this)
[//]: # (file is managed by towncrier. You *may* edit previous change logs to)
[//]: # (fix problems like typo corrections or such.)
[//]: # (To add a new change log entry, please see the contributing docs.)
[//]: # (WARNING: Don't drop the towncrier directive!)

[//]: # (towncrier release notes start)

## 3.38.3 (2026-12-15) {: #3.38.3 }

#### Bugfixes {: #3.38.3-bugfix }

- Preserved Python package index delivery when the storage implementation changes.

---

## 3.38.2 (2026-11-25) {: #3.38.2 }

#### Bugfixes {: #3.38.2-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. Refresh cached simple index pages to replace old unsigned links. CVE-2026-126984

---

## 3.38.1 (2026-11-19) {: #3.38.1 }

#### Bugfixes {: #3.38.1-bugfix }

- Pull-through simple pages now show the remote's upload time for files already cached in the repository, instead of the time they were cached, and mark them yanked when the remote has yanked them.
  [#1371](https://github.com/pulp/pulp_python/issues/1371)

---

## 3.38.0 (2026-11-02) {: #3.38.0 }

#### Features {: #3.38.0-feature }

- Added custom (non-PEP 740) support for verifying attestations signed with a per-domain public key configured via `ATTESTATION_VERIFICATION_KEYS`.
  [#1340](https://github.com/pulp/pulp_python/issues/1340)

#### Bugfixes {: #3.38.0-bugfix }

- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871
- Remote include and exclude ranges accept matching prerelease versions without deprecation warnings.

---

## 3.37.1 (2026-10-08) {: #3.37.1 }

#### Bugfixes {: #3.37.1-bugfix }

- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.37.0 (2026-10-07) {: #3.37.0 }

#### Features {: #3.37.0-feature }

- Added a `vulnerabilities` field to the PyPI JSON API, populated from OSV scan reports. Remotes can opt in to scan the new repository version after sync.
  [#1360](https://github.com/pulp/pulp_python/issues/1360)
- Updated minimum required python version to >=3.12.
- Upgraded Bandersnatch to 8.0. Full-index syncs now list packages from either the JSON or HTML representation of the Simple API.

#### Bugfixes {: #3.37.0-bugfix }

- Prefer the PyPI Simple API JSON response when clients such as pip and uv advertise JSON alongside HTML.
  [#1370](https://github.com/pulp/pulp_python/issues/1370)
- RSS feeds now reflect the most recently added file for each release, produce unique guids when content is updated, and support up to 500 entries in `updates.xml`.
  [#1374](https://github.com/pulp/pulp_python/issues/1374)
- RSS feed GUIDs are now stable when additional platform wheels arrive for the same release. GUIDs only change when a new PEP 427 build tag is introduced, preventing feed readers from showing duplicate entries for multi-architecture builds.
  [#1381](https://github.com/pulp/pulp_python/issues/1381)
- Fixed the Integrity API evaluating the entire repository's content query before filtering.

---

## 3.36.8 (2026-12-15) {: #3.36.8 }

#### Bugfixes {: #3.36.8-bugfix }

- Preserved Python package index delivery when the storage implementation changes.

---

## 3.36.7 (2026-11-25) {: #3.36.7 }

#### Bugfixes {: #3.36.7-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. Refresh cached simple index pages to replace old unsigned links. CVE-2026-126984

---

## 3.36.6 (2026-11-19) {: #3.36.6 }

#### Bugfixes {: #3.36.6-bugfix }

- Pull-through simple pages now show the remote's upload time for files already cached in the repository, instead of the time they were cached, and mark them yanked when the remote has yanked them.
  [#1371](https://github.com/pulp/pulp_python/issues/1371)

---

## 3.36.5 (2026-11-02) {: #3.36.5 }

#### Bugfixes {: #3.36.5-bugfix }

- Remote include and exclude ranges accept matching prerelease versions without deprecation warnings.

---

## 3.36.4 (2026-10-08) {: #3.36.4 }

#### Bugfixes {: #3.36.4-bugfix }

- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.36.3 (2026-10-07) {: #3.36.3 }

#### Bugfixes {: #3.36.3-bugfix }

- RSS feed GUIDs are now stable when additional platform wheels arrive for the same release. GUIDs only change when a new PEP 427 build tag is introduced, preventing feed readers from showing duplicate entries for multi-architecture builds.
  [#1381](https://github.com/pulp/pulp_python/issues/1381)
- Fixed the Integrity API evaluating the entire repository's content query before filtering.

---

## 3.36.2 (2026-09-10) {: #3.36.2 }

#### Bugfixes {: #3.36.2-bugfix }

- RSS feeds now reflect the most recently added file for each release, produce unique guids when content is updated, and support up to 500 entries in `updates.xml`.
  [#1374](https://github.com/pulp/pulp_python/issues/1374)

---

## 3.36.1 (2026-09-09) {: #3.36.1 }

#### Bugfixes {: #3.36.1-bugfix }

- Prefer the PyPI Simple API JSON response when clients such as pip and uv advertise JSON alongside HTML.
  [#1370](https://github.com/pulp/pulp_python/issues/1370)

---

## 3.36.0 (2026-09-03) {: #3.36.0 }

#### Features {: #3.36.0-feature }

- Added PyPI-compatible RSS feeds on Python distributions at `rss/updates.xml`, `rss/packages.xml`, and `rss/project/<name>/releases.xml`.
  [#1320](https://github.com/pulp/pulp_python/issues/1320)

#### Misc {: #3.36.0-misc }

- [#1352](https://github.com/pulp/pulp_python/issues/1352)

---

## 3.35.0 (2026-08-26) {: #3.35.0 }

#### Features {: #3.35.0-feature }

- Added conditional request support (`Last-Modified` / `If-Modified-Since` and `ETag` / `If-None-Match`) to the Simple API and JSON Metadata API for improved cache efficiency.
  [#1338](https://github.com/pulp/pulp_python/issues/1338)

---

## 3.34.0 (2026-08-18) {: #3.34.0 }

#### Features {: #3.34.0-feature }

- Added an `error_on_reject` boolean field to PythonRepository (default: `True`). When `False`, packages rejected by the blocklist or package substitution policies are skipped instead of failing the entire repository version.
  [#1278](https://github.com/pulp/pulp_python/issues/1278)

---

## 3.33.0 (2026-08-07) {: #3.33.0 }

#### Features {: #3.33.0-feature }

- Added yank support (PEP 592).
  [#1270](https://github.com/pulp/pulp_python/issues/1270)
- Added `version_specifier` filter to package content API for PEP 440 version matching.
  [#1277](https://github.com/pulp/pulp_python/issues/1277)
- Added support for uploading packages with Core Metadata 2.5 via twine.
  [#1321](https://github.com/pulp/pulp_python/issues/1321)

#### Bugfixes {: #3.33.0-bugfix }

- Fixed Simple API cache incorrectly serving JSON responses for HTML requests when clients used `?format=json`.
  [#1302](https://github.com/pulp/pulp_python/issues/1302)

---

## 3.32.1 (2026-07-29) {: #3.32.1 }

#### Bugfixes {: #3.32.1-bugfix }

- Fixed Simple API cache incorrectly serving JSON responses for HTML requests when clients used `?format=json`.
  [#1302](https://github.com/pulp/pulp_python/issues/1302)

---

## 3.32.0 (2026-07-21) {: #3.32.0 }

#### Features {: #3.32.0-feature }

- Added server-side caching and HTTP cache headers (`Cache-Control`, `ETag`) to Simple API responses.
  [#1254](https://github.com/pulp/pulp_python/issues/1254)

#### Bugfixes {: #3.32.0-bugfix }

- Fixed a bug where the `python_version` field was not parsed correctly when Pulp workers had hyphens in their name.
- Fixed provenance sync failing when syncing Pulp-created attestations that use a `Pulp User` publisher.

---

## 3.31.2 (2026-07-15) {: #3.31.2 }

#### Bugfixes {: #3.31.2-bugfix }

- Fixed provenance sync failing when syncing Pulp-created attestations that use a `Pulp User` publisher.

---

## 3.31.1 (2026-06-30) {: #3.31.1 }

#### Bugfixes {: #3.31.1-bugfix }

- Fixed a bug where the `python_version` field was not parsed correctly when Pulp workers had hyphens in their name.

---

## 3.31.0 (2026-06-09) {: #3.31.0 }

#### Features {: #3.31.0-feature }

- Add more Pulp Exceptions.

#### Bugfixes {: #3.31.0-bugfix }

- Fixed `upload_time` in Simple and JSON APIs to reflect repository addition time instead of content creation time.
  [#1232](https://github.com/pulp/pulp_python/issues/1232)
- Fixed blocklist entries API to support `isnull` filter lookup on `version` to uniquely identify name-only entries.
  [#1238](https://github.com/pulp/pulp_python/issues/1238)
- Optimized `upload_time` lookups in Simple and JSON APIs.
  [#1242](https://github.com/pulp/pulp_python/issues/1242)
- Optimized `provenance` lookups in Simple API.
  [#1243](https://github.com/pulp/pulp_python/issues/1243)

---

## 3.30.3 (2026-06-05) {: #3.30.3 }

#### Bugfixes {: #3.30.3-bugfix }

- Optimized `upload_time` lookups in Simple and JSON APIs.
  [#1242](https://github.com/pulp/pulp_python/issues/1242)
- Optimized `provenance` lookups in Simple API.
  [#1243](https://github.com/pulp/pulp_python/issues/1243)

---

## 3.30.2 (2026-05-19) {: #3.30.2 }

#### Bugfixes {: #3.30.2-bugfix }

- Fixed blocklist entries API to support `isnull` filter lookup on `version` to uniquely identify name-only entries.
  [#1238](https://github.com/pulp/pulp_python/issues/1238)

---

## 3.30.1 (2026-05-19) {: #3.30.1 }

#### Bugfixes {: #3.30.1-bugfix }

- Fixed `upload_time` in Simple and JSON APIs to reflect repository addition time instead of content creation time.
  [#1232](https://github.com/pulp/pulp_python/issues/1232)

---

## 3.30.0 (2026-05-13) {: #3.30.0 }

#### Features {: #3.30.0-feature }

- Added filtering by `name`, `version`, and `filename` to the blocklist entries API endpoint.
  [#1229](https://github.com/pulp/pulp_python/issues/1229)

#### Deprecations and Removals {: #3.30.0-removal }

- Deprecated the `repair-python-metadata` management command in favor of the repository `repair_metadata` task.
  [#1207](https://github.com/pulp/pulp_python/issues/1207)

---

## 3.29.0 (2026-04-17) {: #3.29.0 }

#### Features {: #3.29.0-feature }

- Added repository-specific package blocklist.
  [#1166](https://github.com/pulp/pulp_python/issues/1166)

#### Bugfixes {: #3.29.0-bugfix }

- Fixed "Worker has gone missing" errors during repair_metadata on large repositories (1000+ packages) by reducing peak memory consumption.
  [#1188](https://github.com/pulp/pulp_python/issues/1188)
- Support "atomic" replications in pulpcore 3.107

---

## 3.28.2 (2026-04-14) {: #3.28.2 }

#### Bugfixes {: #3.28.2-bugfix }

- Fixed "Worker has gone missing" errors during repair_metadata on large repositories (1000+ packages) by reducing peak memory consumption.
  [#1188](https://github.com/pulp/pulp_python/issues/1188)

---

## 3.28.1 (2026-04-01) {: #3.28.1 }

#### Bugfixes {: #3.28.1-bugfix }

- Support "atomic" replications in pulpcore 3.107

---

## 3.28.0 (2026-03-27) {: #3.28.0 }

#### Features {: #3.28.0-feature }

- Added the name_normalized field to PythonPackageContent model with a database index to replace
  runtime regex normalization, reducing database load for package name lookups.
  [#1159](https://github.com/pulp/pulp_python/issues/1159)
- Added a new `allow_package_substitution` boolean field to PythonRepository (default: True).
  When set to False, any new repository version that would implicitly replace existing content
  with content that has the same filename but a different sha256 checksum is rejected. This
  applies to all repository version creation paths including uploads, modify, and sync. Content
  with a matching checksum is allowed through idempotently.
  [#1162](https://github.com/pulp/pulp_python/issues/1162)
- Added new setting PYPI_PATH_PREFIX to allow for customizing the path prefix for the PyPI API.

---

## 3.27.10 (2026-11-25) {: #3.27.10 }

#### Bugfixes {: #3.27.10-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. CVE-2026-126984

---

## 3.27.9 (2026-11-16) {: #3.27.9 }

No significant changes.

---

## 3.27.8 (2026-11-02) {: #3.27.8 }

#### Bugfixes {: #3.27.8-bugfix }

- Remote include and exclude ranges accept matching prerelease versions without deprecation warnings.

---

## 3.27.7 (2026-10-08) {: #3.27.7 }

#### Bugfixes {: #3.27.7-bugfix }

- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.27.6 (2026-07-16) {: #3.27.6 }

#### Bugfixes {: #3.27.6-bugfix }

- Fixed provenance sync failing when syncing Pulp-created attestations that use a `Pulp User` publisher.

---

## 3.27.5 (2026-06-30) {: #3.27.5 }

#### Bugfixes {: #3.27.5-bugfix }

- Fixed a bug where the `python_version` field was not parsed correctly when Pulp workers had hyphens in their name.

---

## 3.27.4 (2026-06-05) {: #3.27.4 }

#### Bugfixes {: #3.27.4-bugfix }

- Optimized `upload_time` lookups in Simple and JSON APIs.
  [#1242](https://github.com/pulp/pulp_python/issues/1242)
- Optimized `provenance` lookups in Simple API.
  [#1243](https://github.com/pulp/pulp_python/issues/1243)

---

## 3.27.3 (2026-05-19) {: #3.27.3 }

#### Bugfixes {: #3.27.3-bugfix }

- Fixed `upload_time` in Simple and JSON APIs to reflect repository addition time instead of content creation time.
  [#1232](https://github.com/pulp/pulp_python/issues/1232)

---

## 3.27.2 (2026-04-14) {: #3.27.2 }

#### Bugfixes {: #3.27.2-bugfix }

- Fixed "Worker has gone missing" errors during repair_metadata on large repositories (1000+ packages) by reducing peak memory consumption.
  [#1188](https://github.com/pulp/pulp_python/issues/1188)

---

## 3.27.1 (2026-04-01) {: #3.27.1 }

#### Bugfixes {: #3.27.1-bugfix }

- Support "atomic" replications in pulpcore 3.107

---

## 3.27.0 (2026-03-17) {: #3.27.0 }

#### Bugfixes {: #3.27.0-bugfix }

- Fixed sync issue where non https URLs were not allowed.

#### Deprecations and Removals {: #3.27.0-removal }

- Deprecated publications and added documentation for migrating off of them.
  [#1000](https://github.com/pulp/pulp_python/issues/1000)

---

## 3.26.1 (2026-03-10) {: #3.26.1 }

#### Bugfixes {: #3.26.1-bugfix }

- Fixed sync issue where non https URLs were not allowed.

---

## 3.26.0 (2026-02-26) {: #3.26.0 }

#### Features {: #3.26.0-feature }

- Added support for recreating and fixing metadata files to `repair_metadata` endpoint.
  [#1099](https://github.com/pulp/pulp_python/issues/1099)

#### Bugfixes {: #3.26.0-bugfix }

- Fixed edge case where metadata file did not match wheel metadata.
  [#1101](https://github.com/pulp/pulp_python/issues/1101)

---

## 3.25.1 (2026-02-16) {: #3.25.1 }

#### Bugfixes {: #3.25.1-bugfix }

- Fixed edge case where metadata file did not match wheel metadata.
  [#1101](https://github.com/pulp/pulp_python/issues/1101)

---

## 3.25.0 (2026-02-10) {: #3.25.0 }

#### Features {: #3.25.0-feature }

- Added the `contains` filter to `name` and `author` fields for the Content endpoint.
  [#1096](https://github.com/pulp/pulp_python/issues/1096)

#### Bugfixes {: #3.25.0-bugfix }

- Fixed pull-through caching failing for packages with bad names.
  [#1040](https://github.com/pulp/pulp_python/issues/1040)
- Changed migration 19 to reset package's metadata_sha256 to null. This field will be fixed in a later release.
  [#1071](https://github.com/pulp/pulp_python/issues/1071)
- Fixed pull-through PEP 658 metadata not being served correctly for certain tools.
  [#1083](https://github.com/pulp/pulp_python/issues/1083)
- Fixed pull-through PEP 658 metadata not being saved correctly with the package.
  [#1087](https://github.com/pulp/pulp_python/issues/1087)

---

## 3.24.2 (2026-02-06) {: #3.24.2 }

#### Bugfixes {: #3.24.2-bugfix }

- Fixed pull-through caching failing for packages with bad names.
  [#1040](https://github.com/pulp/pulp_python/issues/1040)
- Fixed pull-through PEP 658 metadata not being served correctly for certain tools.
  [#1083](https://github.com/pulp/pulp_python/issues/1083)
- Fixed pull-through PEP 658 metadata not being saved correctly with the package.
  [#1087](https://github.com/pulp/pulp_python/issues/1087)

---

## 3.24.1 (2026-01-22) {: #3.24.1 }

#### Bugfixes {: #3.24.1-bugfix }

- Changed migration 19 to reset package's metadata_sha256 to null. This field will be fixed in a later release.
  [#1071](https://github.com/pulp/pulp_python/issues/1071)

---

## 3.24.0 (2026-01-20) {: #3.24.0 }

#### Features {: #3.24.0-feature }

- Added core metadata to Simple API (PEP 714)
  [#997](https://github.com/pulp/pulp_python/issues/997)
- Added data-requires-python to Simple HTML API.
  [#1054](https://github.com/pulp/pulp_python/issues/1054)

#### Bugfixes {: #3.24.0-bugfix }

- Fixed migration error in 0019_create_missing_metadata_artifacts.
  [#1067](https://github.com/pulp/pulp_python/issues/1067)

---

## 3.23.1 (2026-01-20) {: #3.23.1 }

#### Bugfixes {: #3.23.1-bugfix }

- Fixed migration error in 0019_create_missing_metadata_artifacts.
  [#1067](https://github.com/pulp/pulp_python/issues/1067)

---

## 3.23.0 (2026-01-06) {: #3.23.0 }

#### Features {: #3.23.0-feature }

- Added exposure of metadata file to Simple API (PEP 658)
  [#1047](https://github.com/pulp/pulp_python/issues/1047)
- Bump pulpcore upperbound to <3.115.

#### Bugfixes {: #3.23.0-bugfix }

- Fixed edge-case migration error in 0017_pythonpackagecontent_size.
  [#1042](https://github.com/pulp/pulp_python/issues/1042)
- Added missing Provenance content `package` and `sha256` filters.

---

## 3.22.2 (2026-01-06) {: #3.22.2 }

#### Bugfixes {: #3.22.2-bugfix }

- Added missing Provenance content `package` and `sha256` filters.

---

## 3.22.1 (2025-12-10) {: #3.22.1 }

#### Bugfixes {: #3.22.1-bugfix }

- Fixed edge-case migration error in 0017_pythonpackagecontent_size.
  [#1042](https://github.com/pulp/pulp_python/issues/1042)

---

## 3.22.0 (2025-12-09) {: #3.22.0 }

#### Features {: #3.22.0-feature }

- Added attestations field to package upload that will create a PEP 740 Provenance object for that content.
  [#984](https://github.com/pulp/pulp_python/issues/984)
- Added the ability to upload PEP 740 Provenance files to repositories.

#### Bugfixes {: #3.22.0-bugfix }

- Added some sanity validation checks to twine upload endpoint.

---

## 3.21.0 (2025-11-18) {: #3.21.0 }

#### Features {: #3.21.0-feature }

- Added ability to serve a specific repository version of a PyPI index.
  [#982](https://github.com/pulp/pulp_python/issues/982)
- Implemented PEP 700 support, adding `versions`, `size` and `upload-time` to the Simple JSON API.
  [#996](https://github.com/pulp/pulp_python/issues/996)
- Added the new /scan endpoint to the RepositoryVersion viewset to generate vulnerability reports.
  [#1012](https://github.com/pulp/pulp_python/issues/1012)

#### Bugfixes {: #3.21.0-bugfix }

- Fixed pull-through caching not checking the repository if package was not present on remote.
  [#1004](https://github.com/pulp/pulp_python/issues/1004)

---

## 3.20.1 (2025-11-18) {: #3.20.1 }

#### Bugfixes {: #3.20.1-bugfix }

- Fixed pull-through caching not checking the repository if package was not present on remote.
  [#1004](https://github.com/pulp/pulp_python/issues/1004)

---

## 3.20.0 (2025-11-07) {: #3.20.0 }

#### Features {: #3.20.0-feature }

- Added JSON-based Simple API (PEP 691).
  [#625](https://github.com/pulp/pulp_python/issues/625)
- Updated tasks to always return JSON-serializable value.
  [#972](https://github.com/pulp/pulp_python/issues/972)

#### Bugfixes {: #3.20.0-bugfix }

- Fixed publication error when package's dists contain differing versions of its name.
  [#907](https://github.com/pulp/pulp_python/issues/907)

---

## 3.19.8 (2026-11-25) {: #3.19.8 }

#### Bugfixes {: #3.19.8-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. CVE-2026-126984

---

## 3.19.7 (2026-11-16) {: #3.19.7 }

No significant changes.

---

## 3.19.6 (2026-11-02) {: #3.19.6 }

#### Bugfixes {: #3.19.6-bugfix }

- Remote include and exclude ranges accept matching prerelease versions without deprecation warnings.

---

## 3.19.5 (2026-10-08) {: #3.19.5 }

#### Bugfixes {: #3.19.5-bugfix }

- Fixed quoting mistake in simple html detail pages that can lead to a possible XSS attack.
- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.19.4 (2026-06-30) {: #3.19.4 }

#### Bugfixes {: #3.19.4-bugfix }

- Fixed a bug where the `python_version` field was not parsed correctly when Pulp workers had hyphens in their name.

---

## 3.19.3 (2026-05-04) {: #3.19.3 }

#### Bugfixes {: #3.19.3-bugfix }

- Fixed pull-through caching not checking the repository if package was not present on remote.
  [#1004](https://github.com/pulp/pulp_python/issues/1004)
- Fixed pull-through caching failing for packages with bad names.
  [#1040](https://github.com/pulp/pulp_python/issues/1040)

---

## 3.19.2 (2026-04-28) {: #3.19.2 }

No significant changes.

---

## 3.19.1 (2025-09-14) {: #3.19.1 }

#### Bugfixes {: #3.19.1-bugfix }

- Fixed publication error when package's dists contain differing versions of its name.
  [#907](https://github.com/pulp/pulp_python/issues/907)

---

## 3.19.0 (2025-08-26) {: #3.19.0 }

#### Features {: #3.19.0-feature }

- Added a synchronous upload API.
  [#933](https://github.com/pulp/pulp_python/issues/933)

---

## 3.18.0 (2025-08-13) {: #3.18.0 }

#### Features {: #3.18.0-feature }

- Bump pulpcore upperbound to <3.100. pulp_python is now a Python >=3.11 project.

#### Bugfixes {: #3.18.0-bugfix }

- Fixed PYTHON_GROUP_UPLOADS failing when domains are turned on.
  [#929](https://github.com/pulp/pulp_python/issues/929)

#### Improved Documentation {: #3.18.0-doc }

- Updated docs for adding/removing repository content to handle duplicate filenames.
  [#927](https://github.com/pulp/pulp_python/issues/927)

---

## 3.17.1 (2025-08-12) {: #3.17.1 }

#### Bugfixes {: #3.17.1-bugfix }

- Fixed PYTHON_GROUP_UPLOADS failing when domains are turned on.
  [#929](https://github.com/pulp/pulp_python/issues/929)

---

## 3.17.0 (2025-07-23) {: #3.17.0 }

#### Features {: #3.17.0-feature }

- Added full support for the latest core metadata (up to 2.4).
  [#689](https://github.com/pulp/pulp_python/issues/689)

---

## 3.16.0 (2025-06-10) {: #3.16.0 }

#### Features {: #3.16.0-feature }

- Added support for on-demand content to `repair_metadata` endpoint.
  [#849](https://github.com/pulp/pulp_python/issues/849)

#### Bugfixes {: #3.16.0-bugfix }

- Fixed pull-through caching not working for indexes that use relative URLs.
  [#842](https://github.com/pulp/pulp_python/issues/842)

---

## 3.15.1 (2025-06-10) {: #3.15.1 }

#### Bugfixes {: #3.15.1-bugfix }

- Fixed pull-through caching not working for indexes that use relative URLs.
  [#842](https://github.com/pulp/pulp_python/issues/842)

---

## 3.15.0 (2025-05-13) {: #3.15.0 }

#### Features {: #3.15.0-feature }

- Added new `repair_metadata` endpoint to `Repository` for fixing packages' metadata.
  [#805](https://github.com/pulp/pulp_python/issues/805)

---

## 3.14.0 (2025-04-10) {: #3.14.0 }

#### Features {: #3.14.0-feature }

- Pull-through caching now respects the include/exclude filters on the upstream remote.
  [#706](https://github.com/pulp/pulp_python/issues/706)
- Added support for automatically saving pull-through content to a repository.
  Requires pulpcore 3.74 or later.
  [#815](https://github.com/pulp/pulp_python/issues/815)

#### Bugfixes {: #3.14.0-bugfix }

- Fixed a proxy sync regression introduced in 3.13.0.

#### Misc {: #3.14.0-misc }

- [#809](https://github.com/pulp/pulp_python/issues/809)

---

## 3.13.9 (2026-11-25) {: #3.13.9 }

#### Bugfixes {: #3.13.9-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. CVE-2026-126984

---

## 3.13.8 (2026-10-08) {: #3.13.8 }

#### Bugfixes {: #3.13.8-bugfix }

- Fixed quoting mistake in simple html detail pages that can lead to a possible XSS attack.
- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.13.7 (2026-06-30) {: #3.13.7 }

#### Bugfixes {: #3.13.7-bugfix }

- Fixed a bug where the `python_version` field was not parsed correctly when Pulp workers had hyphens in their name.

---

## 3.13.6 (2026-04-01) {: #3.13.6 }

#### Bugfixes {: #3.13.6-bugfix }

- Support "atomic" replications in pulpcore 3.107

---

## 3.13.5 (2025-04-23) {: #3.13.5 }

No significant changes.

---

## 3.13.4 (2025-04-10) {: #3.13.4 }

#### Misc {: #3.13.4-misc }

- [#809](https://github.com/pulp/pulp_python/issues/809)

---

## 3.13.3 (2025-04-07) {: #3.13.3 }

#### Bugfixes {: #3.13.3-bugfix }

- Fixed a proxy sync regression introduced in 3.13.0.

---

## 3.13.2 (2025-02-20) {: #3.13.2 }

#### Misc {: #3.13.2-misc }

- 

---

## 3.13.1 (2025-02-11) {: #3.13.1 }

No significant changes.

---

## 3.13.0 (2025-02-05) {: #3.13.0 }

#### Features {: #3.13.0-feature }

- Added pulpcore 3.70 compatibility

#### Bugfixes {: #3.13.0-bugfix }

- Fixed uploads not supporting packages using metadata spec 2.3
  [#682](https://github.com/pulp/pulp_python/issues/682)
- Fixed the `package_types` filter breaking other remote filters.
  [#691](https://github.com/pulp/pulp_python/issues/691)
- Fixed package name normalization issue preventing syncing packages with "." or "_" in their names.
  [#716](https://github.com/pulp/pulp_python/issues/716)
- Fixed replicate failing on upstream on-demand repositories
  [#718](https://github.com/pulp/pulp_python/issues/718)
- Fixed `requires_python` field not being properly set on package upload.

  Run the new `pulpcore-manager repair-python-metadata` command with repositories containing affected
  packages to repair their metadata.
  [#773](https://github.com/pulp/pulp_python/issues/773)
- Fixed the JSONField specification so it doesn't break ruby bindings.
  See context [here](https://github.com/pulp/pulp_rpm/issues/3639).

#### Misc {: #3.13.0-misc }

- [#774](https://github.com/pulp/pulp_python/issues/774)

---

## 3.12.11 (2026-11-25) {: #3.12.11 }

#### Bugfixes {: #3.12.11-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. CVE-2026-126984

---

## 3.12.10 (2026-10-08) {: #3.12.10 }

#### Bugfixes {: #3.12.10-bugfix }

- Fixed quoting mistake in simple html detail pages that can lead to a possible XSS attack.
- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.12.9 (2026-04-01) {: #3.12.9 }

#### Bugfixes {: #3.12.9-bugfix }

- Support "atomic" replications in pulpcore 3.107

---

## 3.12.8 (2025-11-18) {: #3.12.8 }

No significant changes.

---

## 3.12.7 (2025-07-23) {: #3.12.7 }

No significant changes.

---

## 3.12.6 (2025-02-26) {: #3.12.6 }

#### Misc {: #3.12.6-misc }

- 

---

## 3.12.5 (2024-10-25) {: #3.12.5 }

#### Bugfixes {: #3.12.5-bugfix }

- Fixed the JSONField specification so it doesn't break ruby bindings.
  See context [here](https://github.com/pulp/pulp_rpm/issues/3639).

---

## 3.12.4 (2024-10-14) {: #3.12.4 }

#### Bugfixes {: #3.12.4-bugfix }

- Fixed replicate failing on upstream on-demand repositories
  [#718](https://github.com/pulp/pulp_python/issues/718)

---

## 3.12.3 (2024-08-26) {: #3.12.3 }

#### Bugfixes {: #3.12.3-bugfix }

- Fixed uploads not supporting packages using metadata spec 2.3
  [#682](https://github.com/pulp/pulp_python/issues/682)

---

## 3.12.2 (2024-08-21) {: #3.12.2 }

#### Bugfixes {: #3.12.2-bugfix }

- Fixed package name normalization issue preventing syncing packages with "." or "_" in their names.
  [#716](https://github.com/pulp/pulp_python/issues/716)

---

## 3.12.1 (2024-06-27) {: #3.12.1 }

#### Bugfixes {: #3.12.1-bugfix }

- Fixed the `package_types` filter breaking other remote filters.
  [#691](https://github.com/pulp/pulp_python/issues/691)

---

## 3.12.0 (2024-06-25) {: #3.12.0 }

#### Features {: #3.12.0-feature }

- Added RBAC support.
  [#399](https://github.com/pulp/pulp_python/issues/399)
- Added Pulp replication support for Python distributions.
  [#648](https://github.com/pulp/pulp_python/issues/648)
- Added Domain support.
  [#668](https://github.com/pulp/pulp_python/issues/668)

#### Bugfixes {: #3.12.0-bugfix }

- Fixed tls_validation not being disabled when set to false on the remote.
  [#653](https://github.com/pulp/pulp_python/issues/653)

#### Deprecations and Removals {: #3.12.0-removal }

- Raised the minimum `pulpcore` bound to `>=3.49` and dropped support for `python 3.8`.
  [#pulpcore](https://github.com/pulp/pulp_python/issues/pulpcore)

#### Misc {: #3.12.0-misc }

- 

---

## 3.11.10 (2026-11-25) {: #3.11.10 }

#### Bugfixes {: #3.11.10-bugfix }

- Fixed uploads to the PyPI endpoint failing when Pulp stores artifacts in Google Cloud Storage.
- Pull-through downloads now require signed package links and use the upstream SHA-256 when available. CVE-2026-126984

---

## 3.11.9 (2026-10-08) {: #3.11.9 }

#### Bugfixes {: #3.11.9-bugfix }

- Fixed quoting mistake in simple html detail pages that can lead to a possible XSS attack.
- Fixed quoting mistake in simple html index pages that can lead to a possible XSS attack given a carefully crafted package name. CVE-2026-103871

---

## 3.11.8 (2026-04-21) {: #3.11.8 }

No significant changes.

---

## 3.11.7 (2025-11-18) {: #3.11.7 }

No significant changes.

---

## 3.11.6 (2025-07-23) {: #3.11.6 }

No significant changes.

---

## 3.11.5 (2025-04-15) {: #3.11.5 }

No significant changes.

---

## 3.11.4 (2025-02-20) {: #3.11.4 }

#### Bugfixes {: #3.11.4-bugfix }

- Fixed the JSONField specification so it doesn't break ruby bindings.
  See context [here](https://github.com/pulp/pulp_rpm/issues/3639).

#### Misc {: #3.11.4-misc }

- 

---

## 3.11.3 (2024-08-21) {: #3.11.3 }

#### Bugfixes {: #3.11.3-bugfix }

- Fixed uploads not supporting packages using metadata spec 2.3
  [#682](https://github.com/pulp/pulp_python/issues/682)
- Fixed package name normalization issue preventing syncing packages with "." or "_" in their names.
  [#716](https://github.com/pulp/pulp_python/issues/716)

---

## 3.11.2 (2024-06-27) {: #3.11.2 }

#### Bugfixes {: #3.11.2-bugfix }

- Fixed the `package_types` filter breaking other remote filters.
  [#691](https://github.com/pulp/pulp_python/issues/691)

---

## 3.11.1 (2024-04-11) {: #3.11.1 }

### Bugfixes

-   Fixed tls_validation not being disabled when set to false on the remote.
    [#653](https://github.com/pulp/pulp_python/issues/653)

---

## 3.11.0 (2023-11-08) {: #3.11.0 }

### Features

-   Added pulpcore 3.40 compatibility.
-   Added import export support of python content.
    [#579](https://github.com/pulp/pulp_python/issues/579)

---

## 3.10.2 (2025-11-18) {: #3.10.2 }

No significant changes

---

## 3.10.1 (2025-07-23) {: #3.10.1 }

### Bugfixes

-   Fixed tls_validation not being disabled when set to false on the remote.
    [#653](https://github.com/pulp/pulp_python/issues/653)
-   Fixed uploads not supporting packages using metadata spec 2.3
    [#682](https://github.com/pulp/pulp_python/issues/682)
-   Fixed the `package_types` filter breaking other remote filters.
    [#691](https://github.com/pulp/pulp_python/issues/691)
-   Fixed package name normalization issue preventing syncing packages with "." or "_" in their names.
    [#716](https://github.com/pulp/pulp_python/issues/716)
-   Fixed the JSONField specification so it doesn't break ruby bindings.
    See context [here](https://github.com/pulp/pulp_rpm/issues/3639).

---

## 3.10.0 (2023-05-17) {: #3.10.0 }

### Features

-   Added compatibility for pulpcore 3.25, pulpcore support is now >=3.25,<3.40.
    [#605](https://github.com/pulp/pulp_python/issues/605)

---

## 3.9.0 (2023-03-17) {: #3.9.0 }

### Features

-   Added version filter to package list endpoint.
    [#577](https://github.com/pulp/pulp_python/issues/577)
-   Allow duplicate uploads to return existing packages instead of erring.
    [#590](https://github.com/pulp/pulp_python/issues/590)

### Bugfixes

-   Fixed pull-through caching ignoring remote proxy settings.
    [#553](https://github.com/pulp/pulp_python/issues/553)
-   Changed includes and excludes openapi schema to report as array of strings instead of object.
    [#576](https://github.com/pulp/pulp_python/issues/576)
-   Fixed syncing ignoring remote proxy.
    [#581](https://github.com/pulp/pulp_python/issues/581)
-   Fixed duplicate operationID for generated PyPI simple endpoints schema.
    [#594](https://github.com/pulp/pulp_python/issues/594)

---

## 3.8.0 (2022-12-19) {: #3.8.0 }

### Bugfixes

-   Fixed syncing failing when using bandersnatch 5.3.0
    [#554](https://github.com/pulp/pulp_python/issues/554)
-   Prevent .netrc file from being read on syncs.
    [#566](https://github.com/pulp/pulp_python/issues/566)
-   Fix 500 error when pip installing using object storage.
    [#572](https://github.com/pulp/pulp_python/issues/572)

### Improved Documentation

-   Documented `pulp_python` specific settings.
    [#571](https://github.com/pulp/pulp_python/issues/571)

---

## 3.7.3 (2022-10-06) {: #3.7.3 }

### Bugfixes

-   Prevent .netrc file from being read on syncs.
    [#566](https://github.com/pulp/pulp_python/issues/566)

---

## 3.7.2 (2022-08-04) {: #3.7.2 }

### Bugfixes

-   Fixed syncing failing when using bandersnatch 5.3.0
    [#554](https://github.com/pulp/pulp_python/issues/554)

---

## 3.7.1 (2022-06-29) {: #3.7.1 }

No significant changes.

---

## 3.7.0 (2022-06-22) {: #3.7.0 }

### Features

-   Added ability to fully sync repositories that don't support the PyPI XMLRPC endpoints. Full Pulp-to-Pulp syncing is now available.
    [#462](https://github.com/pulp/pulp_python/issues/462)

### Bugfixes

-   Ensured temporary package uploads are written to worker's directory instead of /tmp.
    [#505](https://github.com/pulp/pulp_python/issues/505)

### Misc

-   [#503](https://github.com/pulp/pulp_python/issues/503)

---

## 3.6.1 (2022-08-19) {: #3.6.1 }

### Bugfixes

-   Fixed syncing failing when using bandersnatch 5.3.0
    [#554](https://github.com/pulp/pulp_python/issues/554)

---

## 3.6.0 (2021-12-15) {: #3.6.0 }

### Features

-   `pulp_python` now supports pull-through caching. Add a remote to a distribution to enable this feature.
    [#381](https://github.com/pulp/pulp_python/issues/381)
-   Enable Azure support
    [#458](https://github.com/pulp/pulp_python/issues/458)

### Bugfixes

-   Fixed proxy url not being passed during sync
    [#433](https://github.com/pulp/pulp_python/issues/433)
-   Changed the use of `dispatch` to match the signature from pulpcore>=3.15.
    [#443](https://github.com/pulp/pulp_python/issues/443)
-   Fixed package name normalization issue preventing installing packages with "." or "_" in their names.
    [#467](https://github.com/pulp/pulp_python/issues/467)

---

## 3.5.2 (2021-10-05) {: #3.5.2 }

### Bugfixes

-   Fixed proxy url not being passed during sync
    (backported from #445)
    [#436](https://github.com/pulp/pulp_python/issues/436)
-   Changed the use of `dispatch` to match the signature from pulpcore>=3.15.
    (backported from #443)
    [#446](https://github.com/pulp/pulp_python/issues/446)

---

## 3.5.1 (2021-09-10) {: #3.5.1 }

### Bugfixes

-   Fixed proxy url not being passed during sync
    (backported from #433)
    [#436](https://github.com/pulp/pulp_python/issues/436)

---

## 3.5.0 (2021-08-30) {: #3.5.0 }

### Features

-   Python package content can now be filtered by their sha256
    [#404](https://github.com/pulp/pulp_python/issues/404)
-   Added new setting `PYPI_API_HOSTNAME` that is used to form a distribution's `base_url`. Defaults to the machine's FQDN.
    [#412](https://github.com/pulp/pulp_python/issues/412)
-   Enabled reclaim disk feature provided by pulpcore 3.15+.
    [#425](https://github.com/pulp/pulp_python/issues/425)

### Bugfixes

-   Fixed twine upload failing when using remote storage backends
    [#400](https://github.com/pulp/pulp_python/issues/400)
-   Fixed improper metadata serving when using publications with S3 storage
    [#413](https://github.com/pulp/pulp_python/issues/413)

### Deprecations and Removals

-   Dropped support for Python < 3.8.
    [#402](https://github.com/pulp/pulp_python/issues/402)

### Misc

-   [#408](https://github.com/pulp/pulp_python/issues/408), [#427](https://github.com/pulp/pulp_python/issues/427)

---

## 3.4.1 (2021-08-24) {: #3.4.1 }

### Features

-   Python package content can now be filtered by their sha256
    (backported from #404)
    [#419](https://github.com/pulp/pulp_python/issues/419)

### Bugfixes

-   Fixed improper metadata serving when using publications with S3 storage
    (backported from #413)
    [#418](https://github.com/pulp/pulp_python/issues/418)
-   Fixed twine upload failing when using remote storage backends
    (backported from #400)
    [#420](https://github.com/pulp/pulp_python/issues/420)

---

## 3.4.0 (2021-06-17) {: #3.4.0 }

### Features

-   Added `twine` (and other similar Python tools) package upload support
    [#342](https://github.com/pulp/pulp_python/issues/342)
-   PyPI endpoints are now available at `/pypi/{base_path}/`
    [#376](https://github.com/pulp/pulp_python/issues/376)
-   Changed the global uniqueness constraint for `PythonPackageContent` to its sha256 digest
    [#380](https://github.com/pulp/pulp_python/issues/380)

### Bugfixes

-   Added missing fields to PyPI live JSON API to be compliant with core metadata version 2.1
    [#352](https://github.com/pulp/pulp_python/issues/352)
-   Fixed sync to use default concurrency (10) when download_concurrency was not specified
    [#391](https://github.com/pulp/pulp_python/issues/391)

---

## 3.3.0 (2021-05-27) {: #3.3.0 }

### Features

-   Add support for automatic publishing and distributing.
    [#365](https://github.com/pulp/pulp_python/issues/365)

### Bugfixes

-   Fixed publications publishing more content than was in the repository
    [#362](https://github.com/pulp/pulp_python/issues/362)

### Improved Documentation

-   Update syntax in doc for cli repository content add command
    [#368](https://github.com/pulp/pulp_python/issues/368)

### Misc

-   [#347](https://github.com/pulp/pulp_python/issues/347), [#360](https://github.com/pulp/pulp_python/issues/360), [#371](https://github.com/pulp/pulp_python/issues/371)

---

## 3.2.0 (2021-04-14) {: #3.2.0 }

### Features

-   Added new sync filter keep_latest_packages to specify how many latest versions of packages to sync
    [#339](https://github.com/pulp/pulp_python/issues/339)
-   Added new sync filters package_types and exclude_platforms to specify package types to sync
    [#341](https://github.com/pulp/pulp_python/issues/341)

### Misc

-   [#354](https://github.com/pulp/pulp_python/issues/354)

---

## 3.1.0 (2021-03-12) {: #3.1.0 }

### Features

-   Python content can now be filtered by requires_python
    [#3629](https://pulp.plan.io/issues/3629)

### Improved Documentation

-   Updated workflows to use Pulp CLI commands
    [#8364](https://pulp.plan.io/issues/8364)

---

## 3.0.0 (2021-01-12) {: #3.0.0 }

### Bugfixes

-   Remote proxy settings are now passed to Bandersnatch while syncing
    [#7864](https://pulp.plan.io/issues/7864)

### Improved Documentation

-   Added bullet list of Python Plugin features and a tech preview page for new experimental features
    [#7628](https://pulp.plan.io/issues/7628)

---

## 3.0.0b12 (2020-11-05)

### Features

-   Pulp Python can now fully mirror all packages from PyPi
    [#985](https://pulp.plan.io/issues/985)
-   Implemented PyPi's json API at content endpoint '/pypi/{package-name}/json'. Pulp can now perform basic syncing on other Pulp Python instances.
    [#2886](https://pulp.plan.io/issues/2886)
-   Pulp Python now uses Bandersnatch to perform syncing and filtering of package metadata
    [#6930](https://pulp.plan.io/issues/6930)

### Bugfixes

-   Sync now includes python package's classifiers in the content unit
    [#3627](https://pulp.plan.io/issues/3627)
-   Policy can now be specified when creating a remote from a Bandersnatch config
    [#7331](https://pulp.plan.io/issues/7331)
-   Includes/excludes/prereleases fields are now properly set in a remote from Bandersnatch config
    [#7392](https://pulp.plan.io/issues/7392)

### Improved Documentation

-   Fixed makemigrations commands in the install docs
    [#5386](https://pulp.plan.io/issues/5386)

### Misc

-   [#6875](https://pulp.plan.io/issues/6875), [#7401](https://pulp.plan.io/issues/7401)

---

## 3.0.0b11 (2020-08-18)

Compatibility update for pulpcore 3.6

---

## 3.0.0b10 (2020-08-05)

### Features

-   Added a new endpoint to remotes "/from_bandersnatch" that allows for Python remote creation from a Bandersnatch config file.
    [#6929](https://pulp.plan.io/issues/6929)

### Bugfixes

-   Including requirements.txt on MANIFEST.in
    [#6891](https://pulp.plan.io/issues/6891)
-   Updating API to not return publications that aren't complete.
    [#6987](https://pulp.plan.io/issues/6987)
-   Fixed an issue that prevented 'on_demand' content from being published.
    [#7128](https://pulp.plan.io/issues/7128)

### Improved Documentation

-   Change the commands for publication and distribution on the publish workflow to use their respective scripts already defined in _scripts.
    [#6877](https://pulp.plan.io/issues/6877)
-   Updated sync.sh, publication.sh and distribution.sh in docs/_scripts to reference wait_until_task_finished function from base.sh
    [#6918](https://pulp.plan.io/issues/6918)

---

## 3.0.0b9 (2020-06-01)

### Features

-   Add upload functionality to the python contents endpoints.
    [#5464](https://pulp.plan.io/issues/5464)

### Bugfixes

-   Fixed the 500 error returned by the OpenAPI schema endpoint.
    [#5452](https://pulp.plan.io/issues/5452)

### Improved Documentation

-   Change the prefix of Pulp services from pulp-* to pulpcore-*
    [#4554](https://pulp.plan.io/issues/4554)
-   Added "python/python/" to fix two commands in repo.sh, fixed export command in sync.sh
    [#6790](https://pulp.plan.io/issues/6790)
-   ﻿Added "index.html" to the relative_path field for both project_metadata and index_metadata. Added a "/" to fix the link in the simple_index_template.
    [#6792](https://pulp.plan.io/issues/6792)
-   Updated the workflow documentation for upload.html. Fixed the workflow commands and added more details to the instructions.
    [#6854](https://pulp.plan.io/issues/6854)

### Deprecations and Removals

-   Change _id, _created, _last_updated, _href to pulp_id, pulp_created, pulp_last_updated, pulp_href
    [#5457](https://pulp.plan.io/issues/5457)

-   Remove "_" from _versions_href, _latest_version_href
    [#5548](https://pulp.plan.io/issues/5548)

-   Removing base field: _type .
    [#5550](https://pulp.plan.io/issues/5550)

-   Sync is no longer available at the {remote_href}/sync/ repository={repo_href} endpoint. Instead, use POST {repo_href}/sync/ remote={remote_href}.

    Creating / listing / editing / deleting python repositories is now performed on /pulp/api/v3/python/python/ instead of /pulp/api/v3/repositories/. Only python content can be present in a python repository, and only a python repository can hold python content.
    [#5625](https://pulp.plan.io/issues/5625)

### Misc

-   [#remotetests](https://pulp.plan.io/issues/remotetests), [#4681](https://pulp.plan.io/issues/4681), [#4682](https://pulp.plan.io/issues/4682), [#5304](https://pulp.plan.io/issues/5304), [#5471](https://pulp.plan.io/issues/5471), [#5580](https://pulp.plan.io/issues/5580), [#5701](https://pulp.plan.io/issues/5701)

---

## 3.0.0b8 (2019-09-16)

### Misc

-   [#4681](https://pulp.plan.io/issues/4681)

---

## 3.0.0b7 (2019-08-01)

### Features

-   Users can upload a file to create content and optionally add to a repo in one step known as
    one-shot upload
    [#4396](https://pulp.plan.io/issues/4396)
-   Override the Remote's serializer to allow policy='on_demand' and policy='streamed'.
    [#4990](https://pulp.plan.io/issues/4990)

### Improved Documentation

-   Switch to using [towncrier](https://github.com/hawkowl/towncrier) for better release notes.
    [#4875](https://pulp.plan.io/issues/4875)

---
