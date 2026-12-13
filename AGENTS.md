# Quy tắc cho trợ lý AI trong repo dự án BSDS

Áp dụng cho mọi trợ lý AI (Claude, Codex, Copilot, ChatGPT...) mà nhóm dùng trong repo này. Sinh viên chịu trách nhiệm hoàn toàn về bài nộp; AI không phải tác giả và không thay phần diễn giải, suy ngẫm của nhóm (đề cương học phần, mục 14).

## Không bao giờ

- Đưa dữ liệu bệnh nhân, dữ liệu nhận diện được, dữ liệu có thoả thuận truy cập, khoá hay mật khẩu vào repo hoặc vào công cụ AI. Dữ liệu thô nằm ở `data/raw/` và không được commit (xem `data/README.md`).
- Commit toàn văn bài báo hay sách có bản quyền (PDF). Chỉ trích dẫn trong `.bib` và ghi số trang khi cần.
- Bịa tài liệu, DOI, số liệu hay kết quả. Mọi trích dẫn phải tra được; mọi số trong báo cáo phải lấy từ đầu ra thật của mã.
- Tải đề thi, bài của nhóm khác hay học liệu hạn chế lên công cụ AI.
- Viết hộ phần diễn giải kết quả hay suy ngẫm cá nhân.

## Luôn

- Ghi prompt quan trọng vào `prompts/PROMPT_LOG.md` (ngày, công cụ, prompt, mục đích, đầu ra đã dùng, cách kiểm chứng) và cập nhật `docs/AI_USAGE_DECLARATION.md`. Nếu không dùng AI, ghi đúng câu đã cho sẵn trong hai tệp đó.
- Kiểm chứng mọi đầu ra: chạy và kiểm thử mã được gợi ý; xác nhận phương pháp thống kê hợp với câu hỏi, thiết kế và dữ liệu; đối chiếu số liệu với đầu ra phần mềm; kiểm tra trích dẫn với nguồn gốc; rà nội dung thiên lệch.
- Làm theo `CONTRIBUTING.md`: mỗi việc một nhánh và một pull request, không push thẳng `main`.
- Chạy kiểm tra trước khi mở pull request:

```bash
python run.py test
python run.py check
```

`python run.py check` kiểm cấu trúc, từ điển dữ liệu, sổ tuyên bố, DOI, chuỗi nhạy cảm, khai báo AI và notebook theo mốc. Nó không chứng minh phân tích đúng.
