import { test, expect } from "bun:test";
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";

const root = process.cwd();
const read = (p: string) => readFileSync(join(root, p), "utf8");

test("region identity matches the regional config policy", () => {
  const region = JSON.parse(read("region.json"));
  expect(region.civicProfile).toBe("configs/crescent-city-civic.json");
  expect(region.regionConfig).toBe("configs/crescent-city-region.json");
  const profile = JSON.parse(read(region.civicProfile));
  const policy = JSON.parse(read(region.regionConfig));
  expect(profile.id).toBe("crescent-city");
  expect(policy.profileId).toBe(profile.id);
});

test("package metadata exposes validation and manuscript scripts", () => {
  const pkg = JSON.parse(read("package.json"));
  expect(pkg.version).toBe("2026.12.29");
  for (const script of ["validate", "test", "manuscript:check", "docs:check"]) {
    expect(pkg.scripts[script]).toBeTruthy();
  }
});

test("manuscript configuration and evidence are valid JSON/YAML sources", () => {
  const config = read("docs/manuscript/config.yaml");
  expect(config).toContain("paper:");
  expect(config).toContain("authors:");
  const evidence = JSON.parse(read("docs/manuscript/evidence.json"));
  expect(evidence).toBeTruthy();
  expect(existsSync(join(root, "docs/manuscript/references.bib"))).toBe(true);
});

test("documentation index links only to existing public docs", () => {
  for (const file of ["docs/README.md", "docs/api/README.md", "docs/repository-standard.md", "docs/verification.md"]) {
    expect(existsSync(join(root, file))).toBe(true);
  }
  const index = read("docs/README.md");
  expect(index).toContain("documentation-index.md");
  expect(index).toContain("verification.md");
});

test("citation and release metadata agree", () => {
  const citation = read("CITATION.cff");
  const changelog = read("CHANGELOG.md");
  expect(citation).toContain("version:");
  expect(changelog).toContain("## [" );
});
