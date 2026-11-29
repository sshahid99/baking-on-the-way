"""Build the HW4 submission: output/Shahid_Doyle_HW4.pdf (from work/hw4-report.md) and output/Shahid_Doyle_evals.zip.

    python checks/build_hw4.py

PDF via headless Chrome/Edge, like checks/build_report.py. Warns if any ✍ (team's own words) is left, or if the
PDF is longer than 2 pages. The zip holds evals/ (no __pycache__), redacted first by evals/checks/redact.py.
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "evals" / "checks"))
from checks.build_report import find_browser  # noqa: E402
import redact  # noqa: E402

SRC = ROOT / "work" / "hw4-report.md"
PDF = ROOT / "output" / "Shahid_Doyle_HW4.pdf"
ZIP = ROOT / "output" / "Shahid_Doyle_evals.zip"
CSS = """@page { size: Letter; margin: 0.5in 0.55in; }
body { font: 9pt/1.32 Georgia, serif; color: #111; }
h1 { font-size: 14pt; margin: 0 0 4px; } h2 { font-size: 10.5pt; margin: 8px 0 3px; border-bottom: 1px solid #ccc; }
p, ul { margin: 3px 0; } li { margin: 1px 0; }
table { border-collapse: collapse; width: 100%; font: 7.6pt/1.25 system-ui, sans-serif; margin: 3px 0; }
th, td { border: 1px solid #ccc; padding: 2px 4px; vertical-align: top; text-align: left; }
code { font: 7.8pt Consolas, monospace; }"""


def build_pdf():
    import markdown
    body = markdown.markdown(SRC.read_text(encoding="utf-8"), extensions=["tables"])
    tmp = ROOT / "output" / "_hw4.html"
    tmp.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Shahid_Doyle_HW4</title>'
                   f"<style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    browser = find_browser()
    if not browser:
        sys.exit(f"No Chrome/Edge found; open {tmp} and print it to PDF.")
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF}", tmp.resolve().as_uri()], capture_output=True)
    pages = len(re.findall(rb"/Type\s*/Page[^s]", PDF.read_bytes()))
    print(f"Wrote {PDF.relative_to(ROOT)}: {pages} page(s)" + ("  ** over the 2-page limit **" if pages > 2 else ""))


def build_zip():
    redact.main(ROOT / "evals")
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((ROOT / "evals").rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                z.write(p, p.relative_to(ROOT).as_posix())
    print(f"Wrote {ZIP.relative_to(ROOT)} ({ZIP.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    left = SRC.read_text(encoding="utf-8").count("✍")
    if left:
        print(f"Note: {left} place(s) marked ✍ still need the team's own words.")
    build_pdf()
    build_zip()
