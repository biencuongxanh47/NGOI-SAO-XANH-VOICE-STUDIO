# NGÔI SAO XANH VOICE STUDIO – MVP

Giao diện desktop PySide6 độc lập, gọi engine TTS cục bộ qua API nội bộ của dự án nền. Đã có nhập văn bản, chọn voice từ engine, tốc độ, tạo âm thanh, nghe thử và lưu MP3/WAV (theo định dạng engine trả về).

## Chạy thử trên Windows
1. Cài dependencies dự án gốc theo `pyproject.toml`/hướng dẫn CIT.
2. Mở terminal tại thư mục gốc dự án và chạy `python -m apps.web_stream` để khởi động engine.
3. Mở terminal thứ hai, chạy `python ngoi_sao_xanh_app/studio.py`.

Engine mặc định dùng cổng 8000. Giao diện không gọi API đám mây.
