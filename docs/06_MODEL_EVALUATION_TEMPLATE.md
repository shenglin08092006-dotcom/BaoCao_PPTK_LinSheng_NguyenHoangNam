# 06. Đánh giá kết quả và mô hình

> Ví dụ đã điền: [06_MODEL_EVALUATION_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/06_MODEL_EVALUATION_TEMPLATE.md)

| Mục đích | Đánh giá hiệu năng, bất định và rủi ro lâm sàng. Phạm vi: đồng thuận phép đo, xét nghiệm chẩn đoán, hồi quy tuyến tính, logistic, sống còn; **không gồm học máy** |
|---|---|
| Chuẩn đầu ra | CLO4, CLO5 |
| Hạn | Nháp M3 (tuần 12); hoàn thiện M4 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Hiệu năng

**Chỉ số phù hợp** (ví dụ độ chệch và giới hạn đồng thuận; Se, Sp, PPV, NPV, AUC; RMSE, R²; tỷ số nguy cơ)

Đánh giá trên tập kiểm định độc lập theo cụm `patient_nbr` ($N_{\text{Test}} = 29.710$ lượt nhập viện từ $20.969$ bệnh nhân duy nhất, tỷ lệ biến cố tái nhập viện $<30$ ngày là $11,36\%$):
* **Khả năng phân biệt (Discrimination):**
  * **Kịch bản C (`Cluster-Robust GLM` — mô hình chính):** $\text{Test AUROC} = 0,6518$ ($95\%\text{ CI}: 0,6421 - 0,6615$); $\text{PR-AUC} = 0,2037$.
  * **Đối chiếu Kịch bản A (`Naive GLM`):** $\text{Test AUROC} = 0,6518$ ($95\%\text{ CI}: 0,6421 - 0,6615$), kiểm định DeLong $p = 1,0000$ (không khác biệt về điểm ước lượng nhưng đánh giá thấp sai số chuẩn).
  * **Đối chiếu Kịch bản B (`First-Admission GLM`):** $\text{Test AUROC} = 0,6523$ ($95\%\text{ CI}: 0,6426 - 0,6620$), kiểm định DeLong $p = 0,6496$.
* **Độ chính xác xác suất tổng thể:** Kịch bản C đạt $\text{Brier Score} = 0,0973$ (tốt hơn mức $0,0979$ của Kịch bản B).
* **Cỡ hiệu ứng lâm sàng ($\text{aOR}$ và Hiệu ứng biên trung bình $\text{AME}$):**
  * Tiền sử nhập viện nội trú (`number_inpatient`): $\text{aOR} = 1,295$ ($95\%\text{ CI}: 1,276 - 1,315$, $p < 0,0001$), tương ứng $\text{AME} = +2,51$ điểm phần trăm ($95\%\text{ CI}: +2,37\%$ đến $+2,66\%$).
  * Chỉ định xét nghiệm HbA1c so với nhóm không đo (`None`): nhóm đạt ngưỡng bình thường (`Norm`) có $\text{aOR} = 0,876$ ($95\%\text{ CI}: 0,779 - 0,987$, $p = 0,0289$; $\text{AME} = -1,22$ điểm $\%$, $p = 0,0224$) và nhóm đường huyết cao (`>8`) có $\text{aOR} = 0,879$ ($95\%\text{ CI}: 0,797 - 0,970$, $p = 0,0104$; $\text{AME} = -1,20$ điểm $\%$, $p = 0,0076$).

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

* **Khoảng tin cậy $95\%$ của $\text{aOR}$:** Tính từ ma trận hiệp phương sai vững theo cụm (`cov_type='cluster'` theo `patient_nbr`), phản ánh hệ số thiết kế thực nghiệm trung bình $\text{DEFF} = 1,070$ ($\text{SE}_C > \text{SE}_A$ ở $30/39$ biến, giãn rộng trung bình $+3,15\%$).
* **Khoảng tin cậy $95\%$ của $\text{AME}$:** Tính giải tích bằng **Phương pháp Delta đa biến** dựa trên ma trận hiệp phương sai vững theo cụm.
* **Khoảng tin cậy $95\%$ của $\text{Test AUROC}$:** Tính bằng phương pháp giải tích DeLong và đối chiếu qua **Cluster Bootstrap** theo cụm `patient_nbr` (`seed=42`). Chi tiết lưu tại `outputs_tables/FINAL_MASTER_SUMMARY.xlsx` và `outputs_tables/ADVANCED_EFFECTS_ANALYSIS.xlsx`.

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

