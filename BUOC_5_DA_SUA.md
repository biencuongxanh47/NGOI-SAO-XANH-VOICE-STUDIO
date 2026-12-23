# Bước 5 – Tích hợp tổng hợp văn bản dài theo từng đoạn

- Thêm `apps/long_text_tts.py`: gọi tuần tự `engine.infer()` cho từng đoạn do `apps.long_text.split_long_text()` tạo ra.
- Ghép waveform theo đúng thứ tự, chèn khoảng nghỉ cấu hình được, báo tiến độ và hỗ trợ hủy tác vụ.
- Thêm hàm lưu kết quả qua `engine.save()` (hoặc WAV qua `soundfile`).
- Thêm kiểm thử với lõi TTS giả lập để kiểm tra luồng ghép đoạn mà không cần tải model.

**Giới hạn đã xác định:** Bước này tạo adapter tích hợp ở tầng xử lý, chưa nối vào nút TẠO GIỌNG ĐỌC của giao diện. Chưa xác nhận tổng hợp thật trên Windows/model của máy đích. MP3 cần bộ mã hóa phù hợp; không tuyên bố đã hoàn tất ở bước này.
