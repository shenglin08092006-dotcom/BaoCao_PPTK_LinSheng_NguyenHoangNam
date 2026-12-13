# Khai báo sử dụng AI

> Ví dụ đã điền: [AI_USAGE_DECLARATION.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/AI_USAGE_DECLARATION.md)

Nếu không dùng, thay toàn bộ bảng bằng câu: "Không sử dụng công cụ AI tạo sinh khi thực hiện bài nộp này."

| Công cụ và phiên bản | Ngày | Mục đích | Phần bị ảnh hưởng | Cách kiểm chứng | Sai sót đã phát hiện |
|---|---|---|---|---|---|
| **Claude (Anthropic)** | M1 (Tuần 3–4) | Gợi ý cấu trúc khung câu hỏi nghiên cứu PECO, xác định khoảng trống phương pháp và phác thảo đề cương ban đầu. | `docs/01_CLINICAL_QUESTION_TEMPLATE.md`, `README.md` | Đối chiếu lại toàn bộ biến số thực tế của bộ dữ liệu UCI ID 296 và khung yêu cầu của học phần. | Đề cương ban đầu chưa tính đến tốc độ xử lý khi chạy GEE trên $100.000$ dòng; nhóm đã tự điều chỉnh sang Cluster-Robust GLM. |
| **Gemini (Google)** | M2 (Tuần 5–8) | Hỗ trợ tìm kiếm từ khóa Boolean, sàng lọc danh mục tài liệu mở (Open Access) và soạn thảo chuẩn hóa các biểu mẫu kế hoạch nghiên cứu. | `docs/02_DATA_AUDIT_TEMPLATE.md`, `docs/03_LITERATURE_REVIEW_TEMPLATE.md`, `docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md`, `docs/05_STATISTICAL_ANALYSIS_PLAN.md` | Mở trực tiếp từng bài báo gốc để kiểm tra tác giả, năm, cỡ mẫu; xác thực $100\%$ mã DOI qua Crossref bằng `python run.py check`. | Một số bài phương pháp kinh điển (như Norton et al., 2019) bị chặn tường phí nên nhóm đã loại bỏ và thay thế bằng các nguồn mở có bản toàn văn. |
| **NotebookLM (Google)** | M2–M3 (Tuần 6–10) | Tổng hợp chéo nội dung từ 10 bài báo PDF toàn văn đã tải về, lập ma trận bằng chứng và đối chiếu mâu thuẫn phương pháp. | `docs/03_LITERATURE_REVIEW_TEMPLATE.md`, phần Bàn luận trong báo cáo | Kiểm tra chéo từng trích dẫn của NotebookLM với trang gốc của tệp PDF tương ứng và xác minh số liệu thống kê gốc. | Không phát hiện sai lệch số liệu sau khi nạp đúng tệp PDF toàn văn; nhóm tự biên tập lại văn phong cho phù hợp cấu trúc báo cáo. |
| **Gemini (Google)** | M3–M4 (Tuần 9–14) | Hỗ trợ viết mã Python làm sạch dữ liệu, chia tập `StratifiedGroupKFold`, huấn luyện 3 kịch bản GLM, tính giải tích $\text{AME}$ theo phương pháp Delta và vẽ biểu đồ. | `notebooks/01_cleaning.ipynb` đến `04_evaluation.ipynb`, `docs/06_MODEL_EVALUATION_TEMPLATE.md`, `docs/08_PROJECT_REFLECTION_TEMPLATE.md` | Chạy kiểm định tự động toàn bộ ràng buộc toán học ($0$ rò rỉ bệnh nhân, kiểm tra $\text{VIF}$, đối chiếu $\text{AME}$ giải tích với `sm.Logit.get_margeff()` trên mẫu thử). | AI sinh mã gọi `sm.GEE` gây treo trên cụm lớn, gọi nhầm `.get_margeff()` trên `GLMResults` (`AttributeError`) và lệch khóa `model_C1` (`KeyError`); nhóm đã phát hiện và sửa trực tiếp trong mã nguồn. |

Chúng tôi chịu trách nhiệm hoàn toàn về bài nộp. Không đưa dữ liệu nhận diện được hoặc dữ liệu hạn chế truy cập vào công cụ AI.
