# Bước 4 – Chuẩn bị xử lý văn bản dài

- Bổ sung `apps/long_text.py`: chia văn bản dài theo đoạn/câu, ưu tiên giữ nguyên dấu câu và thứ tự.
- Có giới hạn độ dài chunk; xử lý trường hợp một từ/token dài bất thường.
- Bổ sung kiểm thử hồi quy tại `tests/test_long_text_splitter.py`.

**Phạm vi:** đây là tiện ích chia văn bản độc lập, chưa tuyên bố đã nối vào luồng tạo giọng đọc của giao diện. Việc tích hợp vào pipeline TTS và ghép các đoạn âm thanh là bước kế tiếp.
