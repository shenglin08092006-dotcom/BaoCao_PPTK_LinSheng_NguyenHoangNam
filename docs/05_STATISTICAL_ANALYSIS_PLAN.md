# 05. Kế hoạch phân tích thống kê (SAP)

> Ví dụ đã điền: [05_STATISTICAL_ANALYSIS_PLAN.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/05_STATISTICAL_ANALYSIS_PLAN.md)

| Mục đích | Định trước phân tích để tránh p-hacking |
|---|---|
| Chuẩn đầu ra | CLO3, CLO4, CLO5 |
| Hạn | M2 (tuần 8), **trước** phân tích chính thức; thay đổi ghi ở M3 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

`readmitted_30d`: biến nhị phân (`1` = tái nhập viện ngoài kế hoạch trong vòng $<30$ ngày sau xuất viện; `0` = tái nhập viện $>30$ ngày hoặc không tái nhập viện).

**Biến giải thích và gây nhiễu** (lý do chọn)

* **Biến phơi nhiễm chính:** Cấu trúc cụm theo mã bệnh nhân (`patient_nbr`) và trạng thái chỉ định xét nghiệm đường huyết `A1Cresult` (`None` [nhóm tham chiếu], `Norm`, `>7`, `>8`).
* **Các hiệp biến lâm sàng & gây nhiễu:** Tiền sử nhập viện nội trú năm trước (`number_inpatient`, lượt), số lượt cấp cứu (`number_emergency`, lượt), số lượng thuốc điều trị (`num_medications`, loại), thời gian nằm viện (`time_in_hospital`, ngày), thay đổi phác đồ thuốc (`change`: `Ch` vs. `No`), tuổi trung điểm (`age_midpoint`, năm), giới tính (`gender`), chủng tộc (`race`), loại nhập viện, nơi xuất viện và $9$ nhóm chẩn đoán chính theo ICD-9 (`diag_1_group`).

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

1. **Đối chiếu 3 kịch bản Hồi quy Logistic đa biến:**
   * **Kịch bản A (Naive GLM):** `sm.GLM(..., family=Binomial())` coi mọi lượt nhập viện là độc lập.
   * **Kịch bản B (First-Admission GLM):** Chỉ hồi quy trên lượt nhập viện đầu tiên của mỗi `patient_nbr`.
   * **Kịch bản C (Cluster-Robust GLM — Mô hình chính):** Hồi quy trên toàn bộ lượt nhập viện kèm ma trận hiệp phương sai Sandwich vững theo cụm `patient_nbr` (`cov_type='cluster'`), báo cáo $\text{aOR}$, $\text{Cluster SE}$ và $95\%$ CI.
2. **Phân tích tác động biên, phi tuyến và tương tác lâm sàng (trên Kịch bản C):**
   * **Hiệu ứng biên trung bình ($\text{AME}$):** Tính mức thay đổi xác suất trực tiếp ($\text{dy/dx}$ cho biến liên tục; thay đổi rời rạc $0 \rightarrow 1$ cho biến nhị phân) kèm $95\%$ CI qua **Phương pháp Delta đa biến**.
   * **Kiểm tra phi tuyến & tương tác:** Bổ sung số hạng bậc hai (`number_inpatient^2`, `num_medications^2`) và tích tương tác (`A1Cresult × change`), kiểm định bằng **Kiểm định Wald đồng thời (Joint Wald Test)** và vẽ đường cong xác suất biên hóa (*Predictive Margins*).
3. **Đánh giá mô hình trên tập Test độc lập ($N = 29.710$):** $\text{AUROC}$ ($95\%$ CI và **kiểm định DeLong** so sánh cặp), $\text{PR-AUC}$, $\text{Brier Score}$, $\text{Calibration Intercept}$ và $\text{Calibration Slope}$.

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

