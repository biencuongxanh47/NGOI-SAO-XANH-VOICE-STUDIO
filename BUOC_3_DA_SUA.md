# NGÔI SAO XANH VOICE STUDIO – Bước 3

## Nội dung
- Bổ sung lựa chọn định dạng âm thanh MP3 hoặc WAV ngay trên giao diện desktop.
- Truyền định dạng được chọn vào API tổng hợp thay vì luôn yêu cầu MP3.
- Lưu tệp theo đúng phần mở rộng định dạng đã chọn.
- Giữ nguyên luồng nghe thử và lưu tệp hiện có.

## Kiểm tra đã thực hiện
- `python -m py_compile ngoi_sao_xanh_app/studio.py` thành công.

## Giới hạn xác nhận
- Chưa kiểm thử tổng hợp MP3/WAV đầu-cuối trên Windows đích vì cần chạy engine và model tại máy người dùng.
