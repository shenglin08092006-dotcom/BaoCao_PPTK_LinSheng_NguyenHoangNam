# Báo cáo cuối

Tối đa 3.000 từ, không tính phụ lục.

## Tóm tắt
**Mục tiêu:** Đánh giá tác động của việc hiệu chỉnh tương quan đa lần nhập viện trên cùng một bệnh nhân (`patient_nbr`) và xử lý dữ liệu khuyết có hệ thống đối với suy luận thống kê, khả năng phân biệt và độ hiệu chuẩn xác suất của mô hình hồi quy logistic đa biến dự báo tái nhập viện ngoài kế hoạch trong vòng $<30$ ngày ở bệnh nhân đái tháo đường.

**Phương pháp:** Nghiên cứu đoàn hệ hồi cứu trên bộ dữ liệu *Diabetes 130-US Hospitals for Years 1999–2008* (UCI ID 296). Sau khi loại trừ $2.423$ lượt nhập viện có kết cục tử vong hoặc chuyển chăm sóc giảm nhẹ (*hospice*), quần thể gồm $99.343$ lượt nhập viện của $69.990$ bệnh nhân duy nhất được chia theo cụm `patient_nbr` theo tỷ lệ $70/30$ (`StratifiedGroupKFold`, `seed=42`) thành tập huấn luyện ($N_{\text{Train}} = 69.633$; $K_{\text{Train}} = 49.021$) và tập kiểm định độc lập ($N_{\text{Test}} = 29.710$; $K_{\text{Test}} = 20.969$) với $0\%$ giao thoa bệnh nhân. Trạng thái `"None"` của xét nghiệm HbA1c (`A1Cresult`, chiếm $83,28\%$) được mã hóa theo cơ chế khuyết có thông tin (*missing-as-category*), trong khi các biến nhân khẩu học khuyết ít được nội suy đa biến MICE chỉ khớp trên tập huấn luyện. Ba kịch bản hồi quy logistic đa biến ($39$ đặc trưng) được đối chiếu: Kịch bản A (`Naive GLM` giả định độc lập), Kịch bản B (`First-Admission GLM` chỉ lấy lượt nhập viện đầu tiên của mỗi bệnh nhân, $N = 49.021$), và Kịch bản C (`Cluster-Robust GLM` giữ toàn bộ lượt nhập viện và hiệu chỉnh ma trận hiệp phương sai Sandwich theo `patient_nbr`).

**Kết quả:** Trên tập kiểm định độc lập, cả ba mô hình đạt khả năng phân biệt tương đương với $\text{Test AUROC} = 0,6518$ ($95\%\text{ CI}: 0,6421 - 0,6615$) ở Kịch bản A và C, và $0,6523$ ($95\%\text{ CI}: 0,6426 - 0,6620$; kiểm định DeLong $p = 0,6496$) ở Kịch bản B. Tuy nhiên, bỏ qua cấu trúc cụm ở Kịch bản A làm ước lượng thấp sai số chuẩn ($\text{SE}_C > \text{SE}_A$ ở $30/39$ biến, tức $76,9\%$, mức giãn rộng trung bình $+3,15\%$, hệ số thiết kế thực nghiệm $\text{DEFF} = 1,070$). Ngược lại, cắt bỏ các lượt nhập viện lặp lại ở Kịch bản B làm giảm tỷ lệ biến cố nền từ $11,40\%$ xuống $9,01\%$, gây méo hiệu chuẩn nghiêm trọng ($\text{Calibration Slope} = 0,7737$, $\text{Intercept} = +0,0199$), trong khi Kịch bản C duy trì độ hiệu chuẩn gần lý tưởng ($\text{Calibration Slope} = 1,0269$, $\text{Intercept} = +0,0050$, $\text{Brier Score} = 0,0973$). Về cỡ hiệu ứng lâm sàng, tiền sử nhập viện nội trú năm trước (`number_inpatient`) là yếu tố tiên lượng mạnh nhất ($\text{aOR} = 1,295$, $95\%\text{ CI}: 1,276 - 1,315$, $p < 0,0001$; Hiệu ứng biên trung bình $\text{AME} = +2,51$ điểm phần trăm), trong khi thực hiện đo HbA1c đạt ngưỡng bình thường (`Norm`: $\text{aOR} = 0,876$, $p = 0,0289$) hoặc $>8\%$ ($\text{aOR} = 0,879$, $p = 0,0104$) đều liên quan đến giảm nguy cơ tái nhập viện so với nhóm không được chỉ định xét nghiệm.

