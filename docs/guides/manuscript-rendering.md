# Manuscript rendering — Crescent City Intel

The deployment manuscript under `docs/manuscript/` is the regional evidence
report for the accepted municipal edition. `config.yaml` declares the paper
metadata and the ordered `files`:

1. `00_abstract.md`
2. `01_context.md`
3. `02_methods.md`
4. `03_snapshot.md`
5. `04_limits.md`
6. `99_references.md`

`references.bib` holds the three cited sources (`ecode360crescent`,
`regionintelruntime`, `nist1804`), `evidence.json` records the counts computed
from the public seed, and `figures/sections-per-article.png` with
`figure_registry.json` records the histogram figure.

## Offline standard render

```bash
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
```

This writes `output/manuscript/_combined_manuscript.md`,
`output/manuscript/manuscript.html`, and a deterministic
`output/manuscript/render_manifest.json`. Output is ignored and never
hand-edited.

## Pinned Template deployment render

The full combined PDF/HTML build uses the pinned Template stages documented in
[../manuscript/README.md](../manuscript/README.md) (uv + Pandoc +
pandoc-crossref + XeLaTeX). It uses the saved figure and recorded edition and
requires neither live regional data nor a model service.