* **Tính phụ thuộc cụm:** Kiểm tra bằng tương quan nội cụm ($\rho$), hệ số thiết kế ($\text{DEFF}$) và tỷ số giãn nở sai số chuẩn $\text{SE}_C / \text{SE}_A$.
* **Đa cộng tuyến & Tách biệt mô hình:** Kiểm tra hệ số phóng đại phương sai ($\text{VIF} < 5$) và quét ngưỡng tách biệt hoàn toàn ($\text{aOR} > 50$, $\text{aOR} < 0,02$ hoặc $\text{SE} > 5$).
* **Tính tuyến tính trên thang log-odds:** Kiểm định trực tiếp qua các số hạng đa thức bậc hai $X^2$.

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

Với cỡ mẫu huấn luyện $N_{\text{train}} = 69.633$ lượt trên $49.021$ bệnh nhân (tỷ lệ biến cố $11,40\%$, hệ số thiết kế thực nghiệm $\text{DEFF} = 1,070$), mức ý nghĩa $\alpha = 0,05$, nghiên cứu đạt lực kiểm định $1 - \beta > 99\%$ để phát hiện các cỡ ảnh hưởng nhỏ ($\text{aOR} \ge 1,10$).

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

* Chạy đối chứng mô hình **GEE (`Exchangeable` và `Independence`)** so với **Cluster-Robust GLM** để kiểm tra tính ổn định của ước lượng tham số.
* Phân tích độ nhạy trên phân nhóm bệnh nhân có tiền sử nhập viện lặp lại ($\ge 2$ lần) và gộp các phân nhóm biến phân loại thưa ($<1\%$) vào nhóm `'Other'` nếu xảy ra tách biệt mô hình.

**Đa so sánh** (cách kiểm soát)

Sử dụng **Kiểm định Wald đồng thời (Joint Wald Test)** cho các giả thuyết đa tham số (nhóm tương tác và nhóm phi tuyến) để tránh lạm phát sai lầm loại I; đồng thời ưu tiên diễn giải độ lớn hiệu ứng ($\text{AME}$, $\text{aOR}$ kèm $95\%$ CI) thay vì chỉ dựa vào ngưỡng $p < 0,05$ khi cỡ mẫu lớn.

## Thay đổi so với kế hoạch

**Thay đổi và lý do** (ngày, nội dung, lý do; không sửa đè kế hoạch cũ)

* **Cập nhật M3 (Bộ ước lượng cụm chính):** Chuyển từ `sm.GEE(cov_struct=Exchangeable)` sang `sm.GLM(..., cov_type='cluster')` làm mô hình chính vì GEE phải nghịch đảo ma trận lớn trên $49.021$ cụm gây chậm thời gian thực thi, trong khi Cluster-Robust GLM cho ước lượng hiệp phương sai nhất quán tương đương và chạy chỉ trong $<3\text{ giây}$.
* **Cập nhật M3 (Mở rộng phân tích tác động biến):** Bổ sung tính toán Hiệu ứng biên trung bình ($\text{AME}$), kiểm định phi tuyến bậc hai và phân tích tương tác `A1Cresult × change` để lượng hóa mức thay đổi xác suất tái nhập viện trực quan trên lâm sàng.

## Tiêu chí đạt

* Phương pháp thống kê khớp đúng cấu trúc dữ liệu phân cụm lặp lại và biến kết cục nhị phân.
* Mọi điều chỉnh mô hình sau M2 đều được ghi nhận minh bạch tại mục Thay đổi so với kế hoạch.

## Lỗi thường gặp

* Chỉ nhìn vào $p < 0,05$ để kết luận ý nghĩa lâm sàng khi cỡ mẫu rất lớn ($N \approx 70.000$) khiến cả những thay đổi cực nhỏ cũng đạt ý nghĩa thống kê.
* Diễn giải trực tiếp hệ số nhân của số hạng tương tác trong hồi quy logistic như trên mô hình tuyến tính mà không vẽ biểu đồ xác suất dự báo biên hóa (*Predictive Margins*).
* Huấn luyện mô hình trên tập dữ liệu chỉ gồm bệnh nhân nhập viện $\ge 2$ lần (tỷ lệ biến cố $20,0\%$) rồi áp dụng cho quần thể chung ($11,4\%$), gây lệch hệ số chặn hiệu chuẩn ($\text{Calibration Intercept} = -0,5896$).