* **Tính độc lập giữa hai tập dữ liệu:** Giao thoa `patient_nbr` giữa tập Train ($49.021$ bệnh nhân) và tập Test ($20.969$ bệnh nhân) bằng $0$; tương quan lặp lại nội cụm trong tập Train được hiệu chỉnh bằng sai số chuẩn Sandwich theo cụm.
* **Đa cộng tuyến và tách biệt mô hình:** Toàn bộ $39$ đặc trưng đều có $\text{VIF}$ nằm trong ngưỡng chấp nhận; kiểm tra tự động ghi nhận $0$ cảnh báo tách biệt hoàn hảo ($\text{aOR} > 50$, $\text{aOR} < 0,02$ hoặc $\text{SE} > 5$).
* **Dạng hàm phi tuyến và tương tác:** Kiểm định Wald đồng thời xác nhận đáp ứng phi tuyến bậc hai có ý nghĩa ở `number_inpatient` ($\chi^2 = 40,595, p < 0,0001$), trong khi cụm tương tác `A1Cresult × change` không có ý nghĩa thống kê ($\chi^2 = 3,292, p = 0,3488$).

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất; nếu không có, ghi Không áp dụng và lý do)

Đánh giá trực quan qua đường cong hiệu chuẩn (`outputs/figures/calibration_comparison.png`) và hai tham số hồi quy hiệu chuẩn trên tập Test:
* **Kịch bản C (`Cluster-Robust GLM`):** Đạt độ hiệu chuẩn gần lý tưởng với $\text{Calibration Intercept} = +0,0050$ (lý tưởng $= 0$) và $\text{Calibration Slope} = 1,0269$ (lý tưởng $= 1$), cho thấy xác suất dự báo bám sát tỷ lệ tái nhập viện quan sát thực tế trên toàn dải nguy cơ.
* **Kịch bản B (`First-Admission GLM`):** Bị méo hiệu chuẩn nghiêm trọng ($\text{Intercept} = +0,0199$, $\text{Slope} = 0,7737$) do việc xóa bỏ hơn $20.600$ lượt nhập viện lặp lại làm tụt tỷ lệ biến cố nền xuống $9,01\%$, dẫn đến đánh giá thấp nguy cơ thực tế ở nhóm bệnh nhân rủi ro cao.

**Hệ quả của sai lầm** (âm tính giả, dương tính giả hoặc sai số đo trong bối cảnh lâm sàng)

* **Âm tính giả (False Negative):** Bệnh nhân có nguy cơ tái nhập viện cao nhưng bị dự báo thấp (đặc biệt khi dùng mô hình lệch hiệu chuẩn như Kịch bản B), dẫn đến xuất viện sớm mà thiếu kế hoạch theo dõi sát hoặc điều chỉnh phác đồ ngoại trú, làm tăng nguy cơ biến chứng đường huyết và tái nhập viện cấp cứu.
* **Dương tính giả (False Positive):** Bệnh nhân nguy cơ thấp bị phân loại vào nhóm cảnh báo cao, gây phân bổ dư thừa nguồn lực hậu kiểm sau xuất viện (tư vấn dinh dưỡng, gọi điện nhắc thuốc, lịch tái khám dày), dù không gây rủi ro can thiệp xâm lấn trực tiếp.

**Giới hạn** (phạm vi không được suy rộng)

* Dữ liệu quan sát hồi cứu từ 130 bệnh viện Hoa Kỳ giai đoạn 1999–2008; không phản ánh các phác đồ điều trị đái tháo đường hiện đại (như nhóm thuốc SGLT2i, GLP-1 RA) và thiếu thông tin tuân thủ điều trị ngoại trú sau xuất viện.
* Khi kiểm định độ nhạy riêng trên nhóm bệnh nhân có tiền sử nhập viện nhiều lần ($\ge 2$ lượt, $N_{\text{Test}} = 13.587$), khả năng phân biệt giảm xuống $\text{Test AUROC} = 0,5614$ ($95\%\text{ CI}: 0,5493 - 0,5735$), cho thấy không được dùng mô hình này làm công cụ phân tầng đơn độc cho nhóm bệnh nhân mạn tính phức tạp.

## Tiêu chí đạt

* Mọi chỉ số hiệu năng chính ($\text{AUROC}$, $\text{Brier Score}$, $\text{Calibration Intercept/Slope}$, $\text{aOR}$, $\text{AME}$) đều có khoảng tin cậy $95\%$ hoặc cơ sở kiểm định rõ ràng trên tập Test độc lập.
* Phân tích đầy đủ cả khả năng phân biệt lẫn độ hiệu chuẩn xác suất và hệ quả sai lầm lâm sàng.

## Lỗi thường gặp

* Chỉ báo cáo $p$-value hoặc Accuracy thô mà bỏ qua độ hiệu chuẩn xác suất ($\text{Calibration Slope}$).
* Đánh giá hiệu năng mô hình trên chính dữ liệu huấn luyện hoặc chia tập ngẫu nhiên theo lượt nhập viện làm rò rỉ thông tin bệnh nhân sang tập kiểm định.
