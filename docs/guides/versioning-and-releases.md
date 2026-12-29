# Versioning and releases — Crescent City Intel

New development uses calendar versioning (`YYYY.MM.DD[.N]`).
The candidate version is `2026.12.29`. The [4.0.0 release](../releases/v4.0.0.md)
keeps its publication date of December 25, 2026.

The version must agree in all of these files:

| File | Field |
| --- | --- |
| `package.json` | `"version": "2026.12.29"` (real Bun manifest) |
| `pyproject.toml` | `[project].version = "2026.12.29"` (PEP 621 mirror for the standard checker) |
| `CITATION.cff` | `version: "2026.12.29"` |
| `CHANGELOG.md` | first numbered heading `## [2026.12.29] (planned)` |
| `docs/manuscript/config.yaml` | `paper.version: "2026.12.29"` |
| `codemeta.json` | `"version": "2026.12.29"` |

License: the repository content is released under `CC-BY-SA-4.0` (see
`LICENSE`, `package.json`, `pyproject.toml`, `CITATION.cff`, and
`codemeta.json`). Public municipal source material retains its own rights.

Check consistency with:

```bash
python scripts/check_versioning.py
```

Before release: run the checks in [../verification.md](../verification.md),
add release notes under `docs/releases/`, update `CHANGELOG.md`, and tag only
with maintainer authorization. Never move or delete tags or minted DOIs.
