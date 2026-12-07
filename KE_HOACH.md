# PHÁP LÝ PPP – kế hoạch (tag `PPP`)

Mục tiêu: lưu bộ văn bản PPP chính thức, chuyển sang dạng dễ đọc, để Claude làm trợ lý tra cứu (trả lời có căn cứ Điều/khoản).

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| `01_VAN_BAN_GOC\` | Bản chính thức tải về (PDF cổng Chính phủ, docx Thư viện pháp luật). Không sửa. |
| `02_TOAN_VAN_MD\` | Toàn văn Markdown, giữ nguyên chữ (`tools\sang_md.py`). Claude tra cứu từ đây. |
| `03_DE_HIEU\` | Bản dễ hiểu do Antigravity trích xuất (BRIEF_01), Claude soát. |
| `tools\` | Script chuyển đổi. |

## Văn bản

| Mã | Văn bản | Bản hợp nhất | Nguồn |
|---|---|---|---|
| LUAT | Luật PPP 64/2020/QH14 | 81/VBHN-VPQH (26/03/2026) | datafiles.chinhphu.vn (PDF có lớp chữ) |
| ND243 | NĐ 243/2025/NĐ-CP | 58/2026/VBHN-NĐ-BTC (27/10/2026) | thuvienphapluat.vn (docx); gốc PDF + phụ lục: cổng CP |
| ND257 | NĐ 257/2025/NĐ-CP (BT) | 57/2026/VBHN-NĐ-BTC (27/10/2026) | thuvienphapluat.vn (docx); gốc PDF: cổng CP |
| ND312 | NĐ 312/2025/NĐ-CP (tài chính, BT) | 48/2026/VBHN-NĐ-BTC (08/10/2026) | docx TVPL + PDF ký số cổng CP |
| NQ16 | NQ 16/2026/NQ-CP (tháo gỡ BT) | 68/2026/VBHN-NQ-BTC (30/11/2026), đã gồm NQ 47 | docx TVPL + PDF cổng CP |
| NQ47 | NQ 47/2026/NQ-CP (sửa NQ 16) | – | PDF cổng CP |
| (tham khảo) | NĐ 377/2026/NĐ-CP sửa NĐ 243, 257… | – | PDF cổng CP |

## Việc

| Mã | Việc | Trạng thái |
|---|---|---|
| PPP-1 | Tải đủ văn bản về `01_VAN_BAN_GOC` | XONG 07/12/2026 |
| PPP-2 | Chuyển toàn văn sang Markdown | XONG 07/12/2026 |
| PPP-3 | Antigravity trích xuất dễ hiểu (BRIEF_01) | XONG 07/12/2026 |
| PPP-4 | Claude soát bản dễ hiểu với toàn văn (số liệu, căn cứ) | XONG 07/12/2026 (0 lỗi thật) |
| PPP-5 | Tra cứu theo câu hỏi của anh | thường xuyên |

Lưu ý: Phụ lục NĐ 243 (mẫu biểu, 80 trang) và các PDF gốc là ảnh quét – chưa có lớp chữ; cần thì OCR riêng.
