# 05. Kế hoạch phân tích thống kê (SAP)

> **VÍ DỤ** trên dữ liệu tổng hợp.

| Mục đích | Định trước phân tích để tránh p-hacking |
|---|---|
| Chuẩn đầu ra | CLO3, CLO4, CLO5 |
| Hạn | M2 (tuần 8), **trước** phân tích chính thức; thay đổi ghi ở M3 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

hr_wearable − hr_ecg (nhịp/phút).

**Biến giải thích và gây nhiễu** (lý do chọn)

Trung bình hai phép đo, để xét sai lệch tỷ lệ.

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

Bland–Altman (độ chệch, giới hạn đồng thuận, khoảng tin cậy); ICC(A,1).

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

Mỗi đối tượng một cặp độc lập; hiệu gần chuẩn (Shapiro–Wilk, đồ thị); không có sai lệch tỷ lệ (độ dốc).

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

Mục tiêu độ chính xác: với 60 cặp, sai số chuẩn của mỗi giới hạn xấp xỉ độ lệch chuẩn nhân căn(3/60).

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

Nếu có sai lệch tỷ lệ: Bland–Altman dạng hồi quy hoặc biến đổi logarit.

**Đa so sánh** (cách kiểm soát)

Không áp dụng — ước lượng một cặp phương pháp.

## Thay đổi so với kế hoạch

**Thay đổi và lý do** (ngày, nội dung, lý do; không sửa đè kế hoạch cũ)

Không có thay đổi.

## Tiêu chí đạt

- Phương pháp khớp thiết kế và kiểu dữ liệu.
- Thay đổi sau M2 được ghi riêng.

## Lỗi thường gặp

- Chọn kiểm định sau khi xem p-value.
- Tính lực kiểm định hậu nghiệm từ chính kết quả.