**Kết luận:** Mô hình hồi quy logistic vững theo cụm (`Cluster-Robust GLM`) kết hợp phân tách dữ liệu theo mã bệnh nhân và xử lý khuyết theo bản chất lâm sàng giúp bảo toàn toàn vẹn thông tin mẫu, ngăn ngừa sai số chuẩn quá lạc quan và duy trì độ hiệu chuẩn xác suất tin cậy cho hỗ trợ quyết định lâm sàng.

## Đặt vấn đề
Tái nhập viện ngoài kế hoạch trong vòng $30$ ngày sau xuất viện ở bệnh nhân đái tháo đường phản ánh chất lượng chăm sóc chuyển tiếp và tạo gánh nặng lớn cho hệ thống y tế. Bộ dữ liệu *Diabetes 130-US Hospitals for Years 1999–2008* (UCI ID 296) do Strack và cộng sự (2014) công bố là nguồn bệnh án điện tử (EHR) chuẩn mực cho bài toán này, song việc phân tích hồi cứu đặt ra bốn thách thức phương pháp luận trọng yếu:

1. **Vi phạm giả định độc lập do cấu trúc phân cụm:** Bộ dữ liệu gốc gồm $101.766$ lượt nhập viện nhưng chỉ thuộc về $71.518$ bệnh nhân duy nhất. Đưa toàn bộ lượt nhập viện vào hồi quy logistic thông thường (*Naive GLM*) làm ước lượng thấp sai số chuẩn ($\text{SE}$), thu hẹp giả tạo khoảng tin cậy $95\%$ và phóng đại ý nghĩa thống kê (Cameron & Miller, 2015). Ngược lại, chỉ giữ lại lượt nhập viện đầu tiên của mỗi bệnh nhân (Strack et al., 2014) khôi phục tính độc lập nhưng loại bỏ hơn $30\%$ dữ liệu, làm dịch chuyển tỷ lệ biến cố nền và gây lệch đường cong hiệu chuẩn xác suất (Van Calster et al., 2019).
2. **Sai lệch nguy cơ cạnh tranh (*Competing Risk*):** Bệnh nhân tử vong nội viện hoặc chuyển chăm sóc giảm nhẹ (*hospice*) trong đợt nằm viện chỉ số không còn khả năng tái nhập viện $<30$ ngày; giữ lại nhóm này sẽ tạo ra các ca "không tái nhập viện" giả tạo.
3. **Rò rỉ dữ liệu (*Data Leakage*):** Nội suy dữ liệu khuyết, cân bằng mẫu (SMOTE) trước khi chia tập hoặc chia ngẫu nhiên theo lượt nhập viện khiến cùng một bệnh nhân xuất hiện ở cả tập huấn luyện và kiểm định, làm thổi phồng hiệu năng đánh giá (Vandewiele et al., 2021).
4. **Cơ chế khuyết có thông tin (*Informative Missingness*):** Kết quả xét nghiệm $\text{HbA1c}$ (`A1Cresult`) mang nhãn `"None"` ở hơn $83\%$ hồ sơ, phản ánh quyết định *không chỉ định xét nghiệm* của bác sĩ chứ không phải dữ liệu thất lạc ngẫu nhiên (Sperrin et al., 2020).

