# Bước 21 – Rà soát và kiểm thử tích hợp

## Đã xử lý
- Sửa lỗi truyền cấu hình nhịp đọc: luồng lưu lịch sử trước đây truyền `settings` nhưng hàm ghi WAV chưa nhận tham số này, khiến nhánh tạo giọng thông thường có thể trả lỗi khi chạy.
- Cấu hình của ba chế độ `news`, `inspiring`, `standard` hiện được chuyển đến bộ lập nhịp thực tế.
- Bảo toàn thẻ nghỉ thủ công `[nghỉ 2s]`: tách thẻ trước khi áp dụng từ điển phát âm và chèn đúng thời lượng im lặng.
- Khôi phục kiểm tra khả năng đọc tiếng Việt trước khi gọi engine, tránh bỏ qua kiểm tra tương thích mô hình.
- Giữ cơ chế ghi tuần tự ra WAV, kiểm tra hủy tác vụ và nhánh phụ đề/chỉnh sửa từng câu hiện hữu.

## Kiểm thử đã chạy trong môi trường làm việc
- `python -m compileall -q apps tests`: đạt.
- Bộ kiểm thử tập trung nhịp đọc, profile, long text và tích hợp writer: **18/18 đạt**.
- Thử toàn bộ pytest: không thể thu thập đầy đủ vì môi trường kiểm thử hiện tại thiếu dependency `sea_g2p`; các lỗi import này không phải kết quả thất bại của 18 bài kiểm thử tập trung.

## Chưa thể xác nhận ở đây
- Không thể chạy ứng dụng trên máy Windows 11/Ryzen của người dùng từ môi trường này.
- Không có `node_modules`, nên chưa chạy được `npm run typecheck` hoặc `npm run build` cho giao diện.
- Chưa tải/chạy model VieNeu thật; chưa xác nhận chất lượng âm thanh, thời gian tạo, MP3 và mức dùng RAM trên máy đích.

## Kết luận
Đã sửa lỗi tích hợp backend phát hiện được và kiểm thử writer bằng engine giả lập. Đây chưa phải nghiệm thu TTS thực tế trên Windows; bước đó cần chạy ứng dụng cùng model đã cài trên máy đích.
