# 03. Tổng quan y văn

> Ví dụ đã điền: [03_LITERATURE_REVIEW_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/03_LITERATURE_REVIEW_TEMPLATE.md)

| Mục đích | Tổng hợp bằng chứng với trích dẫn đã kiểm chứng |
|---|---|
| Chuẩn đầu ra | CLO1, CLO7 |
| Hạn | M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Tìm kiếm

**Chiến lược tìm kiếm** (từ khoá, toán tử Boolean, cơ sở dữ liệu, ngày tìm)

* **Cơ sở dữ liệu:** PubMed / PMC, PLOS ONE, JAMA Network, BMC Medicine, ScienceDirect và Google Scholar (giai đoạn 2018–2026, kèm các bài phương pháp luận kinh điển; loại trừ nguồn không có quyền truy cập toàn văn).
* **Từ khóa & Toán tử Boolean:**
  * *Nhánh lâm sàng:* `("diabetes" OR "diabetic") AND ("30-day readmission" OR "hospital readmission") AND ("UCI" OR "130-US hospitals" OR "electronic health records")`.
  * *Nhánh phương pháp:* `("cluster-robust" OR "generalized estimating equations") AND ("average marginal effects" OR "calibration" OR "interaction" OR "missing data") AND ("logistic regression")`.
* **Ngày tìm:** Thực hiện từ tuần 1 đến tuần 3, sàng lọc từ 20 nguồn sơ bộ xuống 13 tài liệu nòng cốt và vệ tinh.

**Công cụ AI đã dùng** (công cụ, mục đích; ghi vào prompts/)

Dùng **Gemini** gợi ý từ khóa tìm kiếm và sàng lọc bài báo mở; dùng **NotebookLM** đối chiếu chéo toàn văn và lập ma trận bằng chứng (chi tiết lưu tại `prompts/PROMPT_LOG.md` và `docs/AI_USAGE_DECLARATION.md`).

**Cách kiểm chứng trích dẫn** (đối chiếu thủ công tác giả, năm, DOI, số liệu gốc)

Mở trực tiếp từng bài báo qua mã **DOI** để kiểm tra tác giả, năm xuất bản, cỡ mẫu và kết quả gốc; tự động đối chiếu toàn bộ DOI trên Crossref bằng lệnh `python scripts/check_project.py`.

## Bằng chứng

**Ma trận bằng chứng** (bảng: Tác giả/Năm, Thiết kế, Cỡ mẫu, Phương pháp, Kết quả chính, Hạn chế, DOI)

