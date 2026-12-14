# Quyết định bàn giao · Day 27 (Nhóm N009 · Nhánh C)

> Trưởng QC (P4) soạn từ `ket-qua/check_report.md`, `ket-qua/flags_0*.csv`, `ket-qua/flags_holdout.csv` và `ket-qua/audit_log.csv`.

**Quy ước đếm trong `qc6.csv`:** mỗi dòng camera × sequence chỉ đếm các cờ gắn với camera đó (cột `cam` trong tệp cờ: `calib_step`, `moving_only`, `iou_2d_3d`). Các cờ mức track không gắn camera (`size_drift`, `yaw_flip`, `implied_speed`, `accel_spike`, `size_plausible`, `no_support`, `box_overlap_bev`) được quyết định riêng theo track × đoạn frame ở bảng dưới. Tổng cờ đã xem trên seq 01–05: **21/21 đúng** (16 trên seq 01–04, 5 trên seq 05), **0 cờ sai**.

**Mức mở lại cho calibration:** trung vị xe đỗ ≤ 3.5 px, vì 12 camera không lỗi trên seq 01–05 có trung vị xe đỗ 1.60–3.08 px (cao nhất `sequence_04` / `cam05`).

**Quy ước Hold/Rework:** lỗi cảm biến (`SNS`) → **Hold** vì người gán nhãn không sửa được, phải chờ hiệu chỉnh hoặc đồng bộ lại. Lỗi nhãn hoặc box ma (`LBL`/`MDL`) → **Rework** để trả về sửa nhãn.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| `sequence_01` | `cam03` từ frame 8 (f8–19) | **Hold** · `SNS` (calibration) | `calib_step` 1.10° (≈ 19.8 px); trung vị xe đỗ 15.84 px, xe chạy 13.28 px (cùng lệch); hệ số chặn b = 13.21 px, a = −0.127 ≈ 0; CUSUM bắt đầu f8 (max 185.1) | Hiệu chỉnh lại extrinsic `cam03`, chiếu lại f8–19; mở lại khi trung vị xe đỗ ≤ 3.5 px và `calib_step` < 0.5° |
| `sequence_01` | `cam03` · track 7, f11–19 | Theo dòng `cam03` ở trên | IoU 2D–3D 0.48 (< 0.55), cùng đoạn với lỗi calib | Kiểm lại IoU ≥ 0.55 sau khi hiệu chỉnh `cam03`; không sửa nhãn |
| `sequence_01` | track 3, f10–19 | **Rework** · `LBL` | `size_drift`: `size_cv` 0.111 (ngưỡng 0.05), lệch 25% so với 3 frame đầu | Chỉnh kích thước cuboid f10–19 về kích thước f0–9; mở lại khi `size_cv` < 0.05 |
| `sequence_01` | `cam01`, `cam05` | **Release** | Trung vị xe đỗ 2.41 / 2.44 px; 0 cờ camera | — |
| `sequence_02` | cả 3 camera, mọi track | **Release** | 0 cờ; xe đỗ 1.60–2.07 px, xe chạy 2.31–3.06 px; `size_cv` = 0.0; yaw jump 0.0° | — |
| `sequence_03` | `cam05`, f0–13 (mạnh nhất f0–9) | **Hold** · `SNS` (đồng bộ; chấp nhận `PRC`) | Xe đỗ 2.08 px khớp, xe chạy 9.59 px; chênh +7.51 px (f0–9: 9.7 px > 6.0); hệ số dốc a = 1.981 px/(m/s), b = 1.28 px | Bù độ lệch timestamp `cam05`, chiếu lại f0–13; mở lại khi chênh xe chạy − xe đỗ < 6.0 px và a ≈ 0 |
| `sequence_03` | `cam05` · track 8 (f12–15), track 10 (f0–4) | Theo dòng `cam05` ở trên | IoU 2D–3D 0.44 và 0.42 (< 0.55), cùng camera lỗi đồng bộ | Kiểm lại IoU ≥ 0.55 sau khi đồng bộ; không sửa nhãn |
| `sequence_03` | track 2, f6–9 | **Rework** · `LBL` | `yaw_flip`: hướng nhảy 180.0° (ngưỡng 120°) | Lật lại yaw f6–9; mở lại khi `max_yaw_jump_deg` < 120° |
| `sequence_03` | track 4 & 6, f11–12 | **Rework** · `LBL` | ID swap: `implied_speed` 84 m/s (ngưỡng 40), `accel_spike` 850 / 844 m/s² (ngưỡng 60) | Đổi lại ID từ f11; mở lại khi tốc độ bước khung ≤ 40 m/s |
| `sequence_03` | `cam01`, `cam03` | **Release** | Chênh chạy − đỗ −0.48 / +0.17 px; 0 cờ camera | — |
| `sequence_04` | track 90, f4–11 | **Rework** · `MDL` (box ma; chấp nhận `LBL`) | `no_support`: 0 điểm LiDAR trong 8 frame liên tiếp; IoU 2D–3D 0.04 trên `cam01` và `cam05` | Xóa box track 90 f4–11; mở lại khi `no_support` và `iou_2d_3d` = 0 cờ |
| `sequence_04` | track 5, f0–19 | **Rework** · `LBL` | `size_plausible`: l = 9.50 m (khoảng xe con 3.0–6.0 m), ≈ 2× cụm điểm LiDAR | Co chiều dài cuboid ôm cụm điểm; mở lại khi l ∈ [3.0, 6.0] m |
| `sequence_04` | track 8 & 10, f2–14 | **Rework** · `LBL` | `box_overlap_bev`: BEV IoU 0.95 (ngưỡng 0.70) trên cùng một xe | Gộp về một track, xóa box trùng; mở lại khi BEV IoU < 0.70 |
| `sequence_04` | `cam03` | **Release** | Chênh chạy − đỗ +1.12 px; 0 cờ camera | — |
| `sequence_05` | `cam01` từ frame 12 (f12–19) | **Hold** · `SNS` (calibration) | `calib_step` 0.75° (≈ 13.5 px, > 0.5°); f12–19 xe đỗ 13.40 px, xe chạy 12.41 px (cùng lệch); f0–11 xe đỗ 2.31 px; CUSUM bắt đầu f12 (max 74.6); a = −0.197 ≈ 0, b = 7.91 px | Hiệu chỉnh lại extrinsic `cam01`, chiếu lại f12–19; mở lại khi `calib_step` < 0.5° và trung vị xe đỗ ≤ 3.5 px |
| `sequence_05` | track 3 & 8, f14–15 | **Rework** · `LBL` | ID swap: `implied_speed` 95 / 91 m/s (ngưỡng 40), `accel_spike` 947 / 943 m/s² (ngưỡng 60) | Đổi lại ID từ f14; mở lại khi tốc độ bước khung ≤ 40 m/s |
| `sequence_05` | `cam03`, `cam05` | **Release** | Xe đỗ 2.29 / 2.18 px; chênh chạy − đỗ +0.33 / −0.09 px; 0 cờ camera | — |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).

