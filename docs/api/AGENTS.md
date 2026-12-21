# Working on Crescent City interface documentation

- Verify command and configuration claims against the [Bun manifest](../../package.json),
  [importer](../../scripts/region.ts), and [active deployment](../../region.json).
  Keep shared TypeScript and HTTP contracts linked to the [pinned runtime](https://github.com/docxology/region-intel/blob/51b18faeec1454e80a533795c6e3859eaeb5fc9b/docs/api-reference.md).
- Keep the candidate output root and active corpus distinct. Use the
  [acquisition procedure](../acquisition.md) and [public seed receipts](../seed-data.md)
  for claims about corpus acceptance and publication.
- Use the [local verification commands](../operations.md#local-checks-without-new-acquisition)
  to check an interface change. Report native, hosted, and source-freshness
  evidence against the revision and environment each check used.
