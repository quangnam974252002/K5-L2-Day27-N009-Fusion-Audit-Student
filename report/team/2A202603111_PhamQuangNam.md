# Báo cáo cá nhân — Phạm Quang Nam (2A202603111)

## 1. Thông tin thành viên

- Họ tên: Phạm Quang Nam
- MSSV: `2A202603111`
- Email: `quangnam97425@gmail.com`
- Bí danh & vai trò trong nhóm: `P4` — Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  - Không phụ trách chốt `thresholds.yaml` (phần của `P1`). Phần mình đề xuất là **mức mở lại** cho các dòng Hold/Rework trong `qc6.csv`, lấy từ ngưỡng đã khóa và phân bố thực tế:
    - Calibration: trung vị xe đỗ `≤ 3.5 px` và `calib_step < 0.5°`. Căn cứ: 12 camera không lỗi trên `seq01..05` có trung vị xe đỗ `1.60–3.08 px`.
    - Đồng bộ: chênh xe chạy − xe đỗ `< 6.0 px` (bằng `moving_px`) và hệ số dốc `a ≈ 0`. Căn cứ: camera sạch có chênh trong `[−0.78, +1.46] px`, còn `seq03 / cam05` là `+7.51 px`.
    - Nhãn: `size_cv < 0.05`, yaw jump `< 120°`, tốc độ bước khung `≤ 40 m/s`, BEV IoU `< 0.70`, `l ∈ [3.0, 6.0] m` (khớp ngưỡng đã khóa).
- **Phiếu QC 6 và quyết định:**
  - Lập `ket-qua/qc6.csv` gồm `15` dòng camera × sequence: `3` Hold (`SNS`), `2` Rework (`MDL`), `10` Release; cờ đã xem `21/21` đúng, `0` sai.
  - Lập `ket-qua/decision.md` gồm `17` quyết định ở đơn vị nhỏ nhất (camera từ frame k, hoặc track × đoạn frame), mỗi dòng có con số làm bằng chứng và điều kiện mở lại.
  - Quy ước: lỗi cảm biến (`SNS`) → Hold vì người gán nhãn không sửa được; lỗi nhãn / box ma (`LBL` / `MDL`) → Rework.
- **Một cờ đã kiểm chéo (seq / frame / track / camera, đúng hay sai, vì sao):**
  - `sequence_05` / frame 12–19 / `cam01` (`calib_step = 0.75°`) — **Đúng**. Mình tách số liệu theo đoạn frame bằng `scripts/branch_c_analysis.py` và `fusion_checks_l2.load_context`: f0–11 xe đỗ `2.31 px`; f12–19 xe đỗ `13.40 px`, xe chạy `12.41 px`; CUSUM bắt đầu f12 (`max 74.6`). Cùng lúc `cam03` / `cam05` vẫn `2.29 / 2.18 px`, nên lỗi nằm riêng ở `cam01` từ frame 12. Kết quả khớp lượt mở ảnh của `P3` trong `audit_log.csv`.
- **Một lần đổi ý khi thấy số liệu mới:**
  - Ban đầu mình đặt điều kiện mở lại calibration là trung vị xe đỗ `≤ 3 px`. Khi rà lại bảng xe đỗ / xe chạy cho cả 15 camera, mình thấy `seq04 / cam05` không có lỗi nhưng xe đỗ đã `3.08 px`, nên mức `3 px` sẽ đánh trượt cả một camera sạch. Mình nâng lên `≤ 3.5 px` và sửa đồng bộ trong `qc6.csv`, `decision.md`, `present.md` / `present.pdf` và `group_report.md`.
  - Ngoài ra, bản tóm tắt cũ trong slide và `group_report.md` ghi "Rework cả `sequence_01/03/04`". Mình đổi sang đơn vị nhỏ nhất, ví dụ "Hold `cam03` từ frame 8" + "Rework `track 3` f10–19", để khớp `decision.md`.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  - So **xe đỗ với xe chạy trên cùng camera, cùng đoạn frame**:
    - Calibration: cả hai cùng lệch và lệch từ một frame trở đi. Ví dụ `seq05 / cam01` f12–19: xe đỗ `13.40 px`, xe chạy `12.41 px` (≈ `0.75°` × 18 px/độ ≈ `13.5 px`); `seq01 / cam03`: `15.84 / 13.28 px` từ f8.
    - Đồng bộ: xe đỗ khớp, xe chạy lệch theo tốc độ. Ví dụ `seq03 / cam05`: xe đỗ `2.08 px`, xe chạy `9.59 px`, dốc `a = 1.981 px/(m/s)`.