Từ các khoảng trống trên, nghiên cứu trả lời câu hỏi: **Trên quần thể bệnh nhân đái tháo đường nội trú đã loại trừ nguy cơ cạnh tranh tử vong/chăm sóc giảm nhẹ, việc hiệu chỉnh cấu trúc cụm theo mã bệnh nhân (`patient_nbr`) bằng sai số chuẩn vững theo cụm (`Cluster-Robust GLM`) kết hợp xử lý khuyết theo bản chất lâm sàng cải thiện độ chính xác suy luận thống kê ($\text{SE}$, $\text{DEFF}$) và độ hiệu chuẩn xác suất ($\text{Calibration Slope}$, $\text{Brier Score}$) trên tập kiểm định độc lập như thế nào so với `Naive GLM` và `First-Admission GLM`?**
## Phương pháp
### Thiết kế nghiên cứu và nguồn dữ liệu

Nghiên cứu đoàn hệ hồi cứu sử dụng bộ dữ liệu *Diabetes 130-US Hospitals for Years 1999–2008* (UCI ID 296, DOI: `10.24432/C5230J`), gồm $101.766$ lượt điều trị nội trú của $71.518$ bệnh nhân đái tháo đường tại $130$ bệnh viện Hoa Kỳ. Dữ liệu đã được phi định danh hóa theo tiêu chuẩn HIPAA và phát hành dưới giấy phép CC BY 4.0.

### Tiêu chí chọn mẫu, định nghĩa biến và xử lý khuyết

Quy trình tiền xử lý được tự động hóa trong Python (`random_state=42`):

- **Loại trừ nguy cơ cạnh tranh:** Đối chiếu bảng `IDS_mapping.csv`, toàn bộ $2.423$ lượt nhập viện ($2,38\%$) có mã xuất viện (`discharge_disposition_id`) thuộc nhóm tử vong hoặc chăm sóc giảm nhẹ/hospice (`11`, `13`, `14`, `19`, `20`, `21`) được loại bỏ trước khi chia tập, giữ lại $99.343$ lượt nhập viện của $69.990$ bệnh nhân duy nhất.
- **Biến kết cục và biến tiên nghiệm:** Biến kết cục nhị phân `readmitted_30d` nhận giá trị $1$ nếu tái nhập viện $<30$ ngày (`<30`) và $0$ nếu tái nhập viện $>30$ ngày (`>30`) hoặc không tái nhập viện (`NO`). Loại bỏ các biến khuyết quá nghiêm trọng (`weight`: $96,86\%$, `payer_code`: $39,56\%$, `medical_specialty`: $49,08\%$) và biến hằng số (`examide`, `citoglipton`). Mã chẩn đoán chính ICD-9 (`diag_1`) được gom thành $9$ nhóm bệnh lý chuẩn dịch tễ học (Strack et al., 2014), lấy Đái tháo đường (`Diabetes`) làm tham chiếu; biến tuổi (`age`) quy đổi sang trung điểm liên tục (`age_midpoint`).
- **Ngắt rò rỉ dữ liệu theo cụm bệnh nhân:** Dữ liệu được chia theo tỷ lệ $70/30$ bằng `StratifiedGroupKFold` phân nhóm theo `patient_nbr` và phân tầng theo `readmitted_30d`, thu được tập huấn luyện ($N_{\text{Train}} = 69.633$ lượt từ $K_{\text{Train}} = 49.021$ bệnh nhân; cỡ cụm trung bình $\bar{m} = 1,4205$) và tập kiểm định độc lập ($N_{\text{Test}} = 29.710$ lượt từ $K_{\text{Test}} = 20.969$ bệnh nhân) với $0$ bệnh nhân giao thoa. Không áp dụng tái lấy mẫu nhân tạo (SMOTE) nhằm bảo toàn tỷ lệ biến cố thực tế phục vụ đánh giá hiệu chuẩn (Van Calster et al., 2019).
- **Xử lý dữ liệu khuyết hai tầng:** Với `A1Cresult` và `max_glu_serum`, nhãn `"None"` được giữ nguyên như một nhóm phân loại độc lập (*missing-as-category*, làm tham chiếu) để phản ánh quyết định lâm sàng (Sperrin et al., 2020). Với các biến khuyết tỷ lệ nhỏ (`race`: $2,23\%$, `diag_1_group`: $0,02\%$, `gender`: $3$ bản ghi), nội suy đa biến chuỗi MICE (`IterativeImputer`) được khớp (`fit`) duy nhất trên tập huấn luyện (không dùng biến kết cục) rồi biến đổi (`transform`) sang tập kiểm định (White et al., 2011). Sau mã hóa biến giả, ma trận đặc trưng gồm $39$ biến dự báo.

