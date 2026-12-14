# Báo cáo cá nhân — Đào Vũ Ngọc Anh (2A202603071)

## 1. Thông tin thành viên

- Họ tên: Đào Vũ Ngọc Anh
- MSSV: `2A202603071`
- Email: `ngocanhdaovu1709@gmail.com`
- Bí danh & vai trò trong nhóm: `P2` — Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ đúng tên tệp, triển khai mã nguồn Nhánh C)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  - `v_max_car_ms: 40` (thay cho mặc định `50`): đo trên toàn bộ `seq01..04`, tốc độ bước khung của mọi xe chạy bình thường đều `≤ 14.1 m/s` (`track_health` max `13.36 m/s`), trong khi cặp ID swap `seq03` (`t4`/`t6`, f11–12) vọt lên `84.5 m/s`.
  - `max_accel_ms2: 60.0` (luật mới `accel_spike`): gia tốc nhiễu trên track sạch `≤ 25.8 m/s²`, cặp ID swap `seq03` đạt `849.8 m/s²`.
  - `min_iou_2d: 0.55` (luật mới `iou_2d_3d`): trên các camera sạch (`seq02`), IoU 2D–3D tối thiểu `0.82` (trung vị `0.95`), còn box ma `seq04/t90` rơi xuống `0.03–0.04` và vùng lệch calib/sync rơi xuống `0.30–0.48`.
- **Triển khai Nhánh C:**
  - Viết thêm 5 luật mới trong `scripts/fusion_checks_l2.py` (`floating_box`, `box_overlap_bev`, `accel_spike`, `iou_2d_3d`, `track_gap`).
  - Viết `scripts/branch_c_analysis.py` chạy bảng trung vị xe đỗ/xe chạy theo từng camera, thuật toán CUSUM (nền từ `seq02`: `mu0 = 2.27 px`, `sigma0 = 0.75 px`, `k = 1.50 px`, `h = 10.00 px`) và hồi quy tuyến tính `residual_px = a × speed_ms + b`.
- **Một cờ phụ trách kiểm tra trên CVAT:**
  - `seq01 / frame 10 / cam03 / track 1 & track 7` (`calib_step`, `1.10 deg`, CUSUM bắt đầu từ frame 8, `max S = 185.1`) và `seq04 / frame 5 / track 8` (`box_overlap_bev`, `BEV IoU = 0.95` với `t10`) để xác nhận phân biệt cờ đúng và cờ sai. *(Cập nhật kết quả mắt cuối cùng khớp `ket-qua/audit_log.csv` sau khi hoàn tất lượt mở CVAT của nhóm.)*
- **Một lần đổi ý khi thấy số liệu mới:**
  - Ban đầu đặt luật mới `box_overlap_bev` ở ngưỡng `max_bev_iou = 0.50` (1 frame). Khi chạy thử trên `sequence_02` (sequence sạch), luật báo 1 cờ giả tại frame 0 (`t7` và `t9`, `BEV IoU = 0.52`). Sau khi kiểm tra tọa độ, mình đã nâng ngưỡng lên `max_bev_iou = 0.70` kèm điều kiện `≥ 2` frame liên tiếp để đưa `sequence_02` về `0` cờ.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  - Kết hợp so sánh độ lệch trung vị xe đỗ vs xe chạy với **hệ số góc hồi quy `a` (px/(m/s))** và **CUSUM**: trên `seq01/cam03`, xe đỗ (`15.84 px`) và xe chạy (`13.28 px`) cùng lệch, `a = -0.127 ≈ 0`, `b = 13.21 px`, CUSUM nhảy bậc đúng frame 8 → **Calibration (`SNS`)**; ngược lại trên `seq03/cam05`, xe đỗ khớp (`2.08 px`), xe chạy lệch (`9.59 px`), `a = 1.981 px/(m/s)`, `b = 1.28 px` → **Đồng bộ thời gian (`SNS`/`PRC`)**.

## 3. Bằng chứng

- Mã nguồn Nhánh C: `scripts/fusion_checks_l2.py` (thêm 5 luật mới), `scripts/branch_c_analysis.py` (CUSUM & hồi quy theo vận tốc).
- Các tệp đã chạy/cập nhật trong `ket-qua/`: `track_health_01..04.csv`, `thresholds.yaml`, `flags_01..04.csv`, `check_report.md`, `audit_log.csv` (khởi tạo khung), và chạy `flags_holdout.csv` (T4) + kiểm mốc `labkit --checkpoint`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time-sync)** giữa ảnh camera và dữ liệu LiDAR/nhãn cuboid. Vì xe đỗ đứng yên nên dù chênh lệch thời gian `Δt`, vị trí vẫn khớp; còn xe đang chạy đã di chuyển thêm quãng đường `v × Δt` nên hình chiếu cuboid trượt khỏi thân xe trên ảnh. Mã nguyên nhân gốc: **`SNS`** (lệch timestamp/đồng bộ cảm biến) hoặc **`PRC`** (lỗi quy trình ghép cặp frame theo thời gian).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để **tránh rò rỉ dữ liệu (data leakage) và khớp quá mức (overfitting)** bộ ngưỡng vào tập kiểm tra `sequence_05` (hold-out). Nếu xem kết quả trên `sequence_05` rồi mới chỉnh ngưỡng thì không còn đánh giá khách quan được khả năng tổng quát hóa của bộ kiểm tra trên dữ liệu mới chưa từng thấy.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - **Nguyên nhân 1 (ID swap / nhầm ID):** Người gán nhãn hoặc bộ tracking hoán đổi `track_id` giữa hai xe ở hai frame liên tiếp (như cặp `t4`/`t6` ở `seq03` f11–12), khiến tâm cuboid "nhảy" sang xe khác.
     - **Nguyên nhân 2 (Đặt sai vị trí box / nối track qua khoảng mất dữ liệu):** Cuboid bị vẽ sai tọa độ đột ngột ở một frame, hoặc hệ thống nối nhầm hai đoạn track cách nhau một khoảng trống.
     - **Một lượt mở ảnh để phân biệt:** Mở ảnh (và khung 3D CVAT) tại đúng frame xảy ra bước nhảy (`frame_to`) của `track_id` bị gắn cờ: nếu cuboid mang `track_id` đó đang ôm khít một chiếc xe thật khác ở vị trí mới thì là **ID swap (`LBL`)**; nếu cuboid nằm lệch khỏi xe thật hoặc nhảy vào khoảng trống/nhảy qua đoạn đứt thì là **lỗi đặt box (`LBL`) / nối track (`PRC`)**.
