# 01. Câu hỏi lâm sàng

> Ví dụ đã điền: [01_CLINICAL_QUESTION_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/01_CLINICAL_QUESTION_TEMPLATE.md)

| Mục đích | Chuyển vấn đề y sinh thành câu hỏi trả lời được |
|---|---|
| Chuẩn đầu ra | CLO1 |
| Hạn | Ý tưởng M1 (tuần 4); hoàn thiện M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Bối cảnh

**Bối cảnh** (thực trạng y tế hoặc kỹ thuật và khoảng trống tri thức)

Tái nhập viện ngoài kế hoạch trong 30 ngày ở bệnh nhân đái tháo đường nội trú gây gánh nặng lớn về điều trị và chi phí. Trên bộ dữ liệu *Diabetes 130-US Hospitals (1999–2008)*, nhiều nghiên cứu trước coi mọi lượt nhập viện là độc lập, giữ lại ca tử vong/hospice, xóa bỏ dòng thiếu HbA1c hoặc dùng SMOTE trước khi chia tập — dẫn đến sai số chuẩn bị thu hẹp giả tạo và xác suất dự báo lệch chuẩn.

**Các bên liên quan** (ai hưởng lợi hoặc chịu tác động)

Bác sĩ nội tiết và điều trị nội trú (nhận diện nhóm nguy cơ cao trước xuất viện), nhà quản lý bệnh viện (phân bổ nguồn lực tái khám sớm), và nhà nghiên cứu thống kê y sinh.

## Câu hỏi

**Quần thể** (đối tượng và tiêu chí chọn, loại)

* **Chọn:** Bệnh nhân nội trú chẩn đoán đái tháo đường tại 130 bệnh viện Hoa Kỳ (1999–2008), tổng $101.766$ lượt nhập viện ($71.518$ bệnh nhân).
* **Loại:** $2.423$ lượt ($2,38\%$) tử vong tại viện hoặc chuyển chăm sóc giảm nhẹ/hospice (`discharge_disposition_id` $\in \{11, 13, 14, 19, 20, 21\}$) do không còn nguy cơ tái nhập viện; còn lại **$99.343$ lượt ($69.990$ bệnh nhân)**.

**Can thiệp hoặc phơi nhiễm** (PICO hoặc PECO; phép đo mới nếu là nghiên cứu đo lường)

Cấu trúc phân cụm đa lần nhập viện theo mã bệnh nhân (`patient_nbr`) và trạng thái chỉ định xét nghiệm `A1Cresult` (`None` [không đo — nhóm tham chiếu], `Norm`, `>7`, `>8`), hiệu chỉnh theo các yếu tố lâm sàng chính (`number_inpatient`, `time_in_hospital`, `num_medications`, `change`, `age_midpoint`, `diag_1_group`).

**So sánh** (nhóm hoặc phương pháp tham chiếu)

Đối chiếu 3 kịch bản hồi quy logistic trên cùng tập kiểm định độc lập ($30\%$ số bệnh nhân, $N = 29.710$ lượt):
* **Kịch bản A (Naive GLM):** Coi mọi lượt nhập viện là độc lập.
* **Kịch bản B (First-Admission GLM):** Chỉ giữ lượt nhập viện đầu tiên của mỗi bệnh nhân.
* **Kịch bản C (Cluster-Robust GLM):** Dùng toàn bộ lượt nhập viện kèm sai số chuẩn vững theo cụm `patient_nbr`.

**Kết cục** (biến đo, đơn vị, thời điểm)

Tái nhập viện ngoài kế hoạch trong $<30$ ngày sau xuất viện (`readmitted_30d`: `1` nếu `<30`, `0` nếu `>30` hoặc `NO`), đánh giá qua sai số chuẩn ($\text{SE}$), tỷ số chênh hiệu chỉnh ($\text{aOR}$, $95\%$ CI), $\text{AUROC}$ (kiểm định DeLong), $\text{Brier Score}$ và $\text{Calibration Slope}$.

**Câu hỏi nghiên cứu** (một câu hỏi chính)

Trên bệnh nhân đái tháo đường nội trú đã loại trừ nguy cơ cạnh tranh tử vong/hospice, việc hiệu chỉnh tương quan đa lần nhập viện theo `patient_nbr` và giữ trạng thái không đo HbA1c làm thay đổi sai số chuẩn suy luận và độ hiệu chuẩn nguy cơ tái nhập viện $<30$ ngày như thế nào so với mô hình giả định độc lập hoặc chỉ lấy lượt nhập viện đầu tiên?

## Giả thuyết và tác động

**Giả thuyết H0 và Ha** (nếu câu hỏi là ước lượng, nêu đại lượng cần ước lượng và ngưỡng chấp nhận)

* **$H_0$:** Hiệu chỉnh tương quan cụm theo `patient_nbr` không làm mở rộng sai số chuẩn ($\text{SE}_C = \text{SE}_A$) và không cải thiện độ hiệu chuẩn ($\text{Calibration Slope}$) so với mô hình bỏ qua cấu trúc cụm hoặc chỉ lấy lượt đầu tiên.
* **$H_a$:** Mô hình hiệu chỉnh cụm (Kịch bản C) làm tăng sai số chuẩn ở đa số hiệp biến ($\text{SE}_C > \text{SE}_A$) để khắc phục $p$-value lạc quan giả tạo, đồng thời giữ độ hiệu chuẩn ($\text{Calibration Slope} \approx 1,0$) tốt hơn mô hình chỉ lấy lượt nhập viện đầu tiên.

**Tác động kỳ vọng** (kết quả giúp cải thiện điều gì, trong giới hạn nào)

Cung cấp quy trình ước lượng nguy cơ tái nhập viện trung thực, không rò rỉ dữ liệu và hiệu chuẩn sát tỷ lệ thực tế ($\sim 11,4\%$); giới hạn ở dữ liệu quan sát hồi cứu (1999–2008) nên chỉ phản ánh giá trị tiên lượng, không suy diễn nhân quả can thiệp.

## Tiêu chí đạt

* Câu hỏi xác định rõ quần thể ($N = 99.343$ lượt), 3 kịch bản so sánh (A, B, C) và kết cục nhị phân tái nhập viện $<30$ ngày.
* Giả thuyết kiểm định được bằng đại lượng định lượng ($\text{SE}_C/\text{SE}_A$, $\text{Calibration Slope}$, kiểm định DeLong).

## Lỗi thường gặp

* Đặt câu hỏi quá rộng hoặc tối ưu chỉ số phân loại (Accuracy) trên dữ liệu mất cân bằng ($\sim 11,4\%$) thay vì độ hiệu chuẩn xác suất và sai số chuẩn suy luận.
* Dùng ngôn ngữ nhân quả cho thiết kế nghiên cứu quan sát hồi cứu.
* Bỏ qua nguy cơ cạnh tranh (giữ lại ca tử vong/hospice) hoặc coi các lượt nhập viện lặp lại của cùng một bệnh nhân là quan sát độc lập.
