# Trình bày nhóm N009 · Day 27 · Kiểm định hợp nhất Camera–LiDAR

---

## Slide 1 · Thông tin nhóm & Tóm tắt quyết định lô

- **Nhóm:** N009 · **Lớp:** K5L2 · **Nhánh:** C
- **Thành viên:** P1 (Trần Đức Hải), P2 (Đào Vũ Ngọc Anh), P3 (Nguyễn Sơn Tùng), P4 (Phạm Quang Nam)
- **Tóm tắt quyết định (đơn vị nhỏ nhất, chi tiết ở Slide 5):**
  - `sequence_01`: **Hold** `cam03` từ frame 8 (calib `1.10°`); **Rework** `track 3` f10–19 (`size_cv 0.111`)
  - `sequence_02`: **Release** cả 3 camera (0 cờ)
  - `sequence_03`: **Hold** `cam05` f0–13 (sync, chênh `+7.51 px`); **Rework** `track 2` (yaw `180°`), `track 4 & 6` (ID swap `84 m/s`)
  - `sequence_04`: **Rework** `track 90` (box ma, `0` điểm), `track 5` (`l = 9.50 m`), `track 8 & 10` (BEV IoU `0.95`)
  - `sequence_05` (Holdout): **Hold** `cam01` từ frame 12 (calib `0.75°`); **Rework** `track 3 & 8` f14–15 (ID swap `95/91 m/s`)

---

## Slide 2 · T1–T2 · Ba nhân chứng, Sức khỏe track & Ngưỡng

- **T1 (Frame 0, `sequence_01`):**
  - Xe đỗ track: `track_id 1, sequence 01; cuboid chưa ôm hết lidar.`
  - Xe chạy track: `track_id 10, sequence 01; cuboid chưa ôm hết lidar.`
  - Nhân chứng bất đồng (nếu có): `một số điểm LiDAR nằm ngoài cuboid ở cả hai track.`
- **T2 (`ket-qua/thresholds.yaml` & `track_health_01..04.csv`):**
  - Ngưỡng đã chọn và lý do từ phân bố: `calib_deg=0.5°` giữ theo tiêu chí lô; `calib_min_frames=3` vì nhiễu sạch tối đa 2 frame, lỗi thật kéo dài 10–12 frame; `moving_px=6` vì camera sạch lệch moving–static tối đa 4.5 px, còn seq03/cam05 đạt 6.3–13.8 px. `moving_speed_ms=1.0` tách nhóm đứng yên (25/41, ≤0.75 m/s) khỏi nhóm chạy (16/41, ≥6.77 m/s); `size_cv=0.05` tách 38/41 track có size_cv=0 khỏi seq01/t3 ở 0.1111; `yaw_jump_deg=120` bắt seq03/t2 nhảy 180° trong khi 40/41 track không nhảy. `v_max_car_ms=40` nằm giữa mức bình thường ≤14.1 m/s và ID swap 84.5 m/s; `no_support_frames=3` bắt ghost seq04/t90 có 0 điểm trong 8 frame. Nhánh C: `ground_tol_m=0.30`, `max_bev_iou=0.70` trong ≥2 frame, `max_accel_ms2=60`, `min_iou_2d=0.55`.
  - Tổng hợp bất thường chính: seq01/t3 size drift (`size_cv=0.1111`); seq03/t2 yaw flip (`180°`) và t4/t6 ID swap (`84.5 m/s`); seq04/t90 ghost box (`0` điểm LiDAR trong 8 frame). Ngưỡng BEV được nâng từ 0.50 lên 0.70 sau seq02 (`IoU=0.52`).

---

## Slide 3 · T3 · Xác nhận cờ & Quỹ 30 lượt mở ảnh (`audit_log.csv`)

