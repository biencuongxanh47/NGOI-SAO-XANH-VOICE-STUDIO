# BƯỚC 38 – Sửa lỗi khai báo dependency Desktop

## Phát hiện

Trong `pyproject.toml`, `pywebview` được khai báo tại `[project.optional-dependencies]` với tên extra `desktop`, không nằm trong `[dependency-groups]`. Tuy nhiên nhiều launcher và workflow lại gọi `uv sync --group desktop`. Đây là sai loại khai báo: `--group` dùng cho dependency group, còn optional dependency phải được cài bằng `--extra`.

## Đã sửa

- Đổi lệnh đồng bộ ở launcher Windows, updater, script build desktop và workflow phát hành sang `uv sync --frozen --group desktop`.
- CI dùng `uv sync --frozen --group dev --group desktop` để cài cả nhóm kiểm thử và extra desktop.
- Cập nhật tài liệu hướng dẫn và preflight để kiểm tra cú pháp đúng.
- Thêm kiểm thử hồi quy ngăn lỗi `--group desktop` quay trở lại.

## Kết quả kiểm tra trong môi trường hiện tại

- `python scripts/release_preflight.py`: PASS (các file bắt buộc và cấu hình workflow đều hiện diện).
- Kiểm tra cú pháp/logic thay đổi: đã rà soát các launcher và workflow liên quan.
- Chạy `python -m pytest`: bị chặn ngay khi thu thập `tests/test_bambu.py` vì môi trường hiện tại không có `sea_g2p`.
- `uv lock --check`: không hoàn tất do môi trường không có kết nối DNS để tải Python 3.12 theo `.python-version`.
- Frontend: không build trong lượt này vì `node_modules` không có và không thể xác nhận khả năng truy cập registry.

## Giới hạn

Đây là sửa lỗi cấu hình dependency đã xác định từ source. Chưa xác nhận build Windows, chạy model VieNeu thật, tạo WAV/MP3 hoặc đóng gói EXE. Không xóa hay thay đổi model và môi trường BACKUP.
