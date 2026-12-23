# NGÔI SAO XANH VOICE STUDIO – Bản hợp nhất sau rà soát

## Mục đích
Bản này hợp nhất source đến BƯỚC 39 và sửa lỗi cài đặt desktop đã phát hiện trong rà soát cuối.

## Lỗi quan trọng đã sửa
`pywebview` được khai báo trong `[dependency-groups].desktop` của `pyproject.toml` (PEP 735), không phải `[project.optional-dependencies]`. Các lệnh dùng `uv sync --extra desktop` là sai. Đã đổi các launcher Windows, updater, CI và Windows release workflow sang `uv sync --group desktop`; CI dùng đồng thời `--group dev --group desktop`, GPU launcher dùng `--group gpu-app --group desktop`.

Đã sửa test hồi quy `tests/test_desktop_dependency_group.py` để xác nhận đúng cấu trúc khai báo và lệnh cài đặt.

## Kiểm thử đã chạy trong môi trường hiện tại
- 38 test mục tiêu: PASS.
- Kiểm tra cú pháp Python/launcher và rà soát lệnh `--extra desktop`: đã thực hiện.
- Full pytest: BLOCKED ngay ở bước collection vì môi trường kiểm thử không có `sea_g2p`.
- `uv lock --check --offline`: BLOCKED vì môi trường không có Python 3.12 được quản lý/cài đặt; không kết luận lockfile sai.
- Frontend build: chưa chạy được do `node_modules` chưa có và môi trường không đảm bảo tải package.
- PyInstaller/Inno Setup và chạy VieNeu ONNX thật: chưa chạy trên Windows trong môi trường này.

## Cách chạy trên máy Windows
1. Giải nén toàn bộ source vào một thư mục mới, không ghi đè BACKUP.
2. Mở PowerShell tại thư mục source và chạy `packaging\windows\BUOC_39_THU_THAP_CHAN_DOAN.bat` để lưu báo cáo môi trường.
3. Nếu muốn chạy ứng dụng từ source, chạy `run_desktop_app.bat`.
4. Khi môi trường đã cài đủ dependency và giao diện build thành công, chạy `scripts\build_desktop_exe.bat` để tạo thư mục ứng dụng trong `dist`.

Không xóa thư mục BACKUP hoặc Hugging Face cache cũ. Launcher chỉ đồng bộ môi trường dự án; không được tự ý xóa model cache.

## GitHub
Workflow CI và Windows Release đã có trong `.github/workflows`. Chúng chỉ chạy khi source được đưa vào repository GitHub do người dùng sở hữu. Chưa có repository được tạo hoặc push từ phiên làm việc này.

## Phân biệt trạng thái
Đây là bản source hợp nhất đã sửa lỗi và kiểm thử có giới hạn, KHÔNG phải bộ cài `.exe` đã phát hành. Không tuyên bố model sinh giọng thật, MP3/WAV thực tế hoặc installer đã được xác nhận cho đến khi chạy thành công trên Windows với model thật.
