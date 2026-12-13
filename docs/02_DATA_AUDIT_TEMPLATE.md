# 02. Kiểm toán dữ liệu

> **VÍ DỤ** trên dữ liệu tổng hợp.

| Mục đích | Đánh giá nguồn gốc, quyền sử dụng và chất lượng trước khi phân tích |
|---|---|
| Chuẩn đầu ra | CLO2 |
| Hạn | M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

hr_raw.csv (sinh bằng mã, không commit) và hr_agreement.csv; ba cột.

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

data/scripts/01_generate_synthetic.py, hạt giống 42.

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

Dữ liệu tổng hợp, CC0.

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

Không có người thật; mã đối tượng là giả.

## FAIR

**Findable** (định danh, DOI, mô tả)

Nằm trong repo công khai của mẫu; chưa có DOI.

**Accessible** (cách truy cập, điều kiện)

Tải qua Git.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

CSV UTF-8, đơn vị nhịp/phút.

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

Có từ điển dữ liệu, manifest, mã sinh.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

Không có giá trị thiếu theo thiết kế mô phỏng.

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

Loại giá trị ngoài 30–220 nhịp/phút (lỗi cài có chủ đích).

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

notebooks/01_cleaning.ipynb đếm bản ghi trùng và ngoài khoảng.

## Tiêu chí đạt

- Mọi quyết định làm sạch truy vết được tới mã.
- Từ điển dữ liệu khớp tên cột.

## Lỗi thường gặp

- Xoá ngoại lai không ghi lý do.
- Coi dữ liệu tải được là dữ liệu được phép phân phối lại.
