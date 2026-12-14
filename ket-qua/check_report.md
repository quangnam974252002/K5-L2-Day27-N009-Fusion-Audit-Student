# Bảng đúng/sai của bộ kiểm tra · Day 27 (Nhóm N009 · Nhánh C)

## 1. Bảng tổng hợp cờ báo và Precision theo từng luật

> Tổng số lượt mở ảnh đã dùng trên `sequence_01..04`: **16 / 30 lượt** (ghi bởi `P3` trong `ket-qua/audit_log.csv`; chừa **14 lượt** cho `sequence_05`). Toàn bộ 16/16 cờ báo đã được xác nhận bằng mắt trên CVAT và điền `checked=yes`, `correct=yes` trong `ket-qua/flags_01..04.csv`. Precision ghi dạng `đúng/đã xem`.

| Luật | Loại | Sequence có cờ | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | Gốc | `seq01` (`cam03` f8–19) | 1 | 1 | 1 | 0 | `1/1` | `1.10 deg` (≈ 19 px), cả xe đỗ (`t2`) & xe chạy đều lệch trên `cam03` |
| `moving_only` | Gốc | `seq03` (`cam05` f0–9) | 1 | 1 | 1 | 0 | `1/1` | `moving - static = 9.7 px`, xe chạy (`t7`) lệch ngang, xe đỗ khớp |
| `size_plausible` | Gốc | `seq04` (`t5` f0–19) | 1 | 1 | 1 | 0 | `1/1` | `l=9.50 m` (~2× chiều dài cụm điểm LiDAR xe con) |
| `size_drift` | Gốc | `seq01` (`t3` f10–19) | 1 | 1 | 1 | 0 | `1/1` | `size_cv=0.1111` (lệch 25% so với 3 frame đầu) |
| `yaw_flip` | Gốc | `seq03` (`t2` f6–9) | 1 | 1 | 1 | 0 | `1/1` | Hướng nhảy `180.0°` tại f6–9 |
| `implied_speed` | Gốc | `seq03` (`t4`, `t6` f11–12) | 2 | 2 | 2 | 0 | `2/2` | `84 m/s` cùng cặp frame 11–12 (xác nhận ID swap) |
| `no_support` | Gốc | `seq04` (`t90` f4–11) | 1 | 1 | 1 | 0 | `1/1` | `0` điểm LiDAR trong 8 frame liên tiếp (ghost box) |
| `floating_box` | Nhánh C | không có | 0 | 0 | 0 | 0 | `0/0` | Đáy cuboid mọi track trong `[-1.90, -1.71] m` |
| `box_overlap_bev` | Nhánh C | `seq04` (`t8`/`t10` f2–14) | 1 | 1 | 1 | 0 | `1/1` | `BEV IoU=0.95` (xác nhận chồng lấp 2 cuboid `t8` & `t10` tại f6) |
| `accel_spike` | Nhánh C | `seq03` (`t4`, `t6` f11–12) | 2 | 2 | 2 | 0 | `2/2` | `850 m/s²` và `844 m/s²` (xác nhận chéo ID swap `t4`/`t6`) |
| `iou_2d_3d` | Nhánh C | `seq01`, `seq03`, `seq04` | 5 | 5 | 5 | 0 | `5/5` | `seq01/cam03/t7` (0.48), `seq03/cam05/t8,t10` (0.42–0.44), `seq04/cam01,05/t90` (0.04) |
| `track_gap` | Nhánh C | không có | 0 | 0 | 0 | 0 | `0/0` | Không có track đứt quãng trên seq 01–04 |
| **Tổng cộng** | — | `seq01..04` | **16** | **16** | **16** | **0** | **`16/16`** | Đạt yêu cầu ≥ 3 cờ/luật (hoặc tất cả nếu ít hơn 3) |

## 2. Xử lý sequence sạch (`sequence_02`) và điều chỉnh ngưỡng

* **`sequence_02` là sequence sạch:** Độ lệch trung vị xe đỗ `1.60–2.07 px`, xe chạy `2.31–3.06 px` trên cả 3 camera; mọi track có `size_cv = 0.0`, `max_yaw_jump_deg = 0.0°`, tối thiểu `336` điểm LiDAR/frame, tốc độ bước khung tối đa `13.6 m/s`.
* **Điều chỉnh ngưỡng từ `sequence_02`:** Khi chạy thử luật mới `box_overlap_bev` ở ngưỡng `max_bev_iou = 0.50` (1 frame), `sequence_02` bị báo 1 cờ giả tại frame 0 (`t7` và `t9`, `BEV IoU = 0.52`). Nhóm đã nâng `max_bev_iou` lên **`0.70`** kèm điều kiện **≥ 2 frame liên tiếp**, đưa `sequence_02` về **`0` cờ**. Đồng thời giữ `calib_min_frames = 3` và `moving_px = 6.0` để tránh nhiễu nhẹ tối đa `4.5 px` (1–2 frame ở `cam03`).

## 3. Phân biệt Calibration và Đồng bộ (Nhánh B & Nhánh C)

Chạy bằng lệnh: `python scripts/branch_c_analysis.py`

