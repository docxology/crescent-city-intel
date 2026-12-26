# Verification guide — Crescent City Intel

Run the repository checks from a clean checkout:

```bash
bun install --frozen-lockfile
bun test tests/
python -m pytest -q tests/test_repository_contract.py
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
python scripts/check_versioning.py
bun run validate
```

Record both the exact command and observed outcome in the PR or release note.
See [docs/verification.md](../verification.md) for the maintained verification
record and what each check proves.
