# Bước 18 – Kết nối bộ điều phối nhịp đọc với lõi TTS thực tế

## Thay đổi
- Thêm `_write_prosody_speech` và `_synthesize_prosody_to_file` trong `apps/web_stream.py`.
- Hàm tổng hợp gọi trực tiếp callback `infer_one` được tạo từ `_tts_infer`, tức gọi `engine.infer()` của model đang hoạt động; không dùng engine giả lập.
- Luồng `POST /api/tts/generate-to-history` hiện dùng bộ lập nhịp đọc cho chế độ tạo bản ghi thông thường (không bật phụ đề/chỉnh sửa từng câu).
- Ghi WAV tuần tự ra đĩa, không ghép toàn bộ bài dài vào RAM; vẫn áp dụng từ điển phát âm, tốc độ đọc và kiểm tra hủy tác vụ.
- Bổ sung endpoint `POST /api/tts/generate-with-prosody` để gọi trực tiếp luồng TTS thật và tải WAV/MP3, cho phép cấu hình khoảng nghỉ.

## Kiểm tra đã chạy
- `python -m py_compile apps/web_stream.py`: đạt.
- `python -m pytest -q tests/test_prosody_tts.py tests/test_long_text_tts.py tests_step16_prosody.py`: 11 passed.

## Giới hạn cần nói rõ
- Chưa chạy model VieNeu thật trong môi trường Windows đích; do đó chưa xác nhận chất lượng âm thanh thực tế hoặc khả năng tải MP3 trên máy người dùng.
- Nhánh tạo phụ đề/chỉnh sửa từng câu tiếp tục dùng pipeline cue hiện hữu để không phá đồng bộ phụ đề và mốc thời gian.
