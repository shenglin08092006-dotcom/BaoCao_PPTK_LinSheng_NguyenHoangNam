# 08. Tổng kết và bài học

> Ví dụ đã điền: [08_PROJECT_REFLECTION_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/08_PROJECT_REFLECTION_TEMPLATE.md)

| Mục đích | Nhìn lại quá trình |
|---|---|
| Chuẩn đầu ra | CLO6, CLO7 |
| Hạn | M4 (tuần 15) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Phản tư

**Khó khăn và cách vượt qua** (ví dụ cụ thể)

* **Sai lầm 1 — Xử lý nhầm chuỗi `'None'` của xét nghiệm HbA1c thành giá trị khuyết (`NaN`):** Khi đọc tệp `diabetic_data.csv` bằng `pandas.read_csv()` với cấu hình mặc định, chuỗi `'None'` trong cột `A1Cresult` ($83,28\%$) và `max_glu_serum` ($94,75\%$) bị tự động chuyển thành `NaN`, làm mất nhóm bệnh nhân không được bác sĩ chỉ định xét nghiệm (*informative presence*). Nhóm đã khắc phục bằng cách đặt rõ `na_values=['?']` và `keep_default_na=False` để giữ `'None'` làm nhóm tham chiếu riêng.
* **Sai lầm 2 — Treo tiến trình khi chạy `sm.GEE` và lỗi phương thức trên `GLMResults`:** Khi khớp mô hình `sm.GEE(..., cov_struct=Exchangeable())` trên $69.633$ lượt nhập viện của $49.021$ cụm bệnh nhân, ma trận tương quan lớn làm treo môi trường chạy; đồng thời đối tượng `GLMResults` trong `statsmodels` không hỗ trợ sẵn hàm `.get_margeff()`. Nhóm đã khắc phục bằng cách chuyển Kịch bản C sang `sm.GLM(..., family=sm.families.Binomial()).fit(cov_type='cluster', cov_kwds={'groups': clusters_train})` (giảm thời gian huấn luyện xuống dưới $3$ giây) và lập trình trực tiếp công thức giải tích **Phương pháp Delta đa biến** để tính $\text{AME}$ cùng sai số chuẩn vững theo cụm.
* **Sai lầm 3 — Lỗi `ValueError: Input contains NaN` và lệch khóa lưu trữ mô hình:** Phát sinh do các phân nhóm mã bệnh ICD-9 hiếm gây suy biến ma trận hiệp phương sai và do thay đổi tên khóa từ `model_C1`/`model_C2` sang `model_C` giữa Bước 3 và bước kiểm định cuối cùng. Nhóm đã xử lý bằng cách gộp các phân nhóm hiếm $< 1\%$ vào `'Other'` và đồng bộ hóa cấu trúc từ điển `fitted_models_step3.pkl`.

**Quyết định sẽ làm khác** (và lý do)

* **Định trước phân tích hiệu ứng biên ($\text{AME}$) và mô hình phi tuyến ngay trong Kế hoạch phân tích thống kê (SAP) từ mốc M2:** Ban đầu nhóm tập trung chủ yếu vào việc đối chiếu 3 kịch bản xử lý cụm và chỉ số $\text{AUROC}$, khiến câu hỏi trọng tâm về mức biến thiên xác suất lâm sàng khi thay đổi từng yếu tố (`number_inpatient`, `A1Cresult`) chỉ được bổ sung ở giai đoạn sau. Nếu thực hiện lại, nhóm sẽ thiết kế song song ngay từ đầu cả phần hiệu chuẩn mô hình lẫn phân tích tác động biên và đáp ứng phi tuyến.
* **Tách mã nguồn thành các notebook đánh số tuần tự ngay từ đầu:** Thay vì thử nghiệm nhiều bước trên một tệp Colab lớn rồi mới tách vào cấu trúc chuẩn của dự án (`01_cleaning` $\rightarrow$ `04_evaluation`), việc chia nhỏ theo từng giai đoạn ngay từ tuần 5 sẽ giúp kiểm soát trạng thái dữ liệu và tránh lỗi lệch biến giữa các phiên chạy.

**Hướng phát triển** (dữ liệu, phân tích, ứng dụng)

* **Về dữ liệu:** Mở rộng kiểm định ngoại suy trên các bộ dữ liệu EHR thế hệ mới (giai đoạn sau 2015, sử dụng mã chẩn đoán **ICD-10**, chỉ số đường huyết liên tục, chức năng thận eGFR và dữ liệu đơn thuốc ngoại trú).
* **Về phân tích thống kê:** Triển khai mô hình **Hồi quy logistic hiệu ứng hỗn hợp (GLMM)** với hệ số chặn ngẫu nhiên theo từng bệnh nhân, hoặc mô hình **Phân tích sống còn biến cố lặp lại (Recurrent Event Survival Analysis)** để tận dụng khoảng thời gian thực tế giữa các lần nhập viện thay vì chỉ dùng ngưỡng nhị phân $30$ ngày.
* **Về ứng dụng:** Xây dựng công cụ tính nguy cơ minh họa dựa trên các hệ số đã hiệu chuẩn của Kịch bản C, cho phép bác sĩ quan sát trực quan mức dịch chuyển xác suất tái nhập viện và đường cong đáp ứng phi tuyến khi thay đổi các chỉ số lâm sàng.

## Tiêu chí đạt

* Chỉ ra cụ thể các sai sót kỹ thuật thực tế đã gặp trong quá trình xử lý dữ liệu, chạy mô hình và cách khắc phục triệt để trong mã nguồn.
* Đề xuất hướng phát triển gắn chặt với giới hạn của dữ liệu và phương pháp thống kê hiện tại.

## Lỗi thường gặp

* Viết tổng kết chung chung, hình thức mà không nêu được lỗi kỹ thuật hay bài học thống kê cụ thể từ dữ liệu của chính nhóm.
