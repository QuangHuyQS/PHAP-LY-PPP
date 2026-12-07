# BRIEF 01 – Trích xuất bộ văn bản PPP sang dạng dễ hiểu

Người giao: Claude (trợ lý của anh Huy, kỹ sư QS/dự toán). Người làm: Antigravity.

## Đầu vào (chỉ đọc, KHÔNG sửa)

Toàn văn Markdown ở `02_TOAN_VAN_MD\` (chuyển nguyên chữ từ bản chính thức ở `01_VAN_BAN_GOC\`):

| Mã gọi tắt | File | Nội dung |
|---|---|---|
| LUAT | `Luat_PPP_81-VBHN-VPQH_2026.md` | Luật Đầu tư theo phương thức PPP 64/2020/QH14, hợp nhất 81/VBHN-VPQH (26/03/2026) |
| ND243 | `ND243_58-2026-VBHN-ND-BTC.md` | NĐ 243/2025 hướng dẫn Luật PPP, hợp nhất 58/2026/VBHN-NĐ-BTC (đã gồm sửa đổi của NĐ 377/2026) |
| ND257 | `ND257_57-2026-VBHN-ND-BTC.md` | NĐ 257/2025 về dự án hợp đồng BT, hợp nhất 57/2026/VBHN-NĐ-BTC (gồm NĐ 274/2026, NĐ 377/2026) |
| ND312 | `ND312_48-2026-VBHN-ND-BTC.md` | NĐ 312/2025 cơ chế tài chính dự án PPP, thanh toán/quyết toán BT, hợp nhất 48/2026/VBHN-NĐ-BTC |
| NQ16 | `NQ16+47_68-2026-VBHN-NQ-BTC.md` | NQ 16/2026 tháo gỡ dự án BT, hợp nhất với NQ 47/2026 (68/2026/VBHN-NQ-BTC) |
| NQ47 | `NQ_47-2026-NQ-CP.md` | NQ 47/2026 bản gốc (chỉ để biết điểm sửa; nội dung hiệu lực lấy theo NQ16 hợp nhất) |

Chú thích dạng `[n]` trong văn bản hợp nhất cho biết điều/khoản nào được sửa đổi, bởi văn bản nào, hiệu lực từ ngày nào. Hãy giữ thông tin này.

## Đầu ra – ghi vào `03_DE_HIEU\` (tiếng Việt có dấu, Markdown)

1. `00_TONG_QUAN.md` – bản đồ bộ văn bản: mỗi văn bản làm gì, phạm vi, hiệu lực, văn bản nào sửa văn bản nào, khi nào dùng văn bản nào (sơ đồ mermaid đơn giản + bảng).
2. Mỗi văn bản một file `<MÃ>_DE_HIEU.md` (LUAT, ND243, ND257, ND312, NQ16): mục lục theo Chương → bảng "Điều | Tên điều | Nói gì (1–2 câu đời thường) | Sửa đổi gần nhất (nếu có, theo chú thích)". Đủ TẤT CẢ các điều, không bỏ điều nào.
3. File chủ đề (gom xuyên văn bản):
   - `10_QUY_TRINH_DU_AN_PPP.md` – các bước từ đề xuất → chủ trương → thẩm định/phê duyệt dự án → lựa chọn nhà đầu tư → ký hợp đồng → triển khai → quyết toán/chuyển giao; mỗi bước: ai làm, hồ sơ chính, thời hạn, căn cứ.
   - `11_THAM_QUYEN.md` – bảng ai quyết định / thẩm định / phê duyệt cái gì, theo quy mô/nhóm dự án.
   - `12_THOI_HAN.md` – bảng mọi con số thời hạn (ngày, tháng), mốc %, ngưỡng vốn, tỷ lệ vốn nhà nước, mức bảo đảm…
   - `13_DU_AN_BT.md` – toàn bộ về hợp đồng BT: ND257 + phần BT của ND312 + NQ16 (đã hợp nhất NQ47): điều kiện, thanh toán bằng tiền/quỹ đất, dự án chuyển tiếp, phụ lục bị bãi bỏ.
   - `14_TAI_CHINH_THANH_TOAN.md` – vốn nhà nước trong dự án PPP, chi phí chuẩn bị dự án, thanh toán, quyết toán, cơ chế chia sẻ doanh thu (ND312 + LUAT).
   - `15_CHUYEN_TIEP.md` – quy định chuyển tiếp của mọi văn bản: dự án đang làm dở thì áp dụng gì.
   - `16_TU_DIEN.md` – thuật ngữ (theo điều giải thích từ ngữ) + giải nghĩa đời thường.
4. `99_CAU_HOI_MO.md` – chỗ văn bản mâu thuẫn, mơ hồ, hoặc bạn không chắc.

## Luật bắt buộc

- **Mọi câu nội dung phải có căn cứ** dạng `[ND243 Đ15 k2]`, `[LUAT Đ69 k1 đ.a]`. Không có căn cứ → không viết.
- **Không bịa, không suy diễn số.** Con số, thời hạn, tỷ lệ chép đúng như văn bản. Chỗ không chắc ghi `!!` và đưa vào `99_CAU_HOI_MO.md`.
- Hiệu lực: dùng nội dung đã hợp nhất (sau sửa đổi). Nếu điều có chú thích sửa đổi thì ghi "(sửa bởi NĐ 377/2026, từ 01/10/2026)".
- Ngắn, rõ, cho người làm dự toán/QS đọc: bảng hơn đoạn văn.
- Không sửa, không xóa gì trong `01_VAN_BAN_GOC\` và `02_TOAN_VAN_MD\`. Chỉ ghi vào `03_DE_HIEU\`.
- Xong hết thì ghi `03_DE_HIEU\XONG_01.txt`: danh sách file đã tạo + số điều đã phủ của từng văn bản (LUAT x/105, ND243 x/88, ND257 x/33, ND312 x/49, NQ16 x/15).
