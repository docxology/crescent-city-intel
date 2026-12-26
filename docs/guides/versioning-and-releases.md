# Versioning and releases — Crescent City Intel

The repository uses Semantic Versioning. Current version: `4.0.0`.

The version must agree in all of these files:

| File | Field |
| --- | --- |
| `package.json` | `"version": "4.0.0"` (real Bun manifest) |
| `pyproject.toml` | `[project].version = "4.0.0"` (PEP 621 mirror for the standard checker) |
| `CITATION.cff` | `version: "4.0.0"` |
| `CHANGELOG.md` | newest released heading `## [4.0.0] - 2026-12-25` |
| `docs/manuscript/config.yaml` | `paper.version: "4.0.0"` |
| `codemeta.json` | `"version": "4.0.0"` |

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
