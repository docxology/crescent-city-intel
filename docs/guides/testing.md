# Testing — Crescent City Intel

Two suites live under `tests/`:

| Suite | Command | What it checks |
| --- | --- | --- |
| Bun consumer and publication tests | `bun test tests/` | `tests/consumer.test.ts` loads the pinned `region-intel` deployment, accepts the `crescent-city` profile, and rejects crossed policies; `tests/publication_contract.test.ts` checks regional identity, package scripts, manuscript metadata, docs index, and release metadata. |
| Python repository and seed contract tests | `python -m pytest -q tests/test_repository_contract.py` | Required standard docs; manuscript sections, BibTeX keys, figure registry; receipt digests and byte lengths in `pages-data/`; projection/manifest/report/evidence count agreement (245 articles, 2,206 sections); version and license consistency. |

The Python tests read the tracked seed in `pages-data/` directly (~10 MB);
they are offline, deterministic, and do not mock the artifacts under test.

CI: `.github/workflows/validate.yml` runs the Bun acceptance and Pages export
gates; `.github/workflows/compliance.yml` runs both test suites, manuscript
validation/rendering, version checking, and the repository compliance audit.
