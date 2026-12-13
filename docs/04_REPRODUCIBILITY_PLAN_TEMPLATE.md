# 04. Kế hoạch tái lập

> Ví dụ đã điền: [04_REPRODUCIBILITY_PLAN_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md)

| Mục đích | Bảo đảm người khác chạy lại được từ dữ liệu thô |
|---|---|
| Chuẩn đầu ra | CLO6 |
| Hạn | Kế hoạch M2; cập nhật M3 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Quản lý

**Quy ước nhánh và commit** (theo CONTRIBUTING hoặc quy ước riêng)

Tuân thủ `CONTRIBUTING.md`: không push trực tiếp lên `main`; mọi cập nhật được thực hiện trên nhánh chức năng (`feat/cleaning`, `feat/modeling`, `docs/templates`) và gộp vào `main` thông qua Pull Request.

**Môi trường** (phiên bản Python, tệp khoá phiên bản)

* **Ngôn ngữ:** Python `3.12+` (đã kiểm thử mượt trên Google Colab và môi trường local).
* **Thư viện cốt lõi (khai báo tại `requirements.txt`):** `pandas`, `numpy`, `scipy`, `statsmodels`, `scikit-learn`, `ucimlrepo`, `matplotlib`, `seaborn`, `openpyxl`.

**Từ điển dữ liệu** (vị trí và người cập nhật; xem data/data_dictionary.csv)

Lưu trữ và cập nhật đồng bộ tại `data/data_dictionary.csv` (mô tả đầy đủ $39$ cột đặc trưng, biến kết cục `readmitted_30d` và biến cụm `patient_nbr` khớp $100\%$ với các tệp CSV trong `data/processed/`).

## Thực thi

**Trình tự chạy** (lệnh và notebook theo thứ tự)

1. **Cài đặt môi trường & kiểm tra cấu trúc:** `python run.py setup`
2. **Tiền xử lý & chia tập chống rò rỉ (`notebooks/01_cleaning.ipynb`):** Tải dữ liệu UCI ID 296, loại ca tử vong/hospice, tách Train/Test $70/30$ theo `patient_nbr`, giữ nhóm `A1Cresult = None`, nội suy MICE trên Train và xuất dữ liệu sạch ra `data/processed/`.
3. **Khám phá dữ liệu (`notebooks/02_eda.ipynb`):** Thống kê mô tả quần thể, phân tích tỷ lệ khuyết và cấu trúc phân cụm theo bệnh nhân.
4. **Mô hình hóa, Hiệu chuẩn & Phân tích nâng cao (`notebooks/03_inference.ipynb`):** Huấn luyện 3 kịch bản (A, B, C), tính AUROC (DeLong), Brier Score, Calibration Curve, Hiệu ứng biên trung bình ($\text{AME}$), kiểm định phi tuyến và tương tác `A1Cresult × change`, xuất bảng Excel và biểu đồ 300 DPI.
5. **Kiểm tra tự động toàn dự án:** `python run.py check`

**Hạt giống ngẫu nhiên** (mặc định 42)

Cố định `random_state = 42` (`np.random.seed(42)`) tại toàn bộ các bước phân chia tập dữ liệu (`StratifiedGroupKFold`), nội suy đa biến (`IterativeImputer`) và ước lượng khoảng tin cậy Bootstrap.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

* **Người thực hiện & Thời điểm:** Thành viên `TV1` (`shenglin08092006-dotcom`), kiểm thử toàn bộ pipeline từ kernel sạch.
* **Kết quả:** Chạy hoàn tất không lỗi trong $<15\text{ giây}$; toàn bộ 5 chốt kiểm định toàn vẹn dữ liệu (`[PASS]`), chỉ số $\text{Test AUROC} = 0,6518$, $\text{Calibration Slope} = 1,0269$ và hệ số $\text{AME}$ tái lập chính xác $100\%$.

## Tiêu chí đạt

* Một người dùng khác có thể tái lập toàn bộ bảng số liệu và biểu đồ từ đầu đến cuối chỉ bằng việc chạy tuần tự 3 notebook (`01` $\rightarrow$ `02` $\rightarrow$ `03`) mà không cần chỉnh sửa thủ công.

## Lỗi thường gặp

* Lưu đường dẫn tuyệt đối của Google Drive (`/content/drive/MyDrive/...`) trong notebook thay vì đường dẫn tương đối chuẩn từ `src/paths.py`, khiến máy khác không chạy lại được.
* Sửa dữ liệu bằng tay trên Excel ngoài mã nguồn hoặc quên cố định `random_state=42` làm lệch tỷ lệ mẫu Train/Test.
* Lệch số lượng cột giữa `X_train` và `X_test` sau khi One-Hot Encoding nếu thiếu bước đồng bộ cột (`align`).
