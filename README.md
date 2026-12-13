# Hồi quy logistic đa biến cho tái nhập viện <30 ngày ở bệnh nhân đái tháo đường: hiệu chỉnh đa lần nhập viện và xử lý khuyết có hệ thống

Mẫu dự án học phần **Thống kê Y sinh và Khoa học Dữ liệu (BSDS)**.

> ### Mới bắt đầu? Đọc [QUICKSTART.md](QUICKSTART.md)
> Việc theo từng mốc: [M1](docs/milestones/M1.md) · [M2](docs/milestones/M2.md) · [M3](docs/milestones/M3.md) · [M4](docs/milestones/M4.md) | [Lỗi thường gặp](docs/FAQ.md) | [Dự án ví dụ](https://github.com/fossbk-spec/bsds-project-template/tree/example)
>
> Tạo repo nhóm bằng **Use this template**, đặt tên `bsds-<mã lớp>-nhom<hai chữ số>`, chọn **Private**, mời bạn cùng nhóm và giảng viên (`fossbk-spec`). Đến hạn, giảng viên lấy phiên bản trên `main`. **Không đưa dữ liệu bệnh nhân, thông tin cá nhân, dữ liệu có thoả thuận truy cập hoặc khoá bí mật lên GitHub.**
> Sau khi tạo repo nhóm, xoá khối này và thay tiêu đề.

## 1. Mục tiêu dự án
Xây dựng quy trình phân tích thống kê y sinh chuẩn mực, không rò rỉ dữ liệu để dự báo và lượng hóa nguy cơ tái nhập viện ngoài kế hoạch trong vòng $<30$ ngày ở bệnh nhân đái tháo đường nội trú. Nghiên cứu giải quyết đồng thời 4 sai lệch phổ biến của các nghiên cứu trước trên bộ dữ liệu *Diabetes 130-US Hospitals*:
1. **Hiệu chỉnh cấu trúc phân cụm đa lần nhập viện** trên cùng một bệnh nhân (`patient_nbr`) bằng hồi quy logistic vững theo cụm (*Cluster-Robust GLM*).
2. **Loại trừ nguy cơ cạnh tranh (Selection Bias)** đối với các lượt xuất viện do tử vong hoặc chuyển chăm sóc giảm nhẹ (*hospice*).
3. **Xử lý dữ liệu khuyết theo bản chất lâm sàng:** Giữ trạng thái không chỉ định xét nghiệm `A1Cresult = None` ($83,28\%$) làm nhóm phân loại độc lập (*informative presence*) và nội suy đa biến MICE chỉ khớp trên tập huấn luyện.
4. **Đánh giá toàn diện và lượng hóa tác động biến:** Đối chiếu độ hiệu chuẩn (*Calibration*), kiểm định DeLong, tính **Hiệu ứng biên trung bình ($\text{AME}$)**, kiểm tra tính phi tuyến và phân tích tương tác giữa mức đường huyết HbA1c với quyết định điều chỉnh thuốc.

## 2. Mô tả dữ liệu
* **Nguồn gốc & Cấp phép:** Bộ dữ liệu *Diabetes 130-US Hospitals for Years 1999–2008* (Strack et al., 2014), lưu trữ tại UCI Machine Learning Repository (`Dataset ID 296`, DOI: `10.24432/C5230J`), phát hành theo giấy phép mở **CC BY 4.0**.
* **Quy mô mẫu:** Dữ liệu gốc gồm $101.766$ lượt nhập viện từ $71.518$ bệnh nhân duy nhất ($50$ biến). Sau khi loại bỏ $2.423$ lượt tử vong/hospice ($2,38\%$), quần thể phân tích gồm **$N = 99.343$ lượt nhập viện ($69.990$ bệnh nhân)**, chia $70/30$ theo cụm `patient_nbr` thành tập Train ($69.633$ lượt, tỷ lệ tái nhập viện $<30$ ngày $= 11,40\%$) và tập Test ($29.710$ lượt, tỷ lệ $= 11,36\%$).
* **Biến chính:** Biến kết cục nhị phân `readmitted_30d`; các hiệp biến lâm sàng trọng tâm gồm `number_inpatient`, `number_emergency`, `num_medications`, `time_in_hospital`, `A1Cresult`, `change`, `age_midpoint`, và $9$ nhóm chẩn đoán chính `diag_1_group` (chi tiết tại `data/data_dictionary.csv`).

## 3. Quy trình làm việc
Dữ liệu thô → `notebooks/01_cleaning` → `02_eda` → `03_inference` → `reports/`.

```text
Dữ liệu UCI ID 296 (API ucimlrepo)
   │
   ▼
notebooks/01_cleaning.ipynb  ──► Loại tử vong/hospice, chia 70/30 theo patient_nbr,
   │                             giữ A1Cresult='None', MICE trên Train -> data/processed/
   ▼
notebooks/02_eda.ipynb       ──► Kiểm toán dữ liệu khuyết, cấu trúc cụm & thống kê mô tả
   │
   ▼
notebooks/03_inference.ipynb ──► So sánh Kịch bản A/B/C, DeLong, Calibration Curve,
   │                             Hiệu ứng biên (AME), Phi tuyến & Tương tác -> reports/
   ▼
claims/claim_register.csv    ──► Liên kết từng kết luận khoa học với bằng chứng kiểm chứng
```
## 4. Cài đặt và thực thi
Cần Python 3.12 trở lên và Git (hoặc dùng GitHub Codespaces). Chạy được trên Windows, macOS, Linux.

```bash
python run.py setup       # cài đặt, chạy một lần
python run.py data        # lấy hoặc sinh dữ liệu
python run.py analysis    # chạy notebook theo thứ tự
python run.py check       # kiểm tra theo mốc trong project.yml; thêm M1..M4 để chọn mốc
python run.py report      # sinh báo cáo tiến độ
```

Kết quả mỗi mục kiểm tra là `ĐẠT`, `LỖI` hoặc `CHƯA KIỂM TRA`.

## 5. Giới hạn của nghiên cứu
- **Thiết kế quan sát hồi cứu:** Dữ liệu được thu thập từ hồ sơ bệnh án giai đoạn 1999–2008, do đó các ước lượng phản ánh mối liên hệ tiên lượng lâm sàng thay vì quan hệ nhân quả từ can thiệp trực tiếp.
- **Khuyết thông tin ngoại trú:** Bộ dữ liệu không ghi nhận mức độ tuân thủ dùng thuốc sau xuất viện, chế độ dinh dưỡng cũng như các yếu tố kinh tế – xã hội của bệnh nhân.
- **Sức mạnh phân biệt nội tại của dữ liệu EHR hành chính:** Khi loại bỏ hoàn toàn rò rỉ dữ liệu (*data leakage*) và nguy cơ cạnh tranh tử vong (*competing risk*), mô hình đạt **Test AUROC = 0,6518** — mức điển hình của các mô hình dự báo tái nhập viện thuần túy dựa trên dữ liệu bệnh án nội trú.

---

## Lộ trình nộp

| Mốc | Tuần | Biểu mẫu và sản phẩm |
|---|---|---|
| M1 | 4 | `01` bản ý tưởng |
| M2 | 8 | `01`, `02`, `03`, `05`, kế hoạch `04`, sàng lọc đạo đức `07` phần A |
| M3 | 12 | Cập nhật `04`, `05`; nháp `06` |
| M4 | 15 | `06`, `07` đầy đủ, `08`, khai báo AI, sổ tuyên bố |

Trường cần điền có dạng `[ĐIỀN Mx: ...]`, trong đó `Mx` là mốc phải hoàn thành. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

Xem [CONTRIBUTING.md](CONTRIBUTING.md), [rubric](docs/RUBRIC.md) và [checklist nộp bài](docs/SUBMISSION_CHECKLIST.md).

## Chuyển dự án thành case study
Điền `reports/case_study/`, rồi chạy `python run.py export`. Script từ chối nếu thiếu: đồng ý công bố của mọi thành viên; dữ liệu được phép phân phối lại; `python run.py check M4` đạt toàn bộ; giảng viên duyệt. Dự án không bắt buộc trở thành case study.

Mã ghi hình và kết quả phải lấy đường dẫn từ `src/paths.py` (`FIGURES`, `REPORT`) để chạy được trong gói đã xuất.

## Giấy phép
Mã nguồn của mẫu: MIT (`LICENSE`). Biểu mẫu và tài liệu: CC BY 4.0 (`LICENSE-docs`). Chi tiết: [LICENSE_NOTES.md](LICENSE_NOTES.md).
