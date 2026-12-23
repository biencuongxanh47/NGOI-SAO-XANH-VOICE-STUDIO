# NGÔI SAO XANH VOICE STUDIO – Bước 1

Đã xử lý lớp tương thích tokenizer ở engine VieNeu v3 Turbo ONNX: hỗ trợ cả `encode()` và `encode_batch()`; nếu tokenizer không có cả hai API sẽ báo lỗi rõ kiểu đối tượng thay vì lỗi mơ hồ.

Đây là bản mã nguồn bước 1, chưa phải bộ cài EXE và chưa xác nhận được việc tổng hợp âm thanh trên máy Windows đích vì môi trường hiện tại không có mô hình TTS của máy người dùng.

Giữ nguyên cấu trúc dự án và các thành phần giấy phép gốc.
