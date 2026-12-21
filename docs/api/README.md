# Crescent City consumer interfaces

Crescent City owns the deployment configuration, command aliases, and reviewed
public municipal-code projection. The [pinned region-intel API reference](https://github.com/docxology/region-intel/blob/51b18faeec1454e80a533795c6e3859eaeb5fc9b/docs/api-reference.md)
documents the shared TypeScript and service contracts.

| Interface | Crescent City contract |
| --- | --- |
| Command entry point | [The Bun manifest](../../package.json) lists the consumer aliases. The [importer](../../scripts/region.ts) passes this checkout as `root` to `runRegionalCli` and removes standalone `--` separators before forwarding arguments. The dispatcher defaults to `status` without a command. |
| Active deployment | [`region.json`](../../region.json) selects the [civic profile](../../configs/crescent-city-civic.json), [regional policy](../../configs/crescent-city-region.json), and 20 enabled monitors. The `region-deployment/v1` configuration uses `output/` for runtime evidence and `pages-data/` for public seed inputs. The [Bun lockfile](../../bun.lock) binds the shared package to an immutable revision. |
| Candidate deployment | `REGION_DEPLOYMENT=region.candidate.json` uses the [alternate configuration](../../region.candidate.json) with the same civic identity and a separate acquisition output root. Use the [acquisition procedure](../acquisition.md) for complete-corpus verification and explicit promotion into the active corpus and public seed. |
| Local HTTP | `bun run gui` opens the Crescent compatibility application. The [pinned compatibility command mapping](https://github.com/docxology/region-intel/blob/51b18faeec1454e80a533795c6e3859eaeb5fc9b/src/regional_cli.ts#L107-L120) dispatches this alias to the [shared GUI server](https://github.com/docxology/region-intel/blob/51b18faeec1454e80a533795c6e3859eaeb5fc9b/src/gui/server.ts). Consult the [pinned HTTP inventory](https://github.com/docxology/region-intel/blob/51b18faeec1454e80a533795c6e3859eaeb5fc9b/docs/generated/http.md) for methods and response contracts. Local corpus search requires the promoted article corpus. |
| Static publication | `bun run pages:export` can build from the [reviewed public seed](../seed-data.md) in a clean clone. `bun run pages:validate -- .pages` checks the local files. The [Pages workflow](../../.github/workflows/pages.yml) records hosted collection and deployment separately. Static code search reads the published projection. |
| Manuscript | The [regional manuscript guide](../manuscript/README.md) uses this repository's retained evidence and its own Template pin. The installed `manuscript:check` alias checks the shared reference contract. |

The [operating guide](../operations.md#local-checks-without-new-acquisition)
shows the consumer gates. An admission or export pass leaves source freshness
and optional model service availability to their own checks.
