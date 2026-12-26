# Setup and quickstart — Crescent City Intel

Follow the installation and operations section in
[docs/operations.md](../operations.md) and [README.md](../../README.md).

```bash
bun install --frozen-lockfile
bun test tests/
python -m pip install pytest pyyaml
python -m pytest -q tests/test_repository_contract.py
bun run validate
```

See [docs/verification.md](../verification.md) for the full validation record
and [getting-started.md](getting-started.md) for requirements.