### Mô hình hóa và phương pháp đánh giá thống kê

Ba kịch bản hồi quy logistic đa biến (liên kết logit) được ước lượng trên tập huấn luyện và đánh giá trên tập kiểm định độc lập:

- **Kịch bản A (`Naive GLM`):** Hồi quy logistic đa biến trên toàn bộ $N_{\text{Train}} = 69.633$ lượt nhập viện, giả định các quan sát độc lập.
- **Kịch bản B (`First-Admission GLM`):** Giữ duy nhất lượt nhập viện đầu tiên của mỗi bệnh nhân theo `encounter_id` ($N_{\text{Train}} = 49.021$).
- **Kịch bản C (`Cluster-Robust GLM` — đề xuất):** Giữ toàn bộ $N_{\text{Train}} = 69.633$ lượt nhập viện và hiệu chỉnh ma trận hiệp phương sai vững theo cụm (`cov_type='cluster'`) dựa trên mã `patient_nbr` (Cameron & Miller, 2015).

Mức sai lệch suy luận cụm được đo qua tỷ số $\text{SE}_C / \text{SE}_A$ và hệ số thiết kế thực nghiệm $\text{DEFF} = \overline{(\text{SE}_C / \text{SE}_A)^2}$. Hiệu ứng biên trung bình ($\text{AME}$) và $95\%\text{ CI}$ được tính bằng phương pháp Delta đa biến từ ma trận hiệp phương sai cụm (Williams, 2012). Mô hình đồng thời kiểm định số hạng bậc hai của `number_inpatient` và cụm tương tác `A1Cresult × change` bằng kiểm định Wald (Knol & VanderWeele, 2012). Trên tập Test ($N_{\text{Test}} = 29.710$), khả năng phân biệt được đánh giá qua $\text{Test AUROC}$ ($95\%\text{ CI}$ bằng kiểm định DeLong cặp đôi và *Cluster Bootstrap* $1.000$ lần lặp) cùng $\text{PR-AUC}$; độ hiệu chuẩn được đánh giá qua $\text{Brier Score}$, $\text{Calibration Intercept}$ (lý tưởng $= 0$) và $\text{Calibration Slope}$ (lý tưởng $= 1$) (Van Calster et al., 2019). Phân tích độ nhạy thực hiện trên phân nhóm bệnh nhân nhập viện $\ge 2$ lần.

## Kết quả
### Đặc điểm mẫu, kiểm định giả định và tác động hiệu chỉnh cụm

Kiểm tra toàn vẹn dữ liệu xác nhận $0$ bệnh nhân giao thoa giữa tập Train và Test; tỷ lệ tái nhập viện $<30$ ngày cân bằng giữa Train ($11,40\%$) và Test ($11,36\%$); hệ số phóng đại phương sai ($\text{VIF}$) của cả $39$ biến đều đạt ngưỡng và không ghi nhận tách biệt hoàn toàn ($\text{aOR} > 50$, $\text{aOR} < 0,02$ hoặc $\text{SE} > 5$).

Đối chiếu giữa Kịch bản C và Kịch bản A cho thấy tương quan nội cụm rõ rệt theo bệnh nhân: sai số chuẩn tăng ở $30/39$ biến ($76,9\%$) khi hiệu chỉnh cụm, mức tăng trung bình $+3,15\%$ ($\text{SE}_C / \text{SE}_A$ trung bình $= 1,032\times$), tương ứng $\text{DEFF} = 1,070$ (hệ số tương quan nội cụm $\rho = 0,1674$). Tại ngưỡng $\alpha = 0,05$, không có biến nào bị đảo ngược kết luận ý nghĩa thống kê khi chuyển từ A sang C.

### Hiệu năng phân biệt và độ hiệu chuẩn trên tập kiểm định độc lập