- **Tổng số cờ từ `flags_01..04.csv`:** 16 cờ (`seq01`: 3, `seq02`: 0, `seq03`: 8, `seq04`: 5)
- **Số lượt mở ảnh đã dùng:** `21 / 30` lượt (trong ngân sách, gồm 16 lượt `seq01..04` + 5 lượt `seq05`)
- **Kết quả xác nhận nổi bật trên CVAT:**
  - `sequence_01`: Xác nhận lệch calib trên `cam03` (frame 8, 10, 11); `cam01`/`cam05` khớp.
  - `sequence_03`: Xác nhận lệch sync trên `cam05` (frame 0, 12) và nhảy vị trí / ID swap ở `track 4, 6` (frame 11).
  - `sequence_04`: Xác nhận cuboid `track 5` kéo dài ~2× (frame 0), ghost box `track 90` không có điểm LiDAR (frame 4), và chồng lấp `track 8 & 10` (frame 6).

---

## Slide 4 · T4 · Kiểm tra Holdout (`sequence_05`) & Nguyên nhân gốc

- **Tag:** `lock-d27`
- **Kết quả `ket-qua/flags_holdout.csv`:** **5 cờ** (`cam01` frame 12–19 `calib_step = 0.75 deg`; `track 3` frame 14–15 `implied_speed = 95 m/s`, `accel_spike = 947 m/s^2`; `track 8` frame 14–15 `implied_speed = 91 m/s`, `accel_spike = 943 m/s^2`).
- **Phân loại nguyên nhân gốc (LBL / MDL / SNS / PRC) — khớp `ket-qua/qc6.csv`:**
  - `LBL` (Nhãn): `seq01 track 3` size drift (`size_cv 0.111`); `seq03 track 2` yaw (`180°`), `track 4 & 6` ID swap (`84 m/s`); `seq04 track 5` (`l = 9.50 m`), `track 8 & 10` (BEV IoU `0.95`); `seq05 track 3 & 8` ID swap (`95/91 m/s`)
  - `MDL` (Mô hình): `seq04 track 90` box ma (`0` điểm LiDAR trong `8` frame; IoU 2D–3D `0.04` trên `cam01`, `cam05`)
  - `SNS` (Cảm biến): calib `seq01 cam03` (`1.10°`, từ f8) và `seq05 cam01` (`0.75°`, từ f12); sync `seq03 cam05` (chạy − đỗ `+7.51 px`, chấp nhận cả `PRC`)
  - `PRC` (Quy trình): không có dòng nào

---

## Slide 5 · T5 · Quyết định lô & Phiếu QC 6 (`qc6.csv`) — P4

- **Phiếu QC 6:** `15` dòng camera × sequence → `3` Hold (`SNS`), `2` Rework (`MDL`), `10` Release; cờ đã xem `21/21` đúng, `0` sai
- **Hold — cảm biến, mở lại khi đạt con số:**
  - `seq01 cam03` từ f8 (`1.10°`; xe đỗ `15.84 px`, xe chạy `13.28 px`) → hiệu chỉnh lại, xe đỗ `≤ 3.5 px`, `calib_step < 0.5°`
  - `seq03 cam05` f0–13 (chạy − đỗ `+7.51 px`; dốc `a = 1.981 px/(m/s)`) → bù timestamp, chênh `< 6.0 px`, `a ≈ 0`
  - `seq05 cam01` từ f12 (`0.75°`; xe đỗ `13.40 px`, xe chạy `12.41 px`) → hiệu chỉnh lại, xe đỗ `≤ 3.5 px`, `calib_step < 0.5°`
- **Rework — nhãn, theo track × đoạn frame:**
  - `seq04 track 90` f4–11: xóa box ma (`0` điểm, IoU `0.04`)
  - `seq01 track 3` f10–19 về `size_cv < 0.05`; `seq03 track 2` f6–9 về yaw jump `< 120°`; `seq04 track 5` về `l ∈ [3.0, 6.0] m`; `seq04 track 8 & 10` về BEV IoU `< 0.70`
  - ID swap `seq03 track 4 & 6` (f11), `seq05 track 3 & 8` (f14) → tốc độ bước khung `≤ 40 m/s`
- **Release:** `seq02` cả 3 camera (xe đỗ `1.60–2.07 px`); `5` camera Release khác ở seq01/03/04 có chênh chạy − đỗ trong `[−0.48, +1.46] px`; `seq05 cam03, cam05` xe đỗ `2.29 / 2.18 px`
