# Case study: Cảm biến đeo có thay được ECG khi đo nhịp tim lúc nghỉ?

## Bối cảnh
Một nhóm phát triển thiết bị muốn biết số đo nhịp tim của cảm biến đeo gần ECG đến mức nào.

## Câu hỏi
Độ chệch và giới hạn đồng thuận 95% giữa hai phương pháp là bao nhiêu, và có nằm trong ngưỡng chấp nhận định trước không?

## Dữ liệu và giấy phép
Dữ liệu **tổng hợp** (CC0), sinh bằng `data/scripts/01_generate_synthetic.py`. Không phản ánh thiết bị hay người thật.

## Phân tích theo quy trình ICI
### Identify (nhận diện)
Hai phép đo liên tục, ghép cặp theo đối tượng; dùng Bland–Altman và ICC đồng thuận tuyệt đối.
### Compute (tính toán)
Chạy lần lượt `data/scripts/` rồi ba notebook.
### Interpret (diễn giải)
So khoảng tin cậy ngoài cùng của giới hạn đồng thuận với ngưỡng định trước. Xem `report/final_report.md`.

## Câu hỏi thảo luận
1. Vì sao hệ số tương quan cao không đủ để kết luận hai phương pháp thay thế được nhau?
2. Ai nên quyết định ngưỡng chấp nhận, và quyết định trước hay sau khi xem dữ liệu?

## Câu hỏi gợi mở để tự tìm hiểu
- Nếu mỗi người được đo nhiều lần, phân tích phải thay đổi thế nào?
- Sai số của cảm biến quang học có thể khác nhau giữa các nhóm người ra sao?

## Giới hạn
Dữ liệu mô phỏng, chỉ lúc nghỉ, không dùng cho quyết định lâm sàng.