| Mô hình | Số lượt ($N_{\text{Train}}$) | Số bệnh nhân ($K$) | Tỷ lệ biến cố Train (%) | Train AUROC | Test AUROC (95% CI DeLong) | PR-AUC | DeLong $p$-value (vs. C) | Brier Score | Calibration Intercept & Slope |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kịch bản A (`Naive GLM`)** | $69.633$ | $49.021$ | $11,40\%$ | $0,6562$ | $0,6518$ ($0,6421 - 0,6615$) | $0,2037$ | $1,0000$ | $0,0973$ | $\text{Intercept}: +0,0050$ \| $\text{Slope}: 1,0269$ |
| **Kịch bản B (`First-Admission GLM`)** | $49.021$ | $49.021$ | $9,01\%$ | $0,6450$ | $0,6523$ ($0,6426 - 0,6620$) | $0,2017$ | $0,6496$ | $0,0979$ | $\text{Intercept}: +0,0199$ \| $\text{Slope}: 0,7737$ |
| **Kịch bản C (`Cluster-Robust GLM`)** | $69.633$ | $49.021$ | $11,40\%$ | $0,6562$ | $0,6518$ ($0,6421 - 0,6615$) | $0,2037$ | Tham chiếu | $0,0973$ | $\text{Intercept}: +0,0050$ \| $\text{Slope}: 1,0269$ |

Khả năng phân biệt trên tập Test ($N_{\text{Test}} = 29.710$) không khác biệt có ý nghĩa thống kê giữa các mô hình ($\Delta\text{AUROC}$ giữa C và B là $-0,0005$, DeLong $p = 0,6496$). Tuy nhiên, sự khác biệt quyết định nằm ở **độ hiệu chuẩn xác suất**: việc cắt bỏ $20.612$ lượt nhập viện lặp lại ở Kịch bản B làm giảm tỷ lệ biến cố nền từ $11,40\%$ xuống $9,01\%$, khiến $\text{Calibration Slope}$ sụt giảm nghiêm trọng xuống $0,7737$ (dự báo quá cực đoan ở hai đầu dải nguy cơ và đánh giá thấp rủi ro ở nhóm nguy cơ cao) cùng $\text{Brier Score}$ kém hơn ($0,0979$). Trái lại, Kịch bản C giữ nguyên phân phối thực tế và đạt $\text{Calibration Intercept} = +0,0050$ cùng $\text{Calibration Slope} = 1,0269$.

### Cỡ hiệu ứng lâm sàng, hiệu ứng biên trung bình và kiểm định mở rộng

| Biến lâm sàng trọng tâm | Kịch bản A: $\text{aOR}$ (95% CI) | Kịch bản B: $\text{aOR}$ (95% CI) | Kịch bản C: $\text{aOR}$ (95% CI) | $p$-value (C) | Tỷ số $\text{SE}_C / \text{SE}_A$ | Hiệu ứng biên $\text{AME}$ (95% CI) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `number_inpatient` ($+1$ lượt) | $1,295$ ($1,277 - 1,314$) | $1,252$ ($1,218 - 1,288$) | $1,295$ ($1,276 - 1,315$) | $<0,0001$ | $1,064$ | $+2,51\%$ ($+2,37\%$ đến $+2,66\%$) |
| `time_in_hospital` ($+1$ ngày) | $1,016$ ($1,007 - 1,025$) | $1,023$ ($1,011 - 1,035$) | $1,016$ ($1,007 - 1,025$) | $0,0005$ | $1,022$ | $+0,15\%$ ($+0,07\%$ đến $+0,24\%$) |
| `num_medications` ($+1$ thuốc) | $1,004$ ($1,000 - 1,007$) | $1,004$ ($1,000 - 1,009$) | $1,004$ ($1,000 - 1,007$) | $0,0314$ | $1,015$ | $+0,04\%$ ($+0,00\%$ đến $+0,07\%$) |
| `A1Cresult_Norm` (vs. `None`) | $0,876$ ($0,780 - 0,985$) | $0,861$ ($0,746 - 0,994$) | $0,876$ ($0,779 - 0,987$) | $0,0289$ | $1,014$ | $-1,22\%$ ($-2,27\%$ đến $-0,17\%$) |
| `A1Cresult_>7` (vs. `None`) | $0,912$ ($0,799 - 1,040$) | $0,874$ ($0,741 - 1,032$) | $0,912$ ($0,799 - 1,041$) | $0,1703$ | $1,005$ | $-0,86\%$ ($-2,08\%$ đến $+0,37\%$) |
| `A1Cresult_>8` (vs. `None`) | $0,879$ ($0,798 - 0,968$) | $0,889$ ($0,788 - 1,003$) | $0,879$ ($0,797 - 0,970$) | $0,0104$ | $1,013$ | $-1,20\%$ ($-2,08\%$ đến $-0,32\%$) |
| `change_Ch` (vs. `No`) | $1,041$ ($0,980 - 1,106$) | $1,028$ ($0,948 - 1,114$) | $1,041$ ($0,979 - 1,107$) | $0,1983$ | $1,014$ | $+0,39\%$ ($-0,20\%$ đến $+0,98\%$) |

