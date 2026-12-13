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

| Tác giả / Năm | Thiết kế | Cỡ mẫu | Phương pháp | Kết quả chính | Hạn chế / Vai trò trong đề tài | DOI |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Rubin et al. (2016)** | Đoàn hệ hồi cứu EHR (Boston Medical Center, 2004–2012) | $44.203$ lượt xuất viện ($17.284$ bệnh nhân đái tháo đường) | Hồi quy logistic đa biến kết hợp GEE xây dựng thang điểm DERRI™ (chia 60/40 theo bệnh nhân) | Xác định 10 yếu tố dự báo; đạt $\text{AUROC} = 0,70$ (train) và $0,69$ (validation), độ hiệu chuẩn tốt | Nghiên cứu đơn trung tâm, thiếu dữ liệu HbA1c; xác nhận mốc AUROC thực tế $\sim 0,65 - 0,70$ khi chia theo bệnh nhân | `10.4158/E161391.OR` |
| **Shang et al. (2021)** | Nghiên cứu dự báo hồi cứu trên bộ dữ liệu *Health Facts* (130 bệnh viện Mỹ) | $100.244$ bản ghi (tỷ lệ tái nhập viện $<30$ ngày $= 11,22\%$) | Xóa cột `weight` ($97\%$), thay mode cho `race`, xóa dòng thiếu chẩn đoán, dùng SMOTE và Random Forest | Random Forest đạt AUC cao hơn các bộ phân loại khác trên tập cân bằng mẫu | Chưa hiệu chỉnh cấu trúc phân cụm đa lần nhập viện theo `patient_nbr`, xóa dòng thiếu và chưa đánh giá Calibration | `10.1186/s12911-021-01423-y` |
| **Lo et al. (2021)** | Đoàn hệ hồi cứu EHR tại bệnh viện đại học Đài Loan (2018–2019) | $37.091$ bệnh nhân ($55.933$ lượt); lọc còn $24.722$ bệnh nhân | So sánh Logistic Regression, Random Forest, XGBoost, CatBoost (5-fold CV); giữ nhóm riêng cho biến khuyết | CatBoost (21 biến) đạt $\text{AUROC} = 0,9909$, $\text{AUPRC} = 0,7711$; tiền sử nhập viện và số thuốc là yếu tố mạnh | Đơn trung tâm, kết cục tái nhập viện cùng chẩn đoán trong 14 ngày (tỷ lệ thấp $1,22\%$) và chưa kiểm định Calibration | `10.1186/s12911-021-01639-y` |
| **Soh et al. (2020)** | Tổng quan hệ thống (23 bài) & phân tích gộp (18 bài) giai đoạn 1998–2018 | Tổng hợp $>2,16\text{ triệu}$ bệnh nhân đái tháo đường trưởng thành | Mô hình tác động ngẫu nhiên (*Random-effects meta-analysis*), thang điểm chất lượng NOS | Suy tim ($\text{OR}=1,81$), bệnh thận ($\text{OR}=1,69$), dùng insulin ($\text{OR}=1,45$) và bảo hiểm ($\text{OR}=1,41$) dự báo mạnh tái nhập viện $<30$ ngày | Độ không đồng nhất lâm sàng cao giữa các nghiên cứu và chưa phân tích tác động của cấu trúc cụm lặp lại | `10.1136/bmjdrc-2020-001227` |
| **Huang et al. (2021)** | Tổng quan phạm vi (*Scoping review*) các mô hình dự báo tái nhập viện tại Mỹ | 43 nghiên cứu (cỡ mẫu trung vị $23.882$) | Tổng hợp hiệu năng phân biệt (AUC) giữa hồi quy logistic chuẩn hóa và các thuật toán học máy | Trung vị $\text{AUROC}$ của hồi quy logistic chuẩn hóa đạt $0,65$ (IQR: $0,64 - 0,75$), toàn bộ mô hình đạt $0,68$ | Đa số nghiên cứu chỉ báo cáo AUC mà thiếu kiểm định độ hiệu chuẩn xác suất và ngoại suy | `10.1186/s12874-021-01284-z` |
| **Sisk et al. (2021)** | Tổng quan hệ thống phương pháp luận dữ liệu EHR khuyết | 36 bài báo phương pháp tiên lượng lâm sàng | Phân loại kỹ thuật xử lý *Informative Presence* (IP) và *Informative Observation* (IO) | Giữ trạng thái "không đo/không xét nghiệm" làm nhóm phân loại riêng tận dụng được quyết định lâm sàng và tăng độ chính xác dự báo | Cơ sở phương pháp cho kỹ thuật *missing-as-category* đối với biến `A1Cresult = None` ($83,28\%$) | `10.1093/jamia/ocaa242` |
| **Mertens et al. (2020)** | Phương pháp luận & mô phỏng kết hợp dữ liệu đoàn hệ lâm sàng | Mô phỏng MCAR/MAR & 2 bộ dữ liệu lâm sàng ($N = 1.053$) | Kết hợp Đa nội suy (*Multiple Imputation / MICE*) với kiểm định chéo và hiệu chuẩn mô hình logistic | Chứng minh phải khớp bộ nội suy MICE độc lập trên tập huấn luyện trước khi áp dụng cho tập kiểm định để tránh rò rỉ dữ liệu | Cơ sở cho quy trình chỉ `fit` MICE trên `X_train` rồi `transform` trên `X_test` | `10.1002/bimj.201800289` |
| **Mansournia et al. (2021)** | Phương pháp luận dịch tễ học (*Education Corner*) | Phân tích giải tích & dữ liệu lặp lại phân cụm | Đối chiếu sai số chuẩn mô hình chuẩn với *Robust / Cluster-robust standard errors* | Vi phạm tính độc lập trong cụm làm sai số chuẩn thông thường bị thu hẹp giả tạo; sai số chuẩn vững theo cụm khắc phục sai lệch suy luận | Giải thích trực tiếp hiện tượng giãn nở sai số chuẩn $\text{SE}_C > \text{SE}_A$ trên dữ liệu đa lần nhập viện | `10.1093/ije/dyaa260` |
| **Thompson et al. (2021)** | Nghiên cứu mô phỏng quy mô lớn cho dữ liệu cụm nhị phân | $1.000$ bộ dữ liệu mô phỏng mỗi kịch bản | So sánh GEE (`Independent` vs. `Exchangeable`) với các bộ ước lượng sai số chuẩn Sandwich | GEE cấu trúc `Independent` kèm sai số chuẩn Sandwich duy trì tỷ lệ sai lầm loại I và độ phủ $95\%$ CI ổn định nhất khi cỡ cụm không đều | Cơ sở lựa chọn hồi quy logistic vững theo cụm (`cov_type='cluster'`) cho dữ liệu cụm bệnh nhân | `10.1177/0962280220958735` |
| **Van Calster et al. (2019)** | Phương pháp luận đánh giá mô hình tiên lượng (STRATOS) | Dữ liệu phát triển ($N = 5.677$) & kiểm định ngoài ($N = 4.888$) | Đánh giá độ hiệu chuẩn (*Calibration Intercept, Slope, Curve*) trong hồi quy logistic | Mô hình có AUC tốt vẫn có thể dự báo lệch chuẩn nghiêm trọng nếu thay đổi tỷ lệ biến cố nền hoặc quá khớp | Cơ sở chứng minh ưu thế của Kịch bản C ($\text{Slope} = 1,0269$) so với Kịch bản B ($\text{Slope} = 0,7737$) | `10.1186/s12916-019-1466-7` |
| **Cameron & Miller (2015)** | Hướng dẫn thực hành suy luận cụm | Dữ liệu vi mô phân nhóm đa cấp | Sai số chuẩn vững theo cụm (*Cluster-Robust SE*) & hệ số thiết kế ($\text{DEFF}$) | Lượng hóa mức độ thu hẹp sai số chuẩn và lạm phát $p$-value khi bỏ qua tương quan nội cụm | Cơ sở tính toán và diễn giải hệ số thiết kế $\text{DEFF} = 1,070$ và tỷ số $\text{SE}_C/\text{SE}_A$ | `10.3368/jhr.50.2.317` |
| **Williams (2012)** | Thuật toán & thực hành thống kê | Dữ liệu lâm sàng phi tuyến | Xác suất dự báo biên hóa (*Predictive Margins*), thay đổi rời rạc & phương pháp Delta | Chuẩn hóa công thức tính đạo hàm xác suất, thay đổi rời rạc $0 \rightarrow 1$ và khoảng tin cậy $95\%$ qua ma trận Jacobian | Nền tảng triển khai thuật toán tính $\text{AME}$ và đường cong rủi ro chuẩn hóa trong Python | `10.1177/1536867X1201200209` |
| **Knol & VanderWeele (2012)** | Hướng dẫn dịch tễ học quốc tế | Các nghiên cứu quan sát y sinh | Khung phân tích biến đổi hiệu ứng (*Effect Modification*) và tương tác | Chuẩn hóa quy trình kiểm định đồng thời và trình bày tác động chéo giữa hai phơi nhiễm lâm sàng | Cơ sở thiết kế bảng đối chiếu và kiểm định Wald đồng thời cho tương tác `A1Cresult × change` | `10.1093/ije/dyr218` |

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
