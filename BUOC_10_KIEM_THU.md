# Bước 10 – Kết quả kiểm thử

- Đã chạy: `python -m pytest -q tests/test_long_text_tts.py tests/test_long_text_export.py tests/test_long_text_splitter.py`
- Kết quả: 9 bài kiểm thử đạt.
- Các bài kiểm thử dùng FakeEngine để xác nhận chia đoạn, gọi engine tuần tự, báo tiến độ, hủy tác vụ và xuất WAV.
- Chưa kiểm thử tổng hợp giọng thật với model trên Windows.
- Chưa chạy build frontend trong môi trường đóng gói này vì thư mục `node_modules` không có sẵn.
- Chưa xác nhận MP3 trên máy Windows; MP3 cần FFmpeg khả dụng.

Lưu ý: Đây là kết quả kiểm thử các thành phần hỗ trợ; không được hiểu là đã xác nhận toàn bộ luồng giao diện-to-model trên máy đích.
