# BƯỚC 35 – An toàn hóa cập nhật và đồng bộ môi trường

## Thay đổi
- Thay `update.bat`: không còn chạy `git pull` vô điều kiện trên bản ZIP hoặc repository chưa xác minh.
- Không tự tải và thực thi trình cài `uv` từ Internet khi thiếu công cụ.
- Đồng bộ dependency bằng `uv sync --frozen --group desktop`, khớp với `dependency-groups.desktop` trong `pyproject.toml`.
- Cập nhật chú thích launcher để không còn mô tả sai `desktop` là extra.
- Không xóa, di chuyển hoặc tải lại model VieNeu; không đụng tới thư mục BACKUP.

## Kiểm chứng trong môi trường hiện tại
- Đã đối chiếu `pyproject.toml`: `desktop` là dependency group, do đó `uv sync --group desktop` là cú pháp đúng.
- Đã rà soát script cập nhật cũ: script trước đó gọi `git pull` mà không xác minh remote, có nguy cơ lấy nhầm mã nguồn upstream.
- Đã kiểm tra nội dung script mới và xác nhận không còn lệnh `git pull` thực thi tự động, không còn lệnh tải/chạy `uv` từ Internet.
- Chưa chạy trên máy Windows của người dùng; chưa chạy model VieNeu thật; chưa tạo EXE.

## Kết luận
Bước 35 hoàn thành ở mức chỉnh sửa và kiểm tra tĩnh source. Đây là sửa lỗi an toàn cập nhật, không phải chứng nhận ứng dụng đã chạy hoàn chỉnh.
