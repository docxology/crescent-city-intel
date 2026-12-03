# Maintain the Crescent City deployment manuscript

- Edit the numbered sources and [bibliography](references.bib) here. Check
  [methods](02_methods.md) and [snapshot findings](03_snapshot.md) against the
  [accepted edition](../edition.md) and the [edition summary](evidence.json).
  Carry the edition identity and verification date into revised claims.
- Reconcile changes to edition counts with the [public projection](../../pages-data/crescent-city-code.json),
  [verification report](../../pages-data/verification-report.json), and
  [publication input receipt](../../pages-data/publication-input.json).
  Keep source article and section units, including retained reserved and
  repealed entries. Keep the [histogram](figures/sections-per-article.png)
  and its [registry entry](figure_registry.json) tied to the same edition.
- Use the [manuscript render instructions](README.md) to stage the retained
  evidence and figure and run the pinned Template stages 03 and 04.
  Check the combined PDF, HTML, validation report, and current rendered
  provenance. The shared regional `manuscript:check` command targets the
  regional engine's reference manuscript.
- Use the [consumer acceptance workflow](../../.github/workflows/validate.yml)
  for public input closure and Pages export checks.