| Tác giả / Năm | Thiết kế | Cỡ mẫu | Phương pháp | Kết quả chính | Hạn chế / Vai trò | DOI |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Strack et al. (2014)** | Đoàn hệ hồi cứu EHR (130 bệnh viện Mỹ) | $101.766$ lượt ($71.518$ bệnh nhân); lọc còn $69.984$ lượt đầu | Hồi quy logistic đa biến đánh giá vai trò đo HbA1c | Đo HbA1c liên quan đến giảm nguy cơ tái nhập viện ở một số nhóm chẩn đoán | Công bố dữ liệu UCI 296; cắt bỏ $>30.000$ lượt lặp lại để tránh vi phạm độc lập | `10.1155/2014/781670` |
| **Rubin et al. (2018)** | Phát triển & kiểm định mô hình tiên lượng | $44.203$ lượt xuất viện bệnh nhân đái tháo đường | Hồi quy logistic đa biến xây dựng thang điểm DERRI | Dự báo tái nhập viện $<30$ ngày đạt $\text{AUROC} \approx 0,63 - 0,69$ | Xác nhận ngưỡng phân biệt thực tế quanh $0,65$ khi không rò rỉ dữ liệu | `10.1371/journal.pone.0209439` |
| **Vandewiele et al. (2021)** | Thực nghiệm phương pháp luận trên dữ liệu mất cân bằng | Nhiều bộ dữ liệu y sinh (bao gồm tái nhập viện) | So sánh SMOTE trước chia tập vs. sau chia tập train/test | Chứng minh SMOTE trước khi chia tập gây rò rỉ dữ liệu và tạo Accuracy ảo | Cơ sở loại bỏ SMOTE và chia tập theo cụm `patient_nbr` trước tiền xử lý | `10.1093/jamia/ocz152` |
| **Sperrin et al. (2020)** | Phương pháp luận dữ liệu EHR khuyết | Mô phỏng & dữ liệu bệnh án điện tử thực tế | Đánh giá cơ chế khuyết có thông tin (*informative missingness*) | Việc không chỉ định xét nghiệm mang thông tin lâm sàng; giữ nhóm khuyết giúp cải thiện dự báo | Cơ sở kỹ thuật *missing-as-category* cho biến `A1Cresult = None` ($83,28\%$) | `10.1016/j.jclinepi.2020.03.028` |
| **White et al. (2011)** | Hướng dẫn thực hành thống kê y sinh | Mô phỏng dữ liệu lâm sàng đa biến | Đa nội suy bằng phương trình chuỗi (*MICE*) | Điền bù dữ liệu khuyết ngẫu nhiên bảo toàn cấu trúc hiệp phương sai | Cơ sở chỉ `fit` bộ nội suy MICE trên tập Train (`X_train`) rồi `transform` Test | `10.1002/sim.4067` |
| **Liang & Zeger (1986)** | Lý thuyết thống kê sinh học kinh điển | Dữ liệu dọc và dữ liệu phân cụm lặp lại | Phương trình ước lượng tổng quát (GEE) & ma trận Sandwich | Đề xuất bộ ước lượng hiệp phương sai nhất quán khi dữ liệu lặp lại theo cá thể | Nền tảng toán học cho Kịch bản C (`cov_type='cluster'` theo `patient_nbr`) | `10.1093/biomet/73.1.13` |
| **Cameron & Miller (2015)** | Hướng dẫn thực hành suy luận cụm | Dữ liệu vi mô phân nhóm đa cấp | Sai số chuẩn vững theo cụm (*Cluster-Robust SE*) & $\text{DEFF}$ | Bỏ qua tương quan cụm làm hẹp sai số chuẩn và phóng đại mức ý nghĩa $p$-value | Cơ sở giải thích mức giãn nở sai số chuẩn $\text{SE}_C/\text{SE}_A$ và $\text{DEFF} = 1,070$ | `10.3368/jhr.50.2.317` |
| **Norton et al. (2019)** | Hướng dẫn phương pháp thống kê (*JAMA Guide*) | Ứng dụng trên hồi quy logistic y khoa | Hiệu ứng biên trung bình (*Average Marginal Effects — AME*) | Khuyến nghị quy đổi hệ số logit sang mức thay đổi xác suất trực tiếp ($\text{AME}$) | Cơ sở cho Phần A đo mức biến thiên xác suất tái nhập viện theo từng biến | `10.1001/jama.2019.1954` |
| **Williams (2012)** | Thuật toán & thực hành thống kê | Dữ liệu lâm sàng phi tuyến | Xác suất dự báo biên hóa (*Predictive Margins*) & phương pháp Delta | Chuẩn hóa công thức tính đạo hàm xác suất, thay đổi rời rạc và $95\%$ CI | Nền tảng triển khai thuật toán tính AME và đường cong rủi ro chuẩn hóa | `10.1177/1536867X1201200209` |
| **Ai & Norton (2003)** | Lý thuyết mô hình hồi quy phi tuyến | Mô hình Logit và Probit có số hạng tích | Phân tích số hạng tương tác ($X_1 \times X_2$) trong mô hình logit | Chứng minh tác động tương tác trong logit phụ thuộc vào nền rủi ro các hiệp biến | Cơ sở lý thuyết cho phân tích tương tác `A1Cresult × change` | `10.1016/S0165-1765(03)00032-6` |
| **Knol & VanderWeele (2012)** | Hướng dẫn dịch tễ học quốc tế | Các nghiên cứu quan sát y sinh | Khung phân tích biến đổi hiệu ứng (*Effect Modification*) | Chuẩn hóa kiểm định đồng thời và diễn giải tác động chéo giữa hai yếu tố lâm sàng | Cơ sở thiết kế bảng đối chiếu và kiểm định Wald cho tương tác `A1Cresult × change` | `10.1093/ije/dyr218` |
| **DeLong et al. (1988)** | Phương pháp đánh giá xét nghiệm chẩn đoán | Đường cong ROC cặp đôi tương quan | Kiểm định phi tham số so sánh $\Delta\text{AUROC}$ | Thiết lập ma trận hiệp phương sai giải tích so sánh AUC trên cùng tập mẫu | Cơ sở cho kiểm định DeLong đối chiếu Kịch bản C với A và B | `10.2307/2531595` |
| **Van Calster et al. (2019)** | Phương pháp đánh giá mô hình tiên lượng | Dữ liệu mô phỏng & lâm sàng đa trung tâm | Đánh giá độ hiệu chuẩn (*Calibration Intercept, Slope, Curve*) | Mô hình có AUC cao vẫn có thể lệch chuẩn nghiêm trọng nếu bỏ qua Calibration | Cơ sở chứng minh ưu thế của Kịch bản C ($\text{Slope} = 1,0269$) so với B ($0,7737$) | `10.1186/s12916-019-1466-7` |

**Khoảng trống** (điều y văn chưa trả lời)

* **Đánh đổi giữa tính độc lập và độ hiệu chuẩn:** Các nghiên cứu cũ hoặc coi đa lần nhập viện là độc lập, hoặc xóa bỏ toàn bộ lượt tái nhập viện sau lần đầu (Strack et al., 2014) — làm giảm giả tạo tỷ lệ biến cố nền và gây lệch đường cong hiệu chuẩn (*calibration distortion*).
* **Thiếu lượng hóa hiệu ứng biên và tương tác trên thang xác suất:** Đa số nghiên cứu chỉ báo cáo Odds Ratio hoặc Accuracy thô mà chưa quy đổi tác động của từng yếu tố sang mức biến thiên xác suất thực tế ($\text{AME}$), chưa kiểm định tính phi tuyến theo số lần nhập viện và tương tác giữa mức HbA1c với quyết định điều chỉnh thuốc.

## Tiêu chí đạt

* $100\%$ trích dẫn trong bảng bằng chứng đã được kiểm tra từ nguồn gốc và gắn mã **DOI** thực tế có thể xác minh tự động qua Crossref.
* Kết nối chặt chẽ bằng chứng y văn với thiết kế 3 kịch bản đối chiếu, phân tích AME và kiểm định tương tác của nghiên cứu.

## Lỗi thường gặp

* Chép trích dẫn hoặc mã DOI do AI tự sinh ra mà không kiểm tra tồn tại trên Crossref/PubMed.
* Trích dẫn các bài báo học máy báo cáo Accuracy $>85\%$ làm chuẩn đối chiếu mà không phát hiện bài đó đã dùng SMOTE trước khi chia tập hoặc giữ lại ca tử vong.
* Chỉ đọc tóm tắt (Abstract) mà không kiểm tra cách bài báo xử lý biến `A1Cresult = None` và cấu trúc cụm `patient_nbr`.