Từ Kịch bản C, tiền sử nhập viện nội trú năm trước (`number_inpatient`) có mức giãn nở sai số chuẩn lớn nhất ($\text{SE}_C / \text{SE}_A = 1,064$) và làm tăng xác suất tái nhập viện $<30$ ngày thêm trung bình $+2,51$ điểm phần trăm mỗi lượt ($95\%\text{ CI}: +2,37\%$ đến $+2,66\%$). Kiểm định Wald bậc hai xác nhận mối quan hệ phi tuyến có ý nghĩa thống kê ở biến này ($\chi^2 = 40,595$, $p < 0,0001$), cho thấy tốc độ tăng rủi ro bão hòa dần ở nhóm nhập viện rất nhiều lần.

Với xét nghiệm $\text{HbA1c}$, việc thực hiện đo và ghi nhận kết quả bình thường (`Norm`: $\text{AME} = -1,22$ điểm $\%$, $p = 0,0224$) hoặc tăng cao (`>8`: $\text{AME} = -1,20$ điểm $\%$, $p = 0,0076$) đều đi kèm xác suất tái nhập viện thấp hơn đáng kể so với nhóm không được chỉ định đo (`None`), trong khi ở Kịch bản B nhóm `A1Cresult_>8` mất ý nghĩa thống kê ($p > 0,05$) do mất cỡ mẫu. Tương tác `A1Cresult × change` không có ý nghĩa thống kê ($\chi^2 = 3,292$, $p = 0,3488$).

### Phân tích độ nhạy

Khi huấn luyện mô hình riêng trên nhóm nhập viện $\ge 2$ lần và kiểm định trên toàn bộ tập Test ($N_{\text{Test}} = 29.710$), $\text{Test AUROC}$ giảm xuống $0,6107$ ($95\%\text{ CI}: 0,6005 - 0,6209$) và đường cong hiệu chuẩn lệch mạnh ($\text{Intercept} = -0,5896$, $\text{Slope} = 1,5694$) do chênh lệch tỷ lệ biến cố nền. Khi đánh giá riêng trên phân nhóm tái nhập viện nhiều lần trong tập Test ($N_{\text{Test}} = 13.587$, tỷ lệ biến cố thực tế $20,00\%$), $\text{Test AUROC}$ đạt $0,5614$ ($95\%\text{ CI}: 0,5493 - 0,5735$), $\text{Brier Score} = 0,1586$ và $\text{Calibration Slope} = 0,8846$.

## Bàn luận
### Diễn giải phương pháp luận và ý nghĩa lâm sàng

Nghiên cứu lý giải nghịch lý thường gặp trong y văn sử dụng bộ dữ liệu *Diabetes 130-US Hospitals*: các báo cáo công bố $\text{Accuracy} > 85\%$ thường bắt nguồn từ việc áp dụng SMOTE trước khi chia tập hoặc giữ lại nhóm tử vong/hospice (Vandewiele et al., 2021). Khi tuân thủ nghiêm ngặt quy trình dịch tễ học — loại trừ nguy cơ cạnh tranh, chia tập theo cụm `patient_nbr` và không cân bằng mẫu giả — sức mạnh phân biệt thực tế của dữ liệu EHR nội trú đạt $\text{Test AUROC} \approx 0,652$, tương đồng với các thang điểm tiên lượng ngoại kiểm như DERRI (Rubin et al., 2016).

