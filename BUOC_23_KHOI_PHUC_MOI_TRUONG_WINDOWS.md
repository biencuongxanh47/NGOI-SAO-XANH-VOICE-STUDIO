# Bước 23 – Khôi phục môi trường Windows và dùng lại model hiện có

## Đã thay đổi
- Launcher Windows tự build frontend lần đầu nếu ZIP chưa có `dist`.
- Launcher kiểm tra và ưu tiên dùng `.venv` hiện tại; nếu thiếu thì tự tìm `.venv` ở `DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP`.
- Chỉ khi cả hai môi trường không dùng được mới chạy `uv sync --frozen --group desktop`.
- Backend tự tìm cache VieNeu theo thứ tự: cache trong ứng dụng, cache Hugging Face của tài khoản Windows, cache trong thư mục BACKUP cũ.
- Không sao chép model và không tải lại nếu cache cũ được tìm thấy.
- Thêm kiểm thử cho cơ chế tìm cache.

## Kiểm thử thực hiện trong môi trường phát triển
- `py_compile apps/runtime_paths.py`: đạt.
- 49 kiểm thử liên quan startup, cache ONNX, danh mục model, MIME và cache HF: đạt.
- Toàn bộ suite chưa thể thu thập hết trong môi trường phát triển này vì thiếu package `sea_g2p`; đây là thiếu dependency của môi trường kiểm thử, không phải kết luận về máy Windows của người dùng.
- Chưa chạy được frontend build và chưa thực hiện suy luận VieNeu thật/MP3 trên Windows trong môi trường này.

## Chạy
Giải nén ZIP, giữ nguyên thư mục BACKUP hiện tại, sau đó mở `run_desktop_app.bat` trong thư mục mới.
