# BƯỚC 26 – Hoàn thiện bộ nhận diện đồ họa

Ngày thực hiện: 23/12/2026

## Đã thực hiện
- Tạo bộ banner thương hiệu NGÔI SAO XANH VOICE STUDIO từ artwork đã được chọn trong dự án.
- Tách biểu tượng trung tâm (ngôi sao vàng, micro và sóng âm) thành logo vuông nền xanh, viền vàng.
- Xuất bộ icon đa kích thước PNG, Windows ICO và macOS ICNS.
- Đồng bộ favicon và icon PNG của frontend.
- Thay splash screen bằng artwork thương hiệu và dòng tên sản phẩm tiếng Việt.
- Cập nhật script tạo splash để dùng logo mới và tên sản phẩm mới.
- Bổ sung kiểm thử xác nhận sự hiện diện, định dạng và kích thước tài nguyên thương hiệu.
- Giữ nguyên attribution/license của mã nguồn CIT; không xóa tên tác giả trong tài liệu pháp lý.

## Kiểm thử đã chạy
- `python -m compileall -q apps assets/brand`: PASS.
- Kiểm tra mở/verify các tệp ICO, ICNS, PNG: PASS.
- `pytest tests/test_brand_assets.py tests/test_desktop_startup.py tests/test_app_updater.py tests/test_desktop_window_fit.py`: **67 passed**.

## Chưa thể xác nhận
- Chưa build frontend vì node_modules chưa được cài trong môi trường làm việc.
- Chưa chạy GitHub Actions vì repository riêng chưa được tạo.
- Chưa build installer/EXE trên Windows.
- Chưa kiểm tra hiển thị icon trên Windows Explorer/taskbar thực tế.
- Chưa chạy model VieNeu thật hoặc xuất/nghe thử MP3/WAV trên máy Windows.

## Lưu ý
Đây là bước hoàn thiện tài nguyên đồ họa trong source, chưa phải bản cài đặt đã kiểm chứng. Tên thư mục package nội bộ CIT còn được giữ ở những nơi cần tương thích với mã nguồn gốc; điều đó không làm thay đổi tên thương hiệu hiển thị.