## 3. Bằng chứng

- `ket-qua/qc6.csv`: toàn bộ 15 dòng (seq01–05 × `cam01` / `cam03` / `cam05`).
- `ket-qua/decision.md`: toàn bộ 17 dòng quyết định, quy ước đếm cờ, quy ước Hold/Rework và mức mở lại `≤ 3.5 px`.
- `ket-qua/present.md` / `ket-qua/present.pdf`: Slide 5 (Phiếu QC 6 và quyết định); cập nhật phần tóm tắt quyết định ở Slide 1, phân loại nguyên nhân gốc ở Slide 4 cho khớp `qc6.csv`, và điền số liệu ngưỡng còn trống ở Slide 2; xuất PDF 5 slide.
- `ket-qua/flags_holdout.csv`: điền `checked = yes`, `correct = yes` cho 5 cờ `sequence_05`, khớp 5 lượt xác nhận trong `audit_log.csv`.
- `report/team/group_report.md`: mục 4 (Quyết định bàn giao và điều kiện), đồng bộ với `decision.md`.
- Phân tích `sequence_05`: chạy `scripts/branch_c_analysis.py` cho `seq01..05` (số `seq01..04` trùng khớp `check_report.md`), tách thêm f0–11 / f12–19 cho `seq05`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR. Xe đỗ không di chuyển nên lệch thời gian `Δt` không làm lệch hình chiếu; xe chạy đã đi thêm `v × Δt` nên cuboid trượt khỏi thân xe, và độ lệch tăng theo tốc độ. Mã nguyên nhân: **`SNS`** (chấp nhận cả **`PRC`** nếu lỗi do bước ghép frame theo timestamp). Trường hợp của nhóm là `seq03 / cam05`: xe đỗ `2.08 px`, xe chạy `9.59 px`, hệ số dốc `a = 1.981 px/(m/s)`. Nếu là calibration thì xe đỗ cũng phải lệch như xe chạy.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để `sequence_05` là phép thử thật cho bộ ngưỡng. Nếu xem kết quả `seq05` rồi mới chỉnh ngưỡng, precision / recall báo ra sẽ đẹp giả vì ngưỡng đã được "khớp" vào chính dữ liệu kiểm tra. Nhóm khóa bằng tag `lock-d27` rồi chạy `seq05` một lần: bộ ngưỡng báo `5` cờ, `5/5` đúng, và lỗi calib `cam01` (`0.75°`) mới được bắt dù không có trong `seq01..04`. Đó là bằng chứng ngưỡng tổng quát được, không chỉ thuộc lòng `seq01..04`.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - **Nguyên nhân 1 — ID swap (`LBL`):** hai xe bị đổi `track_id` giữa hai frame liền nhau, nên "một xe" như nhảy hàng chục mét. Ví dụ của nhóm: `seq03` `t4` / `t6` (`84 m/s`, `850 m/s²`) và `seq05` `t3` / `t8` (`95 / 91 m/s`).
     - **Nguyên nhân 2 — box đặt sai vị trí ở một frame (`LBL`), hoặc box ma do mô hình tiền gán nhãn (`MDL`):** cuboid bị kéo sang chỗ không có xe.
     - **Một lượt mở ảnh để phân biệt:** mở CVAT (3D + ảnh camera) tại `frame_to` của cờ, trên `track_id` bị gắn cờ. Nếu cuboid vẫn ôm khít cụm điểm LiDAR của **một xe thật khác** (và track kia nhận đúng xe cũ) thì là ID swap. Nếu cuboid nằm ở chỗ trống, ít hơn `10` điểm LiDAR (`min_points`), thì là box đặt sai / box ma.
