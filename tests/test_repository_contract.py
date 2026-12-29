"""Repository-standard and public-seed contract tests for Crescent City Intel.

These tests read the real tracked seed (`pages-data/`), the deployment
manuscript sources, and the package metadata. They do not call live sources or
mock the artifacts under test.
"""

from __future__ import annotations

import hashlib
import json
import re
import statistics
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "docs" / "manuscript"
PAGES_DATA = ROOT / "pages-data"
PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")


def _read_json(name: str) -> dict:
    return json.loads((PAGES_DATA / name).read_text(encoding="utf-8"))


def test_required_standard_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/documentation-index.md",
        "docs/repository-standard.md",
        "docs/verification.md",
        "docs/manuscript/README.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
        "docs/api/index.md",
        "README.md",
        "LICENSE",
        "CITATION.cff",
        "CHANGELOG.md",
        "AGENTS.md",
        "CONTRIBUTING.md",
        "compliance_profile.yaml",
        "pyproject.toml",
        "package.json",
    ):
        path = ROOT / rel
        assert path.is_file() and path.stat().st_size > 0, rel


def test_manuscript_config_lists_existing_placeholder_free_sections() -> None:
    config = yaml.safe_load((MANUSCRIPT / "config.yaml").read_text(encoding="utf-8"))
    files = config["files"]
    assert isinstance(files, list) and len(files) == 6
    for name in files:
        section = MANUSCRIPT / name
        assert section.is_file() and section.stat().st_size > 0, name
        text = section.read_text(encoding="utf-8")
        assert not PLACEHOLDER.search(text), name

    sections = "\n".join((MANUSCRIPT / name).read_text(encoding="utf-8") for name in files)
    cited = set(re.findall(r"@([A-Za-z0-9_:-]+)", sections))
    bib = (MANUSCRIPT / "references.bib").read_text(encoding="utf-8")
    bib_keys = set(re.findall(r"@\w+\{([^,\s]+),", bib))
    missing = {key for key in cited if not key.startswith("fig:")} - bib_keys
    assert not missing, missing


def test_manuscript_version_and_figure_registry() -> None:
    config = yaml.safe_load((MANUSCRIPT / "config.yaml").read_text(encoding="utf-8"))
    package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    assert config["paper"]["version"] == package["version"] == "2026.12.29"
    registry = json.loads((MANUSCRIPT / "figure_registry.json").read_text(encoding="utf-8"))
    figure = registry["figures"][0]
    assert figure["label"] == "fig:section-counts"
    png = MANUSCRIPT / "figures" / figure["filename"]
    assert png.is_file() and png.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"


def test_public_seed_receipt_digests_and_sizes_match_files() -> None:
    receipt = _read_json("publication-input.json")
    assert receipt["schemaVersion"] == "crescent-city-publication-input/v1"
    assert receipt["selection"] == "verified-output"
    assert len(receipt["files"]) == 6
    for name, expected in receipt["files"].items():
        path = PAGES_DATA / name
        data = path.read_bytes()
        assert len(data) == expected["bytes"], name
        assert hashlib.sha256(data).hexdigest() == expected["sha256"], name
    report = _read_json("verification-report.json")
    assert report["binding"]["manifestSha256"] == receipt["files"]["manifest.json"]["sha256"]
    assert report["binding"]["tocSha256"] == receipt["files"]["toc.json"]["sha256"]
    assert report["overallStatus"] == "pass"
    assert report["planes"] == {"local": "pass", "currentToc": "pass", "sample": "pass"}


def test_projection_counts_agree_with_receipt_and_manuscript_evidence() -> None:
    code = _read_json("crescent-city-code.json")
    manifest = _read_json("manifest.json")
    report = _read_json("verification-report.json")
    evidence = json.loads((MANUSCRIPT / "evidence.json").read_text(encoding="utf-8"))

    articles = code["articles"]
    section_counts = [len(article["sections"]) for article in articles]
    guids = [article["guid"] for article in articles]
    section_guids = [
        section["guid"]
        for article in articles
        for section in article["sections"]
        if section.get("guid")
    ]
    empty_text = sum(
        1
        for article in articles
        for section in article["sections"]
        if not str(section.get("text", "")).strip()
    )
    assert len(articles) == len(set(guids)) == 245
    assert sum(section_counts) == 2206
    assert len(section_guids) == 2206 and len(set(section_guids)) == 2206
    assert min(section_counts) == 0
    assert max(section_counts) == 112
    assert statistics.median(section_counts) == 6
    assert empty_text == 4

    assert manifest["articlePageCount"] == report["totalArticles"] == 245
    assert manifest["sectionCount"] == report["totalFoundSections"] == 2206
    assert manifest["municipalityGuid"] == code["guid"] == "CR4919"
    assert report["passedArticles"] == 245 and report["failedArticles"] == 0
    assert report["missingSections"] == []
    assert report["sample"]["attempted"] == report["sample"]["passes"] == 5

    assert evidence["edition"] == _read_json("publication-input.json")["editionId"]
    assert evidence["articles"] == 245
    assert evidence["sections"] == 2206
    assert evidence["minSectionsPerArticle"] == 0
    assert evidence["medianSectionsPerArticle"] == 6
    assert evidence["maxSectionsPerArticle"] == 112
    assert evidence["emptySectionText"] == 4
    assert evidence["historicalSampleChecks"] == evidence["historicalSamplePasses"] == 5


def test_version_consistency_and_readme_claims() -> None:
    package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert package["version"] == "2026.12.29"
    assert package["license"] == "CC-BY-SA-4.0"
    assert 'version = "2026.12.29"' in pyproject
    assert 'license = "CC-BY-SA-4.0"' in pyproject
    assert re.search(r'^version:\s*"?2026\.12\.29"?$', citation, re.MULTILINE)
    assert re.search(r'^license:\s*"?CC-BY-SA-4\.0"?$', citation, re.MULTILINE)
    assert changelog.count("## [2026.12.29] (planned)") == 1
    assert changelog.count("## [4.0.0] - 2026-12-25") == 1
    assert "date-released:" not in citation
    assert "CC BY-SA 4.0" in (ROOT / "LICENSE").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
    for token in ("docs/", "test", "license", "citation"):
        assert token in readme, token
