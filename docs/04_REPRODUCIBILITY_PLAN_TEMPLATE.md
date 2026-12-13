# 04. Kế hoạch tái lập

> **VÍ DỤ** trên dữ liệu tổng hợp.

| Mục đích | Bảo đảm người khác chạy lại được từ dữ liệu thô |
|---|---|
| Chuẩn đầu ra | CLO6 |
| Hạn | Kế hoạch M2; cập nhật M3 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Quản lý

**Quy ước nhánh và commit** (theo CONTRIBUTING hoặc quy ước riêng)

Theo CONTRIBUTING.md.

**Môi trường** (phiên bản Python, tệp khoá phiên bản)

Python 3.13, requirements.txt ghim phiên bản.

**Từ điển dữ liệu** (vị trí và người cập nhật; xem data/data_dictionary.csv)

data/data_dictionary.csv.

## Thực thi

**Trình tự chạy** (lệnh và notebook theo thứ tự)

make setup; make data; make analysis; make check.

**Hạt giống ngẫu nhiên** (mặc định 42)

42.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

make check chạy lại script và notebook trên bản sao tạm. Chưa chạy trên máy khác.

## Tiêu chí đạt

- Một thành viên không viết mã chạy lại được.

## Lỗi thường gặp

- Sửa dữ liệu bằng tay ngoài mã.
- Đường dẫn tuyệt đối trên máy cá nhân.
