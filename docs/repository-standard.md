# Repository standard compliance — Crescent City Intel

This repository follows the docxology public-repository standard described in
`docxology/template_docxology_public` (`compliance_profile.yaml`, version 0.1.0).

## Status

- Required layout: `docs/`, `docs/manuscript/`, `docs/api/`, `docs/guides/`,
  `tests/`, `.github/workflows/`.
- Release metadata: `README.md`, `LICENSE` (CC-BY-SA-4.0), `CITATION.cff`,
  `CHANGELOG.md`, `AGENTS.md`, `CONTRIBUTING.md`, package manifests.
- Verification: see [verification.md](verification.md).

## Equivalent manifest mapping (Bun/TypeScript)

This is a Bun/TypeScript repository: `package.json` and `bun.lock` are the real
runtime package manifest and lockfile, and `bun test tests/` is the primary
consumer/publication suite. So that the Python-based standard checker can
verify version and license consistency uniformly across the fleet,
`pyproject.toml` is kept as a PEP 621 metadata mirror with no runtime
dependencies:

| `package.json` | `pyproject.toml` |
| --- | --- |
| `name: "crescent-city-intel"` | `[project].name = "crescent-city-intel"` |
| `version: "2026.12.29"` | `[project].version = "2026.12.29"` |
| `license: "CC-BY-SA-4.0"` | `[project].license = "CC-BY-SA-4.0"` |
| `description` | `[project].description` |

The mapping is declared in `compliance_profile.yaml`. Python tests under
`tests/test_repository_contract.py` check the real seed outputs and manuscript
contract in addition to the Bun tests in `tests/*.test.ts`.

## Deviations/notes

- There is no Python package under `src/<package>/__init__.py`; the standard
  checker emits a non-blocking recommended warning for this.
- `docs/manuscript/README.md` additionally documents the pinned Template
  pipeline used for the full combined PDF build; `scripts/render_manuscript.py`
  provides the offline standard validation/render with a deterministic
  manifest.
