# Quy tắc cho tác nhân AI trong repo nhóm BSDS

Repo dự án nhóm của học phần *Cơ sở Thống kê Y sinh và Khoa học Dữ liệu (BSDS)*, tạo từ `bsds-project-template`. Tệp này dành cho công cụ AI (trợ lý lập trình, agent) mà sinh viên dùng trong repo, và cho sinh viên muốn biết công cụ được phép làm gì. Chính sách đầy đủ: [docs/AI_POLICY.md](docs/AI_POLICY.md) (Mục 14 đề cương).

## Mức được phép

Dự án ở mức **Hỗ trợ có ghi chép**: AI được gợi ý ý tưởng, hỗ trợ mã, biên tập câu chữ. Nhóm kiểm chứng và công bố mọi đầu ra; AI không phải tác giả.

- Không viết thay phần diễn giải kết quả và suy ngẫm cá nhân (`docs/08_PROJECT_REFLECTION_TEMPLATE.md`, mục diễn giải trong `reports/`). Được góp ý câu chữ khi sinh viên đã tự viết.
- Không bịa tài liệu, DOI, số liệu hay kết quả. Mọi số trong báo cáo phải lấy từ đầu ra thật của mã trong repo và ghi vào `claims/claim_register.csv`.
- Mỗi lần dùng đáng kể: thêm một dòng vào `docs/AI_USAGE_DECLARATION.md` và lưu câu lệnh, phản hồi chính ở `prompts/PROMPT_LOG.md`.

## Ranh giới

- Không đọc, sao chép hay gửi lên dịch vụ AI dữ liệu nhận diện được, dữ liệu bảo mật hoặc có thoả thuận truy cập. Không đưa họ tên, mã số sinh viên, email vào tệp.
- Không commit PDF (bài báo, sách, slide) hay dữ liệu thô. Dữ liệu thô ở ngoài repo hoặc trong `data/raw/` (đã bị `.gitignore` chặn); chỉ CSV đã làm sạch ở `data/processed/` vào repo, nguồn khai ở `data/manifest.yml`.
- Không commit khoá, token, mật khẩu, tệp `.env`.
- Không đưa vào repo lời giải, đáp án hay barem của giảng viên, và không tìm cách lấy chúng.
- Không sửa `scripts/check_*.py`, `tests/` hay `.github/workflows/` để bộ kiểm báo đạt. Sửa bài, không sửa bộ kiểm.

## Làm việc với Git

Theo [CONTRIBUTING.md](CONTRIBUTING.md): nhóm từ 3 người làm theo nhánh và Pull Request, một thành viên khác review. Thêm tệp theo tên sau khi xem `git status`, không `git add -A` mù.

## Lệnh kiểm

```bash
python run.py hygiene   # nhanh, không cần cài đặt: PDF, dữ liệu thô, khoá, lời giải, AGENTS.md, chính sách AI
python run.py check     # kiểm theo mốc trong project.yml (cần python run.py setup)
python run.py test      # test của bộ công cụ
```

CI chạy `hygiene` ở mỗi lần push và Pull Request. Bộ kiểm chỉ dò theo mẫu tên tệp và luật; nó không chứng minh dữ liệu đã ẩn danh hay bài làm đúng.
