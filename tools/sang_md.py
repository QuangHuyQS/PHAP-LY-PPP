"""Chuyen van ban goc (docx / pdf co lop chu) sang Markdown toan van, giu nguyen chu.
Chay: py -I tools/sang_md.py  (tu thu muc PHAP LY PPP)"""
import sys, os, re, zipfile, html
sys.stdout.reconfigure(encoding="utf-8")
GOC = "01_VAN_BAN_GOC"; RA = "02_TOAN_VAN_MD"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
import xml.etree.ElementTree as ET

def tieu_de(t):
    if re.match(r"^Chương [IVXLC\d]+\b", t): return "## " + t
    if re.match(r"^(Mục|MỤC) \d+\b", t): return "### " + t
    if re.match(r"^Điều \d+[a-z]?\.", t): return "#### " + t
    if re.match(r"^PHỤ LỤC", t, re.I): return "## " + t
    return t

def text_of(el, fn_mark):
    out = []
    for n in el.iter():
        if n.tag == W + "t": out.append(n.text or "")
        elif n.tag == W + "tab": out.append(" ")
        elif n.tag == W + "br": out.append(" ")
        elif n.tag == W + "footnoteReference": out.append(f"[^{n.get(W+'id')}]")
    return "".join(out).strip()

def docx_md(path):
    z = zipfile.ZipFile(path); root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(W + "body"); lines = []
    for blk in body:
        if blk.tag == W + "p":
            t = text_of(blk, True)
            if t: lines.append(tieu_de(t))
        elif blk.tag == W + "tbl":
            rows = []
            for tr in blk.iter(W + "tr"):
                cells = [" ".join(text_of(p, True) for p in tc.iter(W + "p")).replace("|", "/").strip() for tc in tr.findall(W + "tc")]
                rows.append(cells)
            if not rows: continue
            ncol = max(len(r) for r in rows)
            if ncol == 1 or sum(len(" ".join(r)) for r in rows) < 400 and len(rows) <= 3:
                lines += [" — ".join(c for c in r if c) for r in rows if any(r)]
            else:
                rows = [r + [""] * (ncol - len(r)) for r in rows]
                lines.append("| " + " | ".join(rows[0]) + " |"); lines.append("|" + "---|" * ncol)
                lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    fn = []
    if "word/footnotes.xml" in z.namelist():
        for f in ET.fromstring(z.read("word/footnotes.xml")).findall(W + "footnote"):
            i = f.get(W + "id"); t = " ".join(text_of(p, False) for p in f.iter(W + "p")).strip()
            if t and int(i) > 0: fn.append(f"[^{i}]: {t}")
    return "\n\n".join(lines) + ("\n\n---\n\n## Chú thích của văn bản hợp nhất\n\n" + "\n\n".join(fn) if fn else "") + "\n"

def pdf_md(path):
    import pymupdf
    d = pymupdf.open(path); paras = []
    for p in d:
        for b in p.get_text("blocks"):
            t = " ".join(b[4].split())
            if t and not re.fullmatch(r"\d{1,3}", t): paras.append(tieu_de(t))
    return "\n\n".join(paras) + "\n"

os.makedirs(RA, exist_ok=True)
NGUON = [("ND243_58-2026-VBHN-ND-BTC.docx", "NĐ 243/2025 hợp nhất (VBHN 58/2026/VBHN-NĐ-BTC, 27/10/2026)"),
         ("ND257_57-2026-VBHN-ND-BTC.docx", "NĐ 257/2025 hợp nhất (VBHN 57/2026/VBHN-NĐ-BTC, 27/10/2026)"),
         ("ND312_48-2026-VBHN-ND-BTC.docx", "NĐ 312/2025 hợp nhất (VBHN 48/2026/VBHN-NĐ-BTC, 08/10/2026)"),
         ("NQ16+47_68-2026-VBHN-NQ-BTC.docx", "NQ 16/2026 + NQ 47/2026 hợp nhất (VBHN 68/2026/VBHN-NQ-BTC, 30/11/2026)"),
         ("Luat_PPP_81-VBHN-VPQH_2026.pdf", "Luật PPP hợp nhất (VBHN 81/VBHN-VPQH, 26/03/2026)"),
         ("NQ_47-2026-NQ-CP.pdf", "NQ 47/2026/NQ-CP (10/11/2026) – bản gốc")]
for f, ten in NGUON:
    src = os.path.join(GOC, f)
    md = docx_md(src) if f.endswith(".docx") else pdf_md(src)
    hdr = f"<!-- Nguồn: {GOC}/{f} – chuyển tự động bằng tools/sang_md.py, giữ nguyên chữ. Đối chiếu bản gốc khi trích dẫn. -->\n# {ten}\n\n"
    out = os.path.join(RA, os.path.splitext(f)[0] + ".md")
    open(out, "w", encoding="utf-8").write(hdr + md)
    print(f"{out}: {len(md):,} ký tự, {len(re.findall(r'^#### Điều', md, re.M))} điều")
