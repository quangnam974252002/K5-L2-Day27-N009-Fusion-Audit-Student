# Trình bày nhóm N009 · Day 27 · Kiểm định hợp nhất Camera–LiDAR

---

## Slide 1 · Thông tin nhóm & Tóm tắt quyết định lô

- **Nhóm:** N009 · **Lớp:** K5L2 · **Nhánh:** C
- **Thành viên:** P1 (Trần Đức Hải), P2 (Đào Vũ Ngọc Anh), P3 (Nguyễn Sơn Tùng), P4 (Phạm Quang Nam)
- **Tóm tắt quyết định:**
  - `sequence_01`: Rework (`cam03` lệch calib `1.10 deg`, `track 3` size drift, `track 7` lệch 2D–3D)
  - `sequence_02`: Release (0 cờ)
  - `sequence_03`: Rework (`cam05` lệch sync `9.7 px`, `track 4 & 6` ID swap `84 m/s`)
  - `sequence_04`: Rework (`track 5` kéo dài box, `track 90` ghost box, `track 8 & 10` chồng lấp BEV)
  - `sequence_05` (Holdout): Rework / Hold (`cam01` lệch calib `0.75 deg`, `track 3 & 8` nhảy vị trí / ID swap)

---

## Slide 2 · T1–T2 · Ba nhân chứng, Sức khỏe track & Ngưỡng

- **T1 (Frame 0, `sequence_01`):**
  - Xe đỗ track: `track_id 1, sequence 01; cuboid chưa ôm hết lidar.`
  - Xe chạy track: `track_id 10, sequence 01; cuboid chưa ôm hết lidar.`
  - Nhân chứng bất đồng (nếu có): `một số điểm LiDAR nằm ngoài cuboid ở cả hai track.`
- **T2 (`ket-qua/thresholds.yaml` & `track_health_01..04.csv`):**
  - Ngưỡng đã chọn và lý do từ phân bố: `calib_deg=0.5°` giữ theo tiêu chí lô; `calib_min_frames=3` vì nhiễu sạch tối đa 2 frame, lỗi thật kéo dài 10–12 frame; `moving_px=6` vì camera sạch lệch moving–static tối đa 4.5 px, còn seq03/cam05 đạt 6.3–13.8 px (trung vị 9.7 px). `moving_speed_ms=1.0` tách nhóm đứng yên (25/41, ≤0.75 m/s) khỏi nhóm chạy (16/41, ≥6.77 m/s); `size_cv=0.05` tách 38/41 track có size_cv=0 khỏi seq01/t3 ở 0.1111; `yaw_jump_deg=120` bắt seq03/t2 nhảy 180° trong khi 40/41 track không nhảy. `v_max_car_ms=40` nằm giữa mức bình thường ≤14.1 m/s và ID swap 84.5 m/s; `no_support_frames=3` bắt ghost seq04/t90 có 0 điểm trong 8 frame. Nhánh C: `ground_tol_m=0.30`, `max_bev_iou=0.70` trong ≥2 frame, `max_accel_ms2=60`, `min_iou_2d=0.55`.
  - Tổng hợp bất thường chính: seq01/t3 size drift (`size_cv=0.1111`); seq03/t2 yaw flip (`180°`) và t4/t6 ID swap (`84.5 m/s`); seq04/t90 ghost box (`0` điểm LiDAR trong 8 frame). Ngưỡng BEV được nâng từ 0.50 lên 0.70 sau cờ giả trên seq02 (`IoU=0.52`).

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
- **Phân loại nguyên nhân gốc (LBL / MDL / SNS / PRC):**
  - `LBL` (Nhãn): `seq03` ID swap (`track 4, 6`); `seq04` kéo dài box (`track 5`), ghost box (`track 90`), chồng lấp box (`track 8 & 10`).
  - `MDL` (Mô hình): *(nếu có)*
  - `SNS` (Cảm biến / Calib / Sync): `seq01` lệch calib `cam03`; `seq03` lệch sync `cam05`.
  - `PRC` (Quy trình): *(nếu có)*

---

## Slide 5 · T5 · Quyết định lô & Phiếu QC 6 (`qc6.csv`)

- **Kiểm tra QC 6 (`ket-qua/qc6.csv`):** *(xác nhận mỗi nhận định có một con số — P4)*
- **Quyết định cuối cùng (`ket-qua/decision.md`):**
  - **Release:** `sequence_02` (0 cờ trong `flags_02.csv`)
  - **Hold (kèm điều kiện kiểm thêm):** `sequence_05` (Holdout — kiểm tra thêm `cam01` `calib_step = 0.75 deg` và `track 3, 8` trên CVAT)
  - **Rework (kèm nguyên nhân gốc):** `sequence_01` (`SNS` calib `cam03`, `LBL` `track 3`), `sequence_03` (`SNS` sync `cam05`, `LBL` ID swap `track 4, 6`), `sequence_04` (`LBL` `track 5`, ghost `track 90`, chồng lấp `track 8, 10`)
