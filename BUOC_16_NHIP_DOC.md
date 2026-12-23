# Bước 16 – Bộ lập kế hoạch nhịp đọc

## Đã bổ sung
- `apps/prosody.py`: phân tích dấu phẩy, chấm phẩy, dấu kết câu và ranh giới đoạn để tạo kế hoạch ngắt nghỉ.
- Có giới hạn độ dài đơn vị đọc; ưu tiên ngắt ở dấu câu/ranh giới từ, không cắt giữa từ.
- Khoảng nghỉ mặc định: phẩy 140 ms, chấm phẩy 220 ms, hết câu 320 ms, hết đoạn 560 ms.
- Cấu hình có kiểm tra giới hạn hợp lệ.
- Không tự ý chuyển đổi số liệu, ngày tháng hoặc viết tắt; việc chuyển chữ số thành lời phải do quy tắc đọc riêng quyết định.

## Kiểm thử
Chạy tại thư mục gốc dự án:

```bash
python -m unittest tests_step16_prosody -v
```

Kết quả trong môi trường phát triển: 5/5 kiểm thử đạt.

## Giới hạn hiện tại
Đây là bộ lập kế hoạch nhịp đọc độc lập. Chưa khẳng định đã được nối vào mọi engine TTS hoặc pipeline giao diện. Khi tích hợp, engine có hỗ trợ pause thì truyền `pause_after_ms`; nếu không, pipeline ghép audio cần chèn đoạn silence tương ứng.
