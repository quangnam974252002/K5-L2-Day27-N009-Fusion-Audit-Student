# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: N009 (K5L2)
- Nhánh thực hiện: C
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `16 / 30` lượt (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27` (**5 cờ**):

- `cam01` (frame 12–19): `calib_step = 0.75 deg` (lệch calibration).
- `track 3` (frame 14–15): `implied_speed = 95 m/s`, `accel_spike = 947 m/s^2`.
- `track 8` (frame 14–15): `implied_speed = 91 m/s`, `accel_spike = 943 m/s^2`.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- `sequence_01`: Rework (`cam03` lệch calibration `1.10 deg`, `track 3` size drift, `track 7` lệch 2D–3D).
- `sequence_02`: Release (0 cờ trong `flags_02.csv`).
- `sequence_03`: Rework (`cam05` lệch sync `9.7 px`, `track 4 & 6` ID swap `84 m/s`).
- `sequence_04`: Rework (`track 5` kéo dài box, `track 90` ghost box, `track 8 & 10` chồng lấp BEV).
- `sequence_05` (Holdout): Rework / Hold (`cam01` lệch calibration `0.75 deg`, `track 3 & 8` nhảy vị trí / ID swap).

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
