# Báo cáo cá nhân — Trần Đức Hải

## 1. Thông tin thành viên

- Họ tên: Trần Đức Hải
- MSSV: 2A202603151
- Email: dstranhai24@gmail.com
- Bí danh & vai trò trong nhóm: P1 — Trưởng guideline, chốt ngưỡng `thresholds.yaml` và ghi lý do từ phân bố.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: `size_cv=0.05`; 38/41 track có `size_cv=0`, hai track ở `0.021`, còn seq01/track 3 ở `0.1111`. Luật báo khi thay đổi vượt `2 × size_cv`, nên ngưỡng 0.05 tương ứng mức thay đổi trên 10%. Tôi cũng chốt `yaw_jump_deg=120` vì 40/41 track có bước nhảy 0°, còn seq03/track 2 nhảy 180°; và `moving_speed_ms=1.0` vì track đứng yên không quá 0.75 m/s, trong khi track chạy từ 6.77 m/s.
- Một cờ nhóm dùng làm đối chiếu: `size_drift` ở sequence 01, track 3, frame 10–19; `size_cv=0.1111`, kích thước lệch 25% so với các frame đầu. 
- Một lần đổi ý khi thấy số liệu mới: ngưỡng mẫu `v_max_car_ms=50` được hạ xuống `40` sau khi đối chiếu tốc độ bước khung bình thường tối đa 14.1 m/s với ID swap seq03/track 4 và 6 đạt 84.5 m/s; khoảng cách này vẫn đủ rộng để tránh gắn cờ xe bình thường.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: calibration làm xe đỗ và xe chạy lệch gần như nhau; đồng bộ làm xe đỗ khớp nhưng xe chạy lệch tăng theo tốc độ. Nhóm ghi nhận seq01/cam03 có xe đỗ lệch 15.84 px và xe chạy lệch 13.28 px, còn seq03/cam05 có xe đỗ lệch 2.08 px và xe chạy lệch 9.59 px.

## 3. Bằng chứng

- `ket-qua/thresholds.yaml`: ngưỡng và căn cứ chọn ngưỡng.
- `ket-qua/track_health_01.csv` đến `track_health_04.csv`: phân bố sức khỏe track dùng để chốt ngưỡng.
- `ket-qua/check_report.md`: kết quả xác nhận cờ, so sánh calibration/đồng bộ và ước lượng recall nhánh C.
- `ket-qua/present.md`: phần T2, ngưỡng và số liệu do P1 tổng hợp cho slide 2.
- Quan sát T1 tại sequence 01, frame 0: track 1 (xe đỗ) và track 10 (xe chạy) có một số điểm LiDAR nằm ngoài cuboid.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là lệch đồng bộ thời gian vì xe đỗ vẫn khớp còn xe chạy bị lệch; mã nguyên nhân là `SNS` hoặc `PRC`.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 là holdout độc lập, đánh giá ngưỡng đã chọn trên sequence 01–04; chỉnh ngưỡng sau khi xem holdout sẽ làm kết quả đánh giá thiên lệch.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:Do ID nhảy vị trí cuboid giữa hai frame hoặc đồng bộ sai làm khoảng thời gian tính vận tốc không đúng. 
