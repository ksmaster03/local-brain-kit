"""ค้นคลังสกิล 20,000+ ตัวจาก library/index.csv (SQLite FTS5, ใช้แค่ Python มาตรฐาน)

python scripts/find_skill.py "invoice reconciliation" [-k 10] [--license MIT] [--json]
ดัชนีสร้างเองครั้งแรกที่ .index/skills.db และสร้างใหม่เมื่อ index.csv เปลี่ยน
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

# abspath ไม่ใช่ resolve(): ไม่ตาม junction ให้ path ตรงกับที่ผู้ใช้เห็น
ROOT = Path(os.path.abspath(__file__)).parents[1]
INDEX = ROOT / "library" / "index.csv"
DB = ROOT / ".index" / "skills.db"
COLS = ["name", "path", "repo", "license", "stars", "description", "source"]


def _stamp(index: Path) -> str:
    st = index.stat()
    return f"{st.st_size}:{st.st_mtime_ns}"


def connect(index: Path = INDEX, db: Path = DB) -> sqlite3.Connection:
    stamp = _stamp(index)
    if db.exists():
        con = sqlite3.connect(db)
        try:
            if con.execute("SELECT stamp FROM meta").fetchone() == (stamp,):
                return con
        except sqlite3.DatabaseError:
            pass
        con.close()
    db.parent.mkdir(parents=True, exist_ok=True)
    tmp = db.with_suffix(f".{os.getpid()}.tmp")
    tmp.unlink(missing_ok=True)
    con = sqlite3.connect(tmp)
    con.execute(
        "CREATE VIRTUAL TABLE skills USING fts5(name, path UNINDEXED, repo, license UNINDEXED, "
        "stars UNINDEXED, description, source UNINDEXED, tokenize='porter unicode61')"
    )
    with index.open(encoding="utf-8-sig", newline="") as fh:
        rows = [[r[c] for c in COLS] for r in csv.DictReader(fh)]
    con.executemany("INSERT INTO skills VALUES (?,?,?,?,?,?,?)", rows)
    con.execute("CREATE TABLE meta (stamp TEXT)")
    con.execute("INSERT INTO meta VALUES (?)", (stamp,))
    con.commit()
    con.close()
    os.replace(tmp, db)
    return sqlite3.connect(db)


def search(query: str, k: int = 10, license_: str | None = None, *, index: Path = INDEX, db: Path = DB) -> list[dict]:
    # \w ไม่รวมสระและวรรณยุกต์ไทย จึงเพิ่มช่วงอักษรไทยเอง
    words = re.findall(r"[\w\u0e00-\u0e7f]+", query)
    if not words:
        return []
    con = connect(index, db)
    where, extra = "", []
    if license_:
        where, extra = " AND license = ?", [license_]
    sql = (
        f"SELECT {', '.join(COLS)} FROM skills WHERE skills MATCH ?{where} "
        "ORDER BY bm25(skills, 6.0, 0, 1.0, 0, 0, 3.0, 0) LIMIT ?"
    )
    out: list[dict] = []
    try:
        # FTS5 ไม่มีตัวตัดคำไทย: คำค้นที่มีอักษรไทยใช้ LIKE หาข้อความย่อยก่อน
        if re.search(r"[\u0e00-\u0e7f]", query):
            like = " AND ".join("(name || ' ' || description) LIKE ?" for _ in words)
            for row in con.execute(
                f"SELECT {', '.join(COLS)} FROM skills WHERE {like}{where} LIMIT ?",
                [*(f"%{w}%" for w in words), *extra, k],
            ):
                out.append(dict(zip(COLS, row, strict=True)))
        # ตรงทุกคำก่อน แล้วเติมด้วยตรงบางคำ
        for joiner in (" AND ", " OR "):
            if len(out) >= k:
                break
            match = joiner.join(f'"{w}"*' for w in words)
            for row in con.execute(sql, [match, *extra, k + len(out)]):
                item = dict(zip(COLS, row, strict=True))
                if item not in out and len(out) < k:
                    out.append(item)
    finally:
        con.close()
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="ค้นคลังสกิล")
    ap.add_argument("query")
    ap.add_argument("-k", type=int, default=10)
    ap.add_argument("--license", dest="license_")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    hits = search(a.query, a.k, a.license_)
    for h in hits:
        h["path"] = str(ROOT / h["path"]).replace("\\", "/")
    if a.json:
        print(json.dumps(hits, ensure_ascii=False, indent=1))
    else:
        for n, h in enumerate(hits, 1):
            print(f"{n}. {h['name']}  [{h['license']}] {h['repo']}\n   {h['description'][:200]}\n   {h['path']}")
        if not hits:
            print("ไม่พบสกิลที่ตรง ลองใช้คำอังกฤษที่กว้างขึ้น")
    return 0 if hits else 1


if __name__ == "__main__":
    sys.exit(main())
