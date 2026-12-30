# Verification record — Crescent City Intel

Run these checks from a clean checkout on the exact commit under review.

## 1. Consumer tests and static publication gates (Bun)

```bash
bun install --frozen-lockfile
bun test tests/
bun run validate
bun run pages:export
bun run pages:validate -- .pages
```

- `bun test tests/` runs `tests/consumer.test.ts` (installed shared package
  admits the `crescent-city` profile and rejects crossed policies) and
  `tests/publication_contract.test.ts` (deployment paths in `region.json`,
  civic `id` and policy `profileId` matching `crescent-city`, package scripts,
  manuscript metadata, docs index, and release metadata).
- `bun run validate` runs type checking, the shared regional validation gate,
  and the Bun test suite.
- `bun run pages:export` builds the static site from the tracked reviewed seed
  in `pages-data/`; `bun run pages:validate -- .pages` validates the generated
  output. Neither refreshes live municipal sources.

## 2. Manuscript and public-seed contract tests (Python)

```bash
python -m pip install pytest pyyaml
python -m pytest -q tests/test_repository_contract.py
```

- `tests/test_repository_contract.py` verifies the required standard docs,
  manuscript sections and BibTeX keys, figure registry, the SHA-256 and byte
  lengths in `pages-data/publication-input.json`, agreement between the
  projection, manifest, verification report, and
  `docs/manuscript/evidence.json` (245 articles, 2,206 sections, median 6,
  range 0–112, four empty-text section records), and version/license
  consistency (`2026.12.29`, `CC-BY-SA-4.0`).

## 3. Manuscript validate, render, and verify (offline)

```bash
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
```

Rendered output goes to `output/manuscript/` (ignored, regenerable) with a
deterministic `render_manifest.json`. The `--check` run confirms sources and
outputs match the manifest digests. The deployment-specific Template pipeline
(Pandoc + XeLaTeX) is documented in
[docs/manuscript/README.md](manuscript/README.md).

## 4. Version consistency and repository compliance

```bash
python scripts/check_versioning.py
python -m pip install pyyaml
git clone --quiet https://github.com/docxology/template_docxology_public.git /tmp/template_docxology_public
python /tmp/template_docxology_public/scripts/check_compliance.py --root .
```

`check_versioning.py` checks that `2026.12.29` agrees across `pyproject.toml`,
`CITATION.cff`, and the newest `CHANGELOG.md` heading. The compliance audit
checks the docxology public-repository standard and should report all required
checks passing (only the optional Python package layout warning is expected,
because this is a Bun/TypeScript repository whose real manifest is
`package.json`, documented in `compliance_profile.yaml`).

## Continuous integration

`.github/workflows/validate.yml` runs the Bun consumer acceptance and Pages
export gates. `.github/workflows/compliance.yml` runs the Bun tests, the Python
contract tests, manuscript validation/render/check, version consistency, and
the repository compliance audit with SHA-pinned actions.

## Recording results

- Run the commands above on the exact commit under review.
- Record exact commands and results in PR descriptions and
  [CHANGELOG.md](changelog.md).
- Keep documentation links valid and release metadata consistent across
  `pyproject.toml`/`package.json`, `CITATION.cff`, `CHANGELOG.md` and
  `codemeta.json`.
