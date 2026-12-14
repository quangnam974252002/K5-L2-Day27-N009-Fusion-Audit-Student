# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: N009 (K5L2)
- Nhánh thực hiện: C
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `21 / 30` lượt (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27` (**5 cờ**):

- `cam01` (frame 12–19): `calib_step = 0.75 deg` (lệch calibration).
- `track 3` (frame 14–15): `implied_speed = 95 m/s`, `accel_spike = 947 m/s^2`.
- `track 8` (frame 14–15): `implied_speed = 91 m/s`, `accel_spike = 943 m/s^2`.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`). Lỗi cảm biến (`SNS`) → **Hold** chờ hiệu chỉnh/đồng bộ lại; lỗi nhãn hoặc box ma (`LBL`/`MDL`) → **Rework**. Cờ đã xem: `21/21` đúng, `0` sai.

- `sequence_01`:
  - **Hold** `cam03` từ frame 8 (`SNS`, calibration): `calib_step 1.10°`; xe đỗ `15.84 px`, xe chạy `13.28 px`; CUSUM bắt đầu f8. Mở lại khi hiệu chỉnh lại và xe đỗ `≤ 3.5 px`, `calib_step < 0.5°`. IoU 2D–3D `track 7` (`0.48`) kiểm lại sau hiệu chỉnh.
  - **Rework** `track 3` f10–19 (`LBL`): `size_cv 0.111` (lệch 25%). Mở lại khi `size_cv < 0.05`.
  - **Release** `cam01`, `cam05` (xe đỗ `2.41 / 2.44 px`).
- `sequence_02`: **Release** cả 3 camera (0 cờ; xe đỗ `1.60–2.07 px`).
- `sequence_03`:
  - **Hold** `cam05` f0–13 (`SNS`, đồng bộ; chấp nhận `PRC`): chạy − đỗ `+7.51 px`, dốc `a = 1.981 px/(m/s)`. Mở lại khi bù timestamp và chênh `< 6.0 px`. IoU `track 8 / 10` (`0.44 / 0.42`) kiểm lại sau đồng bộ.
  - **Rework** `track 2` f6–9 (`LBL`): yaw nhảy `180°`. Mở lại khi `< 120°`.
  - **Rework** `track 4 & 6` f11–12 (`LBL`, ID swap): `84 m/s`, `850 / 844 m/s²`. Mở lại khi tốc độ bước khung `≤ 40 m/s`.
  - **Release** `cam01`, `cam03` (chạy − đỗ `−0.48 / +0.17 px`).
- `sequence_04`:
  - **Rework** `track 90` f4–11 (`MDL`, box ma; chấp nhận `LBL`): `0` điểm LiDAR trong `8` frame; IoU `0.04` trên `cam01`, `cam05`. Xóa box.
  - **Rework** `track 5` f0–19 (`LBL`): `l = 9.50 m`. Mở lại khi `l ∈ [3.0, 6.0] m`.
  - **Rework** `track 8 & 10` f2–14 (`LBL`): BEV IoU `0.95`. Mở lại khi `< 0.70`.
  - **Release** `cam03` (chạy − đỗ `+1.12 px`).
- `sequence_05` (Holdout):
  - **Hold** `cam01` từ frame 12 (`SNS`, calibration): `calib_step 0.75°`; f12–19 xe đỗ `13.40 px`, xe chạy `12.41 px`; CUSUM bắt đầu f12. Mở lại khi hiệu chỉnh lại và xe đỗ `≤ 3.5 px`, `calib_step < 0.5°`.
  - **Rework** `track 3 & 8` f14–15 (`LBL`, ID swap): `95 / 91 m/s`, `947 / 943 m/s²`. Mở lại khi tốc độ bước khung `≤ 40 m/s`.
  - **Release** `cam03`, `cam05` (xe đỗ `2.29 / 2.18 px`).

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
