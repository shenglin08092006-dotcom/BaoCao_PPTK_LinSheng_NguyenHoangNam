# Báo cáo cuối (VÍ DỤ, dữ liệu tổng hợp)

## Tóm tắt
Trên 60 đối tượng mô phỏng, cảm biến đeo lệch trung bình 1.21 nhịp/phút so với ECG (khoảng tin cậy 95%: 0.46 đến 1.95). Giới hạn đồng thuận 95% từ -4.46 đến 6.87 nhịp/phút.

## Đặt vấn đề
Cần biết cảm biến đeo có thể thay ECG khi đo nhịp tim lúc nghỉ hay không. Tương quan cao không chứng minh đồng thuận (Bland và Altman, 1986).

## Phương pháp
Dữ liệu tổng hợp, mỗi đối tượng một cặp số đo. Loại 2 bản ghi trùng và 2 bản ghi ngoài khoảng 30–220 nhịp/phút. Phân tích Bland–Altman và ICC(A,1) (Koo và Li, 2016). Ngưỡng chấp nhận định trước cho mục đích giảng dạy: ±10 nhịp/phút.

## Kết quả
- Độ chệch: 1.21 (0.46 đến 1.95) nhịp/phút.
- Giới hạn dưới: -4.46 (-5.75 đến -3.17).
- Giới hạn trên: 6.87 (5.58 đến 8.16).
- ICC(A,1): 0.94 (0.89 đến 0.97).
- Độ dốc của hiệu theo trung bình: 0.059 (khoảng tin cậy 95%: -0.027 đến 0.144); khoảng này không loại trừ độ dốc bằng 0.
- Kiểm định Shapiro–Wilk cho hiệu: p = 0.111.

Hình: `figures/bland_altman.png`.

## Bàn luận
Khoảng tin cậy ngoài cùng của giới hạn đồng thuận nằm trong ngưỡng ±10 nhịp/phút. Kết luận chỉ minh hoạ phương pháp: dữ liệu mô phỏng, chỉ đo lúc nghỉ, một cặp mỗi người, không suy rộng cho thiết bị thật.

## Tài liệu tham khảo
- Bland JM, Altman DG. Lancet. 1986. doi: 10.1016/S0140-6736(86)90837-8
- Koo TK, Li MY. J Chiropr Med. 2016. doi: 10.1016/j.jcm.2016.02.012
