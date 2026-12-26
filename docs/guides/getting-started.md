# Getting started — Crescent City Intel

Crescent City Intel is a Bun/TypeScript regional deployment of the pinned
`region-intel` runtime for Crescent City and Del Norte County, California.

## Requirements

- Bun 1.4.2 (CI pin) and `.node-version`
- Python 3.11+ with `pytest` and `pyyaml` for the repository-standard tests
- Optional for the Template deployment manuscript: uv, Pandoc, XeLaTeX (see
  [the manuscript guide](manuscript-rendering.md))

## Install and verify

```bash
bun install --frozen-lockfile
bun test tests/
python -m pip install pytest pyyaml
python -m pytest -q tests/test_repository_contract.py
bun run publication:check
```

`bun run publication:check` checks the committed public seed and manuscript
closure against the pinned shared runtime. `bun run validate` adds type
checking and the shared regional validation gate. See
[../verification.md](../verification.md) for the full evidence list.