Kết quả khẳng định **tính ưu việt của ước lượng vững theo cụm (`Cluster-Robust GLM`) trong việc cân bằng giữa suy luận thống kê và hiệu chuẩn xác suất**. Bỏ qua cấu trúc phân cụm (Kịch bản A) làm gần $77\%$ hệ số hồi quy bị đánh giá thấp sai số chuẩn, làm tăng nguy cơ dương tính giả trong suy luận. Ngược lại, loại bỏ toàn bộ lượt nhập viện lặp lại (Kịch bản B như Strack et al., 2014) kéo tỷ lệ biến cố nền từ $11,40\%$ xuống $9,01\%$, gây méo hiệu chuẩn nghiêm trọng ($\text{Slope} = 0,7737$) và đánh giá thấp nguy cơ ở bệnh nhân nặng. Về mặt lâm sàng, việc chỉ định đo $\text{HbA1c}$ trong đợt nằm viện (kể cả khi kết quả $>8\%$) gắn với mức giảm khoảng $1,2$ điểm phần trăm nguy cơ tái nhập viện $<30$ ngày so với nhóm không đo, gợi ý rằng đánh giá kiểm soát đường huyết giúp bác sĩ tối ưu kế hoạch theo dõi sau xuất viện (Sisk et al., 2021).

### Giới hạn nghiên cứu và rủi ro sai lầm lâm sàng

1. **Thiết kế hồi cứu và tính thời sự:** Dữ liệu thu thập giai đoạn 1999–2008 nên chỉ phản ánh mối liên hệ tiên lượng (không phải nhân quả) và chưa cập nhật các thuốc điều trị đái tháo đường thế hệ mới (SGLT2i, GLP-1 RA).
2. **Thiếu biến ngoại trú:** Hồ sơ nội trú không ghi nhận mức độ tuân thủ thuốc, hỗ trợ gia đình hay điều kiện kinh tế – xã hội sau xuất viện.
3. **Suy giảm hiệu năng ở nhóm mạn tính phức tạp:** $\text{Test AUROC}$ giảm còn $0,5614$ trên phân nhóm nhập viện $\ge 2$ lần. Về hệ quả lâm sàng, sai số **âm tính giả** (đặc biệt ở mô hình lệch hiệu chuẩn như Kịch bản B) có thể khiến bệnh nhân nguy cơ cao xuất viện mà thiếu kế hoạch tái khám sát; ngược lại, **dương tính giả** chủ yếu làm tăng chi phí tư vấn và theo dõi sau xuất viện chứ không gây hại can thiệp xâm lấn.

### Đạo đức dữ liệu, công bằng thuật toán và an toàn triển khai

Nghiên cứu sử dụng dữ liệu công khai đã loại bỏ toàn bộ $18$ trường định danh theo chuẩn HIPAA (giấy phép CC BY 4.0) và không lưu trữ dữ liệu gốc trên kho công khai. Về tính công bằng (*fairness*), mẫu nghiên cứu mất cân đối lớn về chủng tộc (`Caucasian` chiếm đa số, `Asian` và `Hispanic` chiếm $<2\%$) và thực hành chỉ định `A1Cresult` trong dữ liệu lịch sử có thể chịu tác động bởi chênh lệch tiếp cận bảo hiểm y tế; do đó không được suy rộng kết quả cho các nhóm thiểu số cỡ mẫu nhỏ nếu chưa kiểm định phân tầng. Khi triển khai thực tế, mô hình chỉ đóng vai trò công cụ hỗ trợ sàng lọc tham khảo dưới sự giám sát và quyết định của bác sĩ điều trị (*human-in-the-loop*).

## Tài liệu tham khảo

