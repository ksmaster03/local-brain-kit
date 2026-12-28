"""สร้างคู่มือฉบับพิมพ์จาก docs/INSTALL.th.md (ต้องมี pandoc)

uv run --no-project --with playwright,pypdfium2,pillow python docs/src/build_install_guide.py [--shots DIR]
"""

import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

SRC = Path(__file__).resolve().parent
DOCS = SRC.parent
PANDOC = ["pandoc", "-f", "gfm+raw_html", "-t", "html5"]


def pandoc(text: str, *extra: str) -> str:
    out = subprocess.run([*PANDOC, *extra], input=text.encode(), capture_output=True, check=True).stdout.decode()
    return out.replace("\r\n", "\n")  # CRLF จาก pandoc บน Windows ทำให้กล่องโค้ดเว้นบรรทัดซ้ำ


def build_html() -> str:
    title, body = (DOCS / "INSTALL.th.md").read_text(encoding="utf-8").split("\n", 1)
    intro, rest = body.split("\n## ", 1)
    rest = "## " + rest
    logo = '<img class="logo" src="src/growgenius-logo.png" alt="GrowGenius">'
    toc = pandoc(rest, "-s", "--toc", "--toc-depth=2", "--metadata", "title=x")
    toc = toc[toc.index("<nav") : toc.index("</nav>") + 6]
    page = pandoc(f"{title}\n{intro}\n\n@@TOC@@\n\n{rest}").replace("<p>@@TOC@@</p>", "<h3>สารบัญ</h3>" + toc)
    css = (SRC / "install.css").read_text(encoding="utf-8")
    return (
        f'<!doctype html><html lang="th"><head><meta charset="utf-8"><title>{title[2:]}</title>'
        f"<style>{css}</style></head><body>{logo}{page}</body></html>"
    )


FOOTER = (
    '<div style="width:100%;font-family:Leelawadee UI,Tahoma;font-size:8pt;color:#55625b;padding:0 16mm;'
    'display:flex;justify-content:space-between"><span>คู่มือติดตั้ง local-brain-kit</span>'
    '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
)


def main() -> None:
    tmp = DOCS / "_install.html"
    tmp.write_text(build_html(), encoding="utf-8")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="msedge")
            page = browser.new_page(viewport={"width": 720, "height": 1000})
            page.goto(tmp.as_uri())
            page.pdf(
                path=DOCS / "INSTALL.th.pdf",
                prefer_css_page_size=True,
                display_header_footer=True,
                header_template="<span></span>",
                footer_template=FOOTER,
                print_background=True,
                outline=True,
                tagged=True,
            )
            browser.close()
    finally:
        tmp.unlink(missing_ok=True)
    if "--shots" in sys.argv:  # ภาพรายหน้าไว้ตรวจการจัดหน้า
        import pypdfium2

        out = Path(sys.argv[sys.argv.index("--shots") + 1])
        out.mkdir(parents=True, exist_ok=True)
        for n, sheet in enumerate(pypdfium2.PdfDocument(DOCS / "INSTALL.th.pdf"), 1):
            sheet.render(scale=1.5).to_pil().save(out / f"page-{n:02}.png")
        print("pages", n)


if __name__ == "__main__":
    main()
