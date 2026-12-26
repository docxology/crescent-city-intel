# Contributing to Crescent City Intel

1. Read [AGENTS.md](AGENTS.md), [README.md](README.md), and
   [docs/repository-standard.md](docs/repository-standard.md).
2. Create a focused branch from `main` in an isolated Git worktree.
3. Implementation belongs in `docxology/region-intel`; this repository owns
   regional configuration, the reviewed public seed in `pages-data/`, tests,
   docs, and the deployment manuscript. Never copy shared methods here.
4. Use Bun and the frozen lockfile (`bun install --frozen-lockfile`).
5. Keep code, docs, manuscript sections, tests, and [CHANGELOG.md](CHANGELOG.md)
   in sync. If manuscript counts or figures change, re-verify against
   `pages-data/crescent-city-code.json`, `verification-report.json`, and
   `publication-input.json` as described in `docs/manuscript/AGENTS.md`.
6. Run the verification commands in
   [docs/verification.md](docs/verification.md) — both `bun test tests/` and
   `python -m pytest -q tests/test_repository_contract.py`, plus manuscript
   render/check and `bun run validate`.
7. Open a pull request with problem, change, and validation evidence. Required
   CI checks must pass; do not bypass gates.

## Review expectations

- Keep documentation links resolvable from the repository tree.
- Preserve the reviewed public seed and release artifacts unless the change
  explicitly updates and re-verifies them through the documented procedure.
- Do not commit generated caches, build output, secrets or private data.
- Cite and license contributions consistently with [CITATION.cff](CITATION.cff)
  and [LICENSE](LICENSE) (CC-BY-SA-4.0).