1. **Huang, Y., Talwar, A., Chatterjee, S., & Aparasu, R. R. (2021).** Application of machine learning in predicting hospital readmissions: a scoping review of the literature. *BMC Medical Research Methodology*, 21, 96. DOI: `10.1186/s12874-021-01284-z`
2. **Lo, Y.-T., Liao, J. C., Chen, M.-H., Chang, C.-M., & Li, C.-T. (2021).** Predictive modeling for 14-day unplanned hospital readmission risk by using machine learning algorithms. *BMC Medical Informatics and Decision Making*, 21(1), 288. DOI: `10.1186/s12911-021-01639-y`
3. **Mansournia, M. A., Nazemipour, M., Naimi, A. I., Collins, G. S., & Campbell, M. J. (2021).** Reflection on modern methods: demystifying robust standard errors for epidemiologists. *International Journal of Epidemiology*, 50(1), 346–351. DOI: `10.1093/ije/dyaa260`
4. **Mertens, B. J. A., Banzato, E., & de Wreede, L. C. (2020).** Construction and assessment of prediction rules for binary outcome in the presence of missing predictor data using multiple imputation and cross-validation: Methodological approach and data-based evaluation. *Biometrical Journal*, 62(3), 724–741. DOI: `10.1002/bimj.201800289`
5. **Rubin, D. J., Handorf, E. A., Golden, S. H., Nelson, D. B., McDonnell, M. E., & Zhao, H. (2016).** Development and validation of a novel tool to predict hospital readmission risk among patients with diabetes. *Endocrine Practice*, 22(10), 1204–1215. DOI: `10.4158/E161391.OR`
6. **Shang, Y., Jiang, K., Wang, L., Zhang, Z., Zhou, S., Liu, Y., Dong, J., & Wu, H. (2021).** The 30-days hospital readmission risk in diabetic patients: predictive modeling with machine learning classifiers. *BMC Medical Informatics and Decision Making*, 21(Suppl 2), 57. DOI: `10.1186/s12911-021-01423-y`
7. **Sisk, R., Lin, L., Sperrin, M., Barrett, J. K., Tom, B., Diaz-Ordaz, K., Peek, N., & Martin, G. P. (2021).** Informative presence and observation in routine health data: A review of methodology for clinical risk prediction. *Journal of the American Medical Informatics Association*, 28(1), 155–166. DOI: `10.1093/jamia/ocaa242`
8. **Soh, J. G. S., Wong, W. P., Mukhopadhyay, A., Quek, S. C., & Tai, B. C. (2020).** Predictors of 30-day unplanned hospital readmission among adult patients with diabetes mellitus: a systematic review with meta-analysis. *BMJ Open Diabetes Research & Care*, 8, e001227. DOI: `10.1136/bmjdrc-2020-001227`
9. **Thompson, J. A., Hemming, K., Forbes, A., Fielding, K., & Hayes, R. (2021).** Comparison of small-sample standard-error corrections for generalised estimating equations in stepped wedge cluster randomised trials with a binary outcome: A simulation study. *Statistical Methods in Medical Research*, 30(2), 425–439. DOI: `10.1177/0962280220958735`
10. **Van Calster, B., McLernon, D. J., van Smeden, M., Wynants, L., & Steyerberg, E. W. (2019).** Calibration: the Achilles heel of predictive analytics. *BMC Medicine*, 17, 230. DOI: `10.1186/s12916-019-1466-7`
11. **Cameron, A. C., & Miller, D. L. (2015).** A practitioner's guide to cluster-robust inference. *Journal of Human Resources*, 50(2), 317–372. DOI: `10.3368/jhr.50.2.317`
12. **Knol, M. J., & VanderWeele, T. J. (2012).** Recommendations for presenting analyses of effect modification and interaction. *International Journal of Epidemiology*, 41(2), 514–520. DOI: `10.1093/ije/dyr218`
13. **Williams, R. (2012).** Using the margins command to estimate and interpret adjusted predictions and marginal effects. *The Stata Journal*, 12(2), 308–331. DOI: `10.1177/1536867X1201200209`
