# Crescent City deployment documentation

| Guide | Purpose |
| --- | --- |
| [Operations](operations.md) | Independent clone, local checks, collection and hosted publication |
| [Architecture](architecture.md) | Thin importer, shared ownership and versioned configuration |
| [Interfaces](api/README.md) | Command aliases, deployment inputs, local HTTP, and the static edition |
| [Accepted edition](edition.md) | 245 article pages / 2206 sections from CR4919, exact hashes and verification scope |
| [Tracked public seed](seed-data.md) | Published projections and source-identity boundaries |
| [Acquisition](acquisition.md) | Separate candidate acquisition, complete-corpus checks, promotion and public seeding |
| [Deployment manuscript](manuscript/README.md) | Regional evidence, source ownership and pinned rendering |
| [Editorial artwork](assets/README.md) | Repository cover and its provenance |
| [Workflow review archive](history/README.md) | Dated review of consumer commands, the shared runner, and tests |

The [repository guide](../README.md) is the starting point. Generic methods and
their documentation live in [region-intel](https://github.com/docxology/region-intel/tree/main/docs).
For documentation matching the installed runtime, use
[the pinned shared revision](https://github.com/docxology/region-intel/tree/51b18faeec1454e80a533795c6e3859eaeb5fc9b/docs).
The shared repository's main branch can contain documentation or code newer
than this consumer's frozen dependency. Public source material retains its own
rights; the repository license does not grant additional rights over it.

Before pushing, stage the intended public changes and run
publication:check with --staged; after committing, run publication:check without
that flag. Both commands use shared methods and check exact Git/worktree bytes.
See the [publication preflight](https://github.com/docxology/region-intel/blob/main/docs/publication-preflight.md)
and [security policy](https://github.com/docxology/region-intel/blob/main/SECURITY.md).

[Change history](changelog.md)

## Repository standard navigation

- [Documentation index](documentation-index.md)
- [Repository standard](repository-standard.md)
- [Verification record](verification.md)
- [API reference](api/README.md)
- [Setup guide](guides/setup.md)
- [Getting started guide](guides/getting-started.md)
- [Testing guide](guides/testing.md)
- [Manuscript rendering guide](guides/manuscript-rendering.md)
- [Versioning and releases guide](guides/versioning-and-releases.md)
- [Verification guide](guides/verification.md)
