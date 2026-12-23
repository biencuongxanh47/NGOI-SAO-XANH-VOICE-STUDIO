# BƯỚC 29 – Kiểm tra chất lượng cấu trúc file âm thanh

## Đã bổ sung
- `scripts/kiem_tra_file_am_thanh.py`: kiểm tra WAV bằng thư viện chuẩn Python; kiểm tra MP3 bằng nhận diện ID3/MPEG frame header; đọc theo phần đầu file, không nạp toàn bộ audio vào RAM.
- `tests/test_audio_file_audit.py`: kiểm thử file WAV hợp lệ/rỗng/hỏng, MP3 có/không có frame header, file thiếu và định dạng không hỗ trợ.
- `packaging/windows/kiem-tra-file-am-thanh.bat`: tiện ích chạy trên Windows, hỗ trợ kéo-thả file WAV/MP3.

## Kết quả kiểm chứng trong môi trường hiện tại
- Các bài test riêng cho công cụ kiểm tra file: cần chạy bằng `python -m pytest tests/test_audio_file_audit.py -q`.
- Chạy toàn bộ suite ở môi trường hiện tại chưa thể thu thập do thiếu dependency `sea_g2p`; đây là lỗi môi trường, không được tính là test đạt.

## Giới hạn
- Kiểm tra header không chứng minh MP3 giải mã hoàn chỉnh hoặc chất lượng giọng đọc tốt. Cần nghe thử và phát bằng trình phát thực tế.
- Bước này không khẳng định model VieNeu đã sinh audio trên Windows; cũng chưa xác nhận MP3 encoder có mặt trên máy người dùng.
- Không thay đổi model, cache, pipeline sinh âm hoặc file cá nhân.

## Cách dùng trên Windows
Kéo file WAV/MP3 vào `packaging\\windows\\kiem-tra-file-am-thanh.bat`, hoặc chạy script Python với đường dẫn file.
