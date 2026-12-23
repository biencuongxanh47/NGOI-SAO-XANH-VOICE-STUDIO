# NGÔI SAO XANH VOICE STUDIO – Bước 2

- Bổ sung lớp tương thích tokenizer cho engine ZeroTTS: hỗ trợ `encode()` và `encode_batch()`.
- Bổ sung bộ kiểm thử hồi quy độc lập cho hai kiểu API tokenizer và trường hợp thiếu API.
- Không thay đổi mô hình, dữ liệu giọng hoặc cấu hình hệ thống của người dùng.

Lưu ý: đã kiểm tra cú pháp Python; kiểm thử âm thanh đầu-cuối vẫn cần môi trường có model ONNX và phụ thuộc runtime tương ứng.
