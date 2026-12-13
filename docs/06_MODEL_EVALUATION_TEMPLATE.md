# 06. Đánh giá kết quả và mô hình

> **VÍ DỤ** trên dữ liệu tổng hợp.

| Mục đích | Đánh giá hiệu năng, bất định và rủi ro lâm sàng. Phạm vi: đồng thuận phép đo, xét nghiệm chẩn đoán, hồi quy tuyến tính, logistic, sống còn; **không gồm học máy** |
|---|---|
| Chuẩn đầu ra | CLO4, CLO5 |
| Hạn | Nháp M3 (tuần 12); hoàn thiện M4 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Hiệu năng

**Chỉ số phù hợp** (ví dụ độ chệch và giới hạn đồng thuận; Se, Sp, PPV, NPV, AUC; RMSE, R²; tỷ số nguy cơ)

Độ chệch, giới hạn đồng thuận, ICC(A,1).

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

Khoảng tin cậy 95%; số liệu trong reports/results.json.

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

Shapiro–Wilk và độ dốc, xem reports/final_report.md.

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất; nếu không có, ghi Không áp dụng và lý do)

Không áp dụng — không có mô hình dự báo xác suất.

**Hệ quả của sai lầm** (âm tính giả, dương tính giả hoặc sai số đo trong bối cảnh lâm sàng)

Chấp nhận nhầm thiết bị lệch lớn có thể bỏ sót nhịp bất thường.

**Giới hạn** (phạm vi không được suy rộng)

Dữ liệu mô phỏng, chỉ lúc nghỉ, không đại diện nhóm dân cư nào.

## Tiêu chí đạt

- Mọi chỉ số chính có khoảng tin cậy hoặc nêu lý do không có.

## Lỗi thường gặp

- Chỉ báo p-value.
- Đánh giá mô hình trên chính dữ liệu khớp mà không nói rõ.
