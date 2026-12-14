# Báo cáo cá nhân — NguyenSonTung-2A202603053

## 1. Thông tin thành viên

- Họ tên: Nguyễn Sơn Tùng
- MSSV: 2A202603053
- Email: sontung18072004@gmail.com
- Bí danh & vai trò trong nhóm: P3 — Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt) kiêm Điều phối (giữ giờ, 5 slide)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đóng góp giữ quỹ mở ảnh tối đa 30 lượt; tổng hợp 16 cờ từ `flags_01..04.csv` (`sequence_01`: 3, `sequence_02`: 0, `sequence_03`: 8, `sequence_04`: 5) và 5 cờ từ `flags_holdout.csv` (`sequence_05`: 5) để mở kiểm tra có mục tiêu (tổng 21/30 lượt).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_01` / frame 8 / `cam03` (`calib_step: 1.10 deg`) — **Đúng**, vì trên ảnh `cam03` các cuboid chiếu lên bị lệch rõ so với thân xe trong khi `cam01` và `cam05` khớp.
- Một lần đổi ý khi thấy số liệu mới: Khi thấy `flags_04.csv` báo `iou_2d_3d = 0.04` ở `track 90` (`cam01`, `cam05`), ban đầu nghi lệch calib/sync; nhưng khi mở CVAT xem 3D point cloud thấy `track 90` là ghost box không có điểm LiDAR bên trong nên chuyển sang xác định nguyên nhân nhãn (`LBL`).
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Lệch calibration làm cả xe đỗ và xe chạy lệch giống nhau trên ảnh, còn lệch đồng bộ thời gian khiến xe đỗ vẫn khớp nhưng xe chạy bị trượt khỏi thân xe theo vận tốc.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - `ket-qua/audit_log.csv`: Ghi nhận 21 lượt mở ảnh từ `flags_01..04.csv` và `flags_holdout.csv` (trong quỹ 30 lượt, cột `reviewer` ghi `P3`).
  - `ket-qua/present.pdf`: Khung 5 slide trình bày của nhóm N009.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Lỗi đồng bộ thời gian (sync) giữa camera và LiDAR/nhãn; mã nguyên nhân gốc là `SNS` (Cảm biến / Đồng bộ).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Để tránh chỉnh ngưỡng theo kết quả tập kiểm tra (holdout), đảm bảo đánh giá khách quan khả năng tổng quát hóa của bộ ngưỡng trên dữ liệu chưa thấy.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Hai nguyên nhân có thể là (1) **ID swap** (hoán đổi track ID giữa hai xe ở hai vị trí khác nhau) hoặc (2) **nhãn nhảy vị trí / sai kích thước hoặc sai đồng bộ nặng**. Mở ảnh CVAT tại frame xảy ra bước nhảy (và frame liền trước) để xem hộp có nhảy sang xe khác (ID swap) hay vẫn bám cùng một xe nhưng lệch thời gian/vị trí.
