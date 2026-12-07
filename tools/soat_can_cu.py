"""Soat ban de hieu: moi dong co can cu [MA Dn ...] -> kiem dieu ton tai + so lieu trong dong co trong dieu do."""
import sys, re, os, glob
sys.stdout.reconfigure(encoding="utf-8")
F = {"LUAT":"Luat_PPP_81-VBHN-VPQH_2026","ND243":"ND243_58-2026-VBHN-ND-BTC","ND257":"ND257_57-2026-VBHN-ND-BTC",
     "ND312":"ND312_48-2026-VBHN-ND-BTC","NQ16":"NQ16+47_68-2026-VBHN-NQ-BTC","NQ47":"NQ_47-2026-NQ-CP"}
DIEU = {}
for k, f in F.items():
    t = open(f"02_TOAN_VAN_MD/{f}.md", encoding="utf-8").read()
    parts = re.split(r"^(?:#### )?(Điều (\d+[a-z]?)\.)", t, flags=re.M)
    d = {}
    for i in range(1, len(parts), 3):
        d.setdefault(parts[i+1], parts[i+2])   # lay lan xuat hien dau (than van ban)
    DIEU[k] = (d, t)
num = re.compile(r"(?<![\w/.])(\d{1,3}(?:[.,]\d{3})*(?:,\d+)?)\s*(%|ngày|tháng|năm|tỷ|triệu)")
cite = re.compile(r"\[(LUAT|ND243|ND257|ND312|NQ16|NQ47)\s+Đ\s?(\d+[a-z]?)")
loi_dieu = loi_so = tong = 0
for fp in sorted(glob.glob("03_DE_HIEU/*.md")):
    for ln, line in enumerate(open(fp, encoding="utf-8"), 1):
        cs = cite.findall(line)
        if not cs: continue
        tong += 1
        texts = []
        for ma, dn in cs:
            d, _ = DIEU[ma]
            if dn not in d: loi_dieu += 1; print(f"KHONG_CO_DIEU {os.path.basename(fp)}:{ln} {ma} Đ{dn}")
            else: texts.append(re.sub(r"\s+", " ", d[dn]))
        if not texts: continue
        blob = " ".join(texts)
        for n, u in num.findall(line):
            if not re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d])", blob):
                loi_so += 1; print(f"SO_KHONG_THAY {os.path.basename(fp)}:{ln} '{n} {u}' trong {cs}")
print(f"\nDong co can cu: {tong} | dieu khong ton tai: {loi_dieu} | so khong thay trong dieu dan: {loi_so}")
