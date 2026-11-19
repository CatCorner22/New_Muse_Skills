#!/usr/bin/env python3
"""drafts/*.md -> deliverables/html/*.html -> deliverables/*.pdf via headless Chrome (pip install markdown).
Usage: build_pdfs.py [--src drafts] [--out deliverables] [--names names.json] [--chrome google-chrome]
pandoc and LibreOffice are usually absent on the VM; this route needs only Chrome. A full 6-document rebuild
takes several minutes, so batch edits before rebuilding."""
import os, glob, json, argparse, subprocess, markdown
ap = argparse.ArgumentParser(); ap.add_argument("--src", default="drafts"); ap.add_argument("--out", default="deliverables")
ap.add_argument("--names"); ap.add_argument("--chrome", default="google-chrome"); a = ap.parse_args()
NAMES = json.load(open(a.names)) if a.names else {}
CSS = """body{font-family:Calibri,Arial,sans-serif;font-size:11pt;line-height:1.35;margin:0.9in}
h1{font-size:20pt}h2{font-size:14pt;margin-top:18pt}h3{font-size:12pt}
table{border-collapse:collapse;width:100%;font-size:9pt}td,th{border:1px solid #777;padding:4px;vertical-align:top}
hr{page-break-after:always;border:0}"""
POSTER = " body{font-size:22pt} h2{font-size:40pt;text-align:center} h1{font-size:18pt;text-align:center} li{margin:8pt 0}"
os.makedirs(f"{a.out}/html", exist_ok=True)
for md in sorted(glob.glob(f"{a.src}/*.md")):
    base = os.path.basename(md)[:-3]; name = NAMES.get(base, base); poster = "poster" in base
    body = markdown.markdown(open(md, encoding="utf-8").read(), extensions=["tables"])
    html = f"<html><head><meta charset='utf-8'><style>{CSS}{POSTER if poster else ''}</style></head><body>{body}</body></html>"
    hp = f"{a.out}/html/{name}.html"; open(hp, "w", encoding="utf-8").write(html)
    pdf = f"{a.out}/{name}.pdf"
    r = subprocess.run([a.chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", "file://" + os.path.abspath(hp)], capture_output=True, text=True, timeout=180)
    ok = os.path.exists(pdf) and os.path.getsize(pdf) > 1000
    print(name, "pdf ok" if ok else "PDF FAIL " + r.stderr[-300:])
