# Trình bày nhóm N009 · Day 27 · Kiểm định hợp nhất Camera–LiDAR

---

## Slide 1 · Thông tin nhóm & Tóm tắt quyết định lô

- **Nhóm:** N009 · **Lớp:** K5L2 · **Nhánh:** A / B / C
- **Thành viên:** P1 (Trần Đức Hải), P2 (Đào Vũ Ngọc Anh), P3 (Nguyễn Sơn Tùng), P4 (Phạm Quang Nam)
- **Tóm tắt quyết định:**
  - `sequence_01`: *(Release / Hold / Rework)*
  - `sequence_02`: *(Release / Hold / Rework)*
  - `sequence_03`: *(Release / Hold / Rework)*
  - `sequence_04`: *(Release / Hold / Rework)*
  - `sequence_05` (Holdout): *(Release / Hold / Rework)*

---

## Slide 2 · T1–T2 · Ba nhân chứng, Sức khỏe track & Ngưỡng

- **T1 (Frame 0, `sequence_01`):**
  - Xe đỗ track: `...`
  - Xe chạy track: `...`
  - Nhân chứng bất đồng (nếu có): `...`
- **T2 (`ket-qua/thresholds.yaml` & `track_health_01..04.csv`):**
  - Ngưỡng đã chọn và lý do từ phân bố: *(điền từ P1)*
  - Tổng hợp bất thường chính: *(điền số liệu)*

---

## Slide 3 · T3 · Xác nhận cờ & Quỹ 30 lượt mở ảnh (`audit_log.csv`)

- **Tổng số cờ từ `flags_01..04.csv`:** 16 cờ (`seq01`: 3, `seq02`: 0, `seq03`: 8, `seq04`: 5)
- **Số lượt mở ảnh đã dùng:** `16 / 30` lượt (trong ngân sách)
- **Kết quả xác nhận nổi bật trên CVAT:**
  - `sequence_01`: Xác nhận lệch calib trên `cam03` (frame 8, 10, 11); `cam01`/`cam05` khớp.
  - `sequence_03`: Xác nhận lệch sync trên `cam05` (frame 0, 12) và nhảy vị trí / ID swap ở `track 4, 6` (frame 11).
  - `sequence_04`: Xác nhận cuboid `track 5` kéo dài ~2× (frame 0), ghost box `track 90` không có điểm LiDAR (frame 4), và chồng lấp `track 8 & 10` (frame 6).

---

## Slide 4 · T4 · Kiểm tra Holdout (`sequence_05`) & Nguyên nhân gốc

- **Tag:** `lock-d27`
- **Kết quả `ket-qua/flags_holdout.csv`:** *(điền số cờ và chi tiết sau khi chạy T4)*
- **Phân loại nguyên nhân gốc (LBL / MDL / SNS / PRC):**
  - `LBL` (Nhãn): `seq03` ID swap (`track 4, 6`); `seq04` kéo dài box (`track 5`), ghost box (`track 90`), chồng lấp box (`track 8 & 10`).
  - `MDL` (Mô hình): *(nếu có)*
  - `SNS` (Cảm biến / Calib / Sync): `seq01` lệch calib `cam03`; `seq03` lệch sync `cam05`.
  - `PRC` (Quy trình): *(nếu có)*

---

## Slide 5 · T5 · Quyết định lô & Phiếu QC 6 (`qc6.csv`)

- **Kiểm tra QC 6 (`ket-qua/qc6.csv`):** *(xác nhận mỗi nhận định có một con số — P4)*
- **Quyết định cuối cùng (`ket-qua/decision.md`):**
  - **Release:** `...`
  - **Hold (kèm điều kiện kiểm thêm):** `...`
  - **Rework (kèm nguyên nhân gốc):** `...`
