"""คลังสกิล: การค้น และความครบถ้วนของไฟล์/ license ที่ต้องส่งไปด้วยกัน"""

import csv
import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("find_skill", ROOT / "scripts" / "find_skill.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)


@pytest.fixture(scope="module")
def db(tmp_path_factory):
    return tmp_path_factory.mktemp("idx") / "skills.db"


@pytest.fixture(scope="module")
def rows():
    with fs.INDEX.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def test_search_english_thai_and_license(db):
    assert any("kubernetes" in h["name"] for h in fs.search("kubernetes troubleshooting", 5, db=db))
    assert "sales-quotation" in [h["name"] for h in fs.search("ใบเสนอราคา", 10, db=db)]
    assert {h["license"] for h in fs.search("security review", 20, "MIT", db=db)} == {"MIT"}
    assert len(fs.search("report", 7, db=db)) == 7


def test_search_odd_input(db):
    assert fs.search("", db=db) == []
    assert fs.search("\"' OR * ( ) -", db=db) is not None
    assert fs.search("zzqqxxyy", db=db) == []


def test_index_matches_files(rows):
    third = [r for r in rows if r["path"].startswith("library/")]
    assert len(third) == 20000
    assert len({r["path"].lower() for r in rows}) == len(rows)
    assert [r["path"] for r in rows if not (ROOT / r["path"]).is_file()] == []


def test_every_repo_has_license_and_attribution(rows):
    allowed = {"MIT", "MIT-0", "Apache-2.0", "BSD-3-Clause", "CC0-1.0"}
    third = [r for r in rows if r["path"].startswith("library/")]
    assert {r["license"] for r in third} <= allowed
    for d in {r["path"].split("/")[1] for r in third}:
        assert (ROOT / "library" / d / "LICENSE.txt").stat().st_size > 100, d
        assert (ROOT / "library" / d / "ATTRIBUTION.md").is_file(), d


def test_starter_skills_exist():
    names = (ROOT / "starter" / "skills.txt").read_text(encoding="utf-8").split()
    assert len(names) == len(set(names)) == 40
    for n in names:
        text = (ROOT / "skills" / n / "SKILL.md").read_text(encoding="utf-8")
        assert re.search(r"^description:", text, re.MULTILINE), n