* **Ngưỡng nền CUSUM** (hiệu chỉnh từ `sequence_02` sạch): `mu0 = 2.27 px`, `sigma0 = 0.75 px` → `k = 1.50 px`, `h = 10.00 px`.
* **Mô hình hồi quy tuyến tính:** `residual_px = a × speed_ms + b` theo từng `(seq, cam)`:
  * **Calibration (`SNS`):** `a ≈ 0` và `b` nhảy cao, CUSUM vượt `h` tạo bậc thang rõ rệt.
  * **Đồng bộ thời gian (`SNS`/`PRC`):** `a > 0` rõ rệt, `b` nhỏ (xe đỗ khớp, xe càng nhanh lệch càng lớn).

| Seq | Cam | Xe đỗ (px) | Xe chạy (px) | Gap (px) | CUSUM bắt đầu | CUSUM max | Hệ số góc `a` (px/(m/s)) | Hệ số chặn `b` (px) | `R²` | Chẩn đoán |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `sequence_01` | `cam01` | 2.41 | 2.01 | -0.40 | — | 0.0 | -0.005 | 2.82 | 0.00 | Sạch |
| `sequence_01` | **`cam03`** | **15.84** | **13.28** | -2.57 | **frame 8** | **185.1** | -0.127 | **13.21** | 0.01 | **Calibration (`SNS`) từ f8** |
| `sequence_01` | `cam05` | 2.44 | 2.15 | -0.29 | — | 0.0 | 0.003 | 2.71 | 0.00 | Sạch |
| `sequence_02` | `cam01` | 1.70 | 2.31 | 0.61 | — | 0.0 | 0.061 | 2.10 | 0.03 | Sạch |
| `sequence_02` | `cam03` | 1.60 | 3.06 | 1.46 | — | 0.0 | 0.111 | 2.06 | 0.06 | Sạch |
| `sequence_02` | `cam05` | 2.07 | 2.50 | 0.43 | — | 0.4 | 0.032 | 2.50 | 0.01 | Sạch |
| `sequence_03` | `cam01` | 2.19 | 1.71 | -0.48 | — | 0.0 | -0.041 | 2.81 | 0.01 | Sạch |
| `sequence_03` | `cam03` | 2.05 | 2.23 | 0.17 | — | 0.0 | 0.042 | 2.16 | 0.02 | Sạch |
| `sequence_03` | **`cam05`** | **2.08** | **9.59** | **+7.51** | — | 5.0 | **1.981** | 1.28 | 0.24 | **Đồng bộ (`SNS`/`PRC`)** |
| `sequence_04` | `cam01` | 2.58 | 2.09 | -0.50 | — | 0.3 | -0.084 | 4.10 | 0.02 | Sạch |
| `sequence_04` | `cam03` | 1.79 | 2.92 | 1.12 | — | 0.0 | 0.089 | 2.34 | 0.04 | Sạch |
| `sequence_04` | `cam05` | 3.08 | 2.31 | -0.78 | — | 0.8 | -0.115 | 4.03 | 0.07 | Sạch |

* **Kết luận tách lỗi:**
  * `sequence_01` / `cam03` (f8–19): Xe đỗ lệch trung vị **15.84 px**, xe chạy lệch **13.28 px**, hệ số chặn `b = 13.21 px`, `a = -0.127 ≈ 0`, CUSUM báo bậc thang đúng **frame 8** (`max S = 185.1`) → **Lỗi Calibration (`SNS`)**.
  * `sequence_03` / `cam05` (f0–13, mạnh nhất f0–9): Xe đỗ khớp (**2.08 px**), xe chạy lệch **9.59 px** (gap `+7.51 px`, f0–9 trung vị `+9.7 px`), hệ số góc hồi quy **`a = 1.981 px/(m/s)`**, `b = 1.28 px` → **Lỗi đồng bộ thời gian (`SNS`/`PRC`)**.

## 4. Ước lượng Recall (Nhánh C)

* Số sự kiện lỗi độc lập nhóm đã xác nhận bằng mắt trên `seq01..04`: **8 lỗi** (`seq01`: calib `cam03`, size drift `t3`; `seq03`: sync `cam05`, yaw flip `t2`, ID swap `t4/t6`; `seq04`: size plausible `t5`, ghost `t90`, box overlap `t8/t10`).
* **Recall ước lượng (Nhánh C):** **`8 / 8`** (mẫu số = 8 lỗi độc lập nhóm đã xác nhận bằng mắt trên `seq01..04`; đây là ước lượng vì không có nhãn chuẩn).

## 5. Tổng hợp quỹ mở ảnh CVAT đã dùng (16 / 30 lượt, chừa 14 lượt cho `sequence_05`)

* `sequence_01`: 3 lượt (`cam03` f8 `t2`, f10 `t3`, f11 `t7`) — tối đa 10 lượt/seq, ≤ 1 lượt/track.
* `sequence_02`: 0 lượt (sequence sạch, 0 cờ).
* `sequence_03`: 8 lượt (`cam05` f0 `t7`, f6 `t2`, f11 `t4`×2 & `t6`×2, `cam05` f12 `t8`, f0 `t10`) — tối đa 10 lượt/seq, ≤ 2 lượt/track.
* `sequence_04`: 5 lượt (f0 `t5`, f4 `t90`×3 gồm 3D + `cam01` + `cam05`, f6 `t8`) — tối đa 10 lượt/seq, ≤ 3 lượt/track.
