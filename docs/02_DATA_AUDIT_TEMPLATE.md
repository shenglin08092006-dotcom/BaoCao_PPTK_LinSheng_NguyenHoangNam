# 02. Kiểm toán dữ liệu

> Ví dụ đã điền: [02_DATA_AUDIT_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/02_DATA_AUDIT_TEMPLATE.md)

| Mục đích | Đánh giá nguồn gốc, quyền sử dụng và chất lượng trước khi phân tích |
|---|---|
| Chuẩn đầu ra | CLO2 |
| Hạn | M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

* **Dữ liệu gốc:**
  * `diabetic_data.csv` (CSV, $\sim 19,2\text{ MB}$): $101.766$ lượt nhập viện của $71.518$ bệnh nhân, $50$ biến (`encounter_id`, `patient_nbr`, $47$ biến lâm sàng/hành chính, `readmitted`).
  * `IDS_mapping.csv` (CSV, $\sim 3\text{ KB}$): bảng giải nghĩa mã phân loại hành chính.
* **Dữ liệu đã xử lý tại `data/processed/`:**
  * `X_train.csv`, `y_train.csv`, `groups_train.csv` ($69.633$ lượt / $49.021$ bệnh nhân, $39$ đặc trưng) và `X_test.csv`, `y_test.csv`, `groups_test.csv` ($29.710$ lượt / $20.969$ bệnh nhân).

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

Trích xuất từ hệ thống bệnh án điện tử *Health Facts* (Cerner) tại 130 bệnh viện Hoa Kỳ (1999–2008), công bố bởi Strack et al. (2014) và tải từ UCI Machine Learning Repository (`Dataset ID 296`) qua API `ucimlrepo`.

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

Giấy phép mở **CC BY 4.0** (cho phép sử dụng và chia sẻ lại kèm trích dẫn). Không đưa dữ liệu thô vào `data/raw/`; chỉ lưu bản đã làm sạch trong `data/processed/` và khai báo trong `data/manifest.yml`.

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

Nhóm tác giả gốc đã loại bỏ toàn bộ 18 trường định danh cá nhân theo chuẩn HIPAA của Hoa Kỳ trước khi công bố; `patient_nbr` và `encounter_id` là mã số ngẫu nhiên thay thế, không thể truy ngược danh tính.

## FAIR

**Findable** (định danh, DOI, mô tả)

Có mã định danh vĩnh viễn trên UCI (`ID 296`), DOI bộ dữ liệu `10.24432/C5230J` và bài báo gốc DOI `10.1155/2014/781670`.

**Accessible** (cách truy cập, điều kiện)

Truy cập mở qua HTTPS tại `https://archive.ics.uci.edu/dataset/296` hoặc thư viện Python `ucimlrepo`.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

Định dạng CSV (UTF-8), mã bệnh theo chuẩn **ICD-9-CM**, kèm từ điển biến chuẩn hóa tại `data/data_dictionary.csv`.

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

Kèm tệp siêu dữ liệu `data/manifest.yml`, từ điển biến và mã nguồn tái lập cố định `random_state=42` trong `notebooks/01_cleaning.ipynb`.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

* **MNAR (khuyết nặng $\rightarrow$ loại bỏ biến):** `weight` ($96,86\%$), `medical_specialty` ($49,08\%$), `payer_code` ($39,56\%$).
* **Informative Presence (không chỉ định xét nghiệm $\rightarrow$ giữ nhóm riêng):** `A1Cresult` ($83,28\%$ mang nhãn `'None'`) và `max_glu_serum` ($94,75\%$ mang nhãn `'None'`) phản ánh quyết định lâm sàng của bác sĩ nên giữ nguyên làm nhóm tham chiếu `'None'` (*missing-as-category*).
* **MAR (khuyết ít $\rightarrow$ điền bù MICE):** `race` ($2,23\%$), `diag_1` ($0,02\%$) và `gender` ($3$ bản ghi lỗi) được điền bù bằng `IterativeImputer` chỉ khớp (`fit`) trên tập Train.

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

* Các biến đếm lâm sàng (`time_in_hospital` $1$–$14$ ngày, `num_medications` $1$–$81$, `number_inpatient` $0$–$21$) đều nằm trong ngưỡng hợp lệ, không phát hiện ngoại lai âm.
* Loại bỏ $2$ biến thuốc đơn trị (`examide`, `citoglipton` chỉ có giá trị `'No'`) và gom các nhóm tuổi/mã ICD-9 thưa thành $9$ nhóm lâm sàng để tránh suy biến tách biệt mô hình ($\text{SE} > 5$).

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

1. Nạp $101.766$ bản ghi, đổi `'?'` thành `NaN` và bảo toàn nhãn `'None'` của `A1Cresult`, `max_glu_serum`.
2. Loại **$2.423$ lượt ($2,38\%$)** tử vong hoặc chuyển hospice (`discharge_disposition_id` $\in \{11, 13, 14, 19, 20, 21\}$) $\rightarrow$ còn **$99.343$ lượt** ($69.990$ bệnh nhân).
3. Loại $3$ biến khuyết $>35\%$ (`weight`, `medical_specialty`, `payer_code`) và $2$ biến đơn trị (`examide`, `citoglipton`).
4. Chia tập Train/Test $70/30$ theo cụm `patient_nbr` (`StratifiedGroupKFold`, `seed=42`): Train $69.633$ lượt (tái nhập viện $11,40\%$), Test $29.710$ lượt ($11,36\%$), $0$ bệnh nhân giao thoa.

## Tiêu chí đạt

* Mọi quyết định làm sạch và số bản ghi bị loại truy vết khớp $100\%$ với `notebooks/01_cleaning.ipynb`.
* Từ điển dữ liệu (`data/data_dictionary.csv`) khớp chính xác tên cột với các tệp trong `data/processed/`.

## Lỗi thường gặp

* Để `pandas.read_csv()` mặc định tự chuyển chuỗi `'None'` trong `A1Cresult` và `max_glu_serum` thành `NaN`, làm mất nhóm bệnh nhân không được chỉ định xét nghiệm.
* Đọc trực tiếp `IDS_mapping.csv` như một bảng đơn mà không tách $3$ phân đoạn danh mục xếp chồng nhau, dẫn đến ánh xạ sai mã xuất viện.
* Chia Train/Test ngẫu nhiên theo dòng (`train_test_split`) hoặc chạy MICE trước khi chia tập gây rò rỉ thông tin bệnh nhân sang tập kiểm định.
* Coi dữ liệu tải mở trên UCI là được phép commit thẳng tệp thô ($19,2\text{ MB}$) vào `data/raw/`, vi phạm quy định kho lưu trữ.
