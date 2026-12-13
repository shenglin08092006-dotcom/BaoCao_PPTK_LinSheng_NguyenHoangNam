# 07. Đánh giá đạo đức

> Ví dụ đã điền: [07_ETHICAL_REVIEW_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/07_ETHICAL_REVIEW_TEMPLATE.md)

| Mục đích | Sàng lọc sớm quyền dùng dữ liệu, rồi đánh giá đầy đủ |
|---|---|
| Chuẩn đầu ra | CLO7 |
| Hạn | Phần A: M2; phần B: M4 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Phần A. Sàng lọc

**Có dữ liệu về người không** (loại dữ liệu)

Có; dữ liệu bệnh án điện tử (EHR) hồi cứu đã ẩn danh hóa của $71.518$ bệnh nhân đái tháo đường ($101.766$ lượt nhập viện nội trú tại 130 bệnh viện Hoa Kỳ trong giai đoạn 1999–2008).

**Quyền sử dụng và chấp thuận** (giấy phép, hội đồng đạo đức, chấp thuận tham gia)

Bộ dữ liệu được công bố công khai trên UCI Machine Learning Repository (`Dataset ID 296`, DOI: `10.24432/C5230J`) dưới giấy phép mở **CC BY 4.0**. Dữ liệu gốc được nhóm tác giả Strack et al. (2014) trích xuất từ kho *Health Facts* (Cerner) đã được phê duyệt miễn trừ chấp thuận cá nhân cho nghiên cứu thứ cấp phi định danh.

**Nguy cơ định danh** (biến có thể tái định danh và cách xử lý)

Toàn bộ 18 trường thông tin định danh cá nhân (họ tên, ngày sinh, địa chỉ, số hồ sơ bệnh án gốc, mã định danh bệnh viện) đã được nhóm tác giả gốc loại bỏ theo tiêu chuẩn HIPAA của Hoa Kỳ trước khi phát hành; hai cột `patient_nbr` và `encounter_id` chỉ là mã số ngẫu nhiên thay thế. Dự án tuyệt đối không đưa tệp dữ liệu thô lên kho GitHub (`data/raw/` chỉ lưu `.gitkeep`) và không nạp dữ liệu cấp cá nhân vào các công cụ AI tạo sinh.

## Phần B. Đánh giá đầy đủ

**Riêng tư và bảo mật** (biện pháp đã thực hiện theo quy định áp dụng)

* Loại trừ toàn bộ dữ liệu gốc ($19,2\text{ MB}$) khỏi lịch sử theo dõi của Git thông qua `.gitignore`; mã nguồn tải trực tiếp từ nguồn chính thức khi thực thi cục bộ.
* Chạy kiểm tra tự động bằng lệnh `python run.py check` để rà soát và ngăn chặn việc đưa thông tin định danh cá nhân, email cá nhân hoặc tệp dữ liệu vượt dung lượng vào kho lưu trữ.

**Công bằng và sai lệch** (kết quả theo phân nhóm, giới hạn cỡ mẫu phân nhóm)

* Bộ dữ liệu có sự phân bố không đồng đều giữa các nhóm nhân khẩu học (`Caucasian` chiếm đa số, trong khi `Asian` và `Hispanic` chiếm tỷ lệ rất nhỏ $< 2\%$; đồng thời biến `race` bị khuyết $2,23\%$ và được điền bù MICE trên tập Train).
* Việc chỉ định xét nghiệm `A1Cresult` trong thực hành lâm sàng giai đoạn 1999–2008 có thể chịu tác động bởi chênh lệch tiếp cận bảo hiểm y tế giữa các nhóm chủng tộc và độ tuổi. Do đó, các ước lượng của mô hình phản ánh thực trạng chăm sóc lịch sử chứ không phải chuẩn mực sinh học bất biến; không được đưa ra kết luận về tính công bằng trên các phân nhóm thiểu số có cỡ mẫu nhỏ nếu chưa kiểm định hiệu năng phân tầng (`AUROC`, `Brier Score`) theo `race`, `gender` và nhóm tuổi ($<65$ vs. $\ge 65$).

**An toàn khi triển khai** (vai trò hỗ trợ, giám sát của người chuyên môn)

* Mô hình chỉ phục vụ mục đích nghiên cứu phương pháp thống kê y sinh, không dùng để tự động hóa quyết định xuất viện hoặc phân bổ giường bệnh.
* Trong mọi kịch bản ứng dụng lâm sàng giả định, kết quả dự báo xác suất chỉ đóng vai trò thông tin tham khảo hỗ trợ bác sĩ (*human-in-the-loop*); mọi quyết định điều chỉnh phác đồ thuốc hay hẹn tái khám phải do bác sĩ điều trị trực tiếp thăm khám và chịu trách nhiệm.

## Tiêu chí đạt

* Hoàn thành sàng lọc Phần A trước khi phân tích dữ liệu chính thức và tuân thủ đầy đủ điều khoản giấy phép CC BY 4.0.
* Nhận diện rõ thiên lệch nhân khẩu học lịch sử và giới hạn cỡ mẫu phân nhóm thiểu số trong dữ liệu EHR.

## Lỗi thường gặp

* Cho rằng dữ liệu đã bỏ cột họ tên là hoàn toàn không thể tái định danh hoặc đưa nguyên tệp dữ liệu bệnh nhân lên kho GitHub công khai.
* Kết luận mô hình công bằng cho mọi nhóm dân cư mà không xét đến sự mất cân bằng cỡ mẫu phân nhóm trong dữ liệu gốc.
