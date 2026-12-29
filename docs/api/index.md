# API index — Crescent City Intel

Version `2026.12.29`. This repository is a Bun/TypeScript deployment consumer of
the pinned `region-intel` runtime; it does not publish a Python package. The
public interfaces are documented in [README.md](README.md):

| Interface | Location | Contract |
| --- | --- | --- |
| Command entry point / aliases | `scripts/region.ts`, `package.json` scripts | Forwards arguments to the pinned `region-intel` `runRegionalCli` with this checkout as `root`; defaults to `status` with no command. |
| Deployment configuration | `region.json`, `region.candidate.json`, `configs/` | `region-deployment/v1` binding civic profile, regional policy, monitored source roster, and output/public-seed roots. |
| Consumer tests | `tests/consumer.test.ts`, `tests/publication_contract.test.ts` | Installed-package identity admission, cross-region policy rejection, metadata and docs contracts. |
| Public seed and receipts | `pages-data/` | Reviewed municipal projection (`crescent-city-code.json`), `manifest.json`, `toc.json`, `verification-report.json`, `publication-input.json`, and derived records. |
| Deployment manuscript | `docs/manuscript/` | Sections listed in `config.yaml`, `references.bib`, evidence, and figure registry. |
| Standard verification | `scripts/render_manuscript.py`, `scripts/check_versioning.py`, `tests/test_repository_contract.py` | Offline manuscript render/check, version consistency, and seed/manuscript contract tests. |

See [docs/verification.md](../verification.md) for exact commands and expected
results, and the pinned
[region-intel API reference](https://github.com/docxology/region-intel/blob/51b18faeec1454e80a533795c6e3859eaeb5fc9b/docs/api-reference.md)
for the shared TypeScript and service contracts.
