# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): N009
- Lớp / Level: K5L2
- Nhánh thực hiện: C
- Repo nhóm: `K5-L2-DAY27-N009-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Trần Đức Hải | 2A202603151 | dstranhai24@gmail.com | P1      | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Đào Vũ Ngọc Anh | 2A202603071 | ngocanhdaovu1709@gmail.com | P2      | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyễn Sơn Tùng | 2A202603053 | sontung18072004@gmail.com  | P3      | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối nếu nhóm 4) |
|   4 | Phạm Quang Nam | 2A202603111 | quangnam97425@gmail.com | P4      | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |

*(Nếu nhóm 5 người, thêm dòng `5` với bí danh `P5`, vai trò `Điều phối (giữ giờ, 5 slide)`.)*

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: track_id 1, sequence 01; cuboid chưa ôm hết lidar.
- Xe chạy track: track_id 10, sequence 01; cuboid chưa ôm hết lidar.
- Nhân chứng đang bất đồng (nếu có): một số điểm LiDAR nằm ngoài cuboid ở cả hai track.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
