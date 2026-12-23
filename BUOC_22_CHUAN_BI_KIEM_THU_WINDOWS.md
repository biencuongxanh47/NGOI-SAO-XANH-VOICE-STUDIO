# Bước 22 – Chuẩn bị kiểm thử thực tế trên Windows

## Mục tiêu
Chuẩn bị quy trình kiểm tra trên Windows 11 trước khi nghiệm thu TTS và đóng gói `.exe`. Máy mục tiêu đã được xác định: Ryzen 5 7530U, RAM 8 GB, iGPU Radeon; ổ C còn khoảng 55,85 GB và ổ D còn khoảng 217,77 GB (số liệu do người dùng cung cấp trước đó, cần đo lại tại thời điểm chạy).

## Công cụ chẩn đoán mới
- `packaging/windows/kiem-tra-moi-truong.bat`: chạy kiểm tra nhanh bằng PowerShell.
- `packaging/windows/kiem-tra-moi-truong.ps1`: thu thập phiên bản Windows, CPU, RAM, Python/uv/Node/npm, các dependency chính, thư mục frontend, model ONNX và dung lượng ổ C/D.
- Báo cáo được tạo ở thư mục gốc dự án với tên `BAO_CAO_KIEM_TRA_WINDOWS_*.txt`.

Các script chỉ đọc thông tin, không cài đặt, xóa hoặc sửa dữ liệu người dùng. Báo cáo chỉ xác nhận sự hiện diện của file/dependency; không xác nhận model có thể nạp hoặc tạo âm thanh thành công.

## Trình tự nghiệm thu trên máy Windows
1. Chạy `packaging\windows\kiem-tra-moi-truong.bat`, lưu báo cáo.
2. Xác nhận model VieNeu-TTS-v3-Turbo INT8 và bộ giải mã MOSS đủ file theo `apps/model_catalog.py`.
3. Chạy ứng dụng bằng `run_desktop_app.bat`, chọn model CPU và giọng nam miền Bắc.
4. Tạo thử văn bản khoảng 200–300 chữ; xuất WAV và MP3; nghe kiểm tra dấu, phụ âm cuối, tên riêng và nhịp nghỉ.
5. Thử ba profile `news`, `inspiring`, `standard`; thử `[nghỉ 2s]`, từ điển phát âm và hủy tác vụ.
6. Thử văn bản dài 3.000–5.000 chữ; ghi nhận thời gian, RAM đỉnh, kích thước tệp và khả năng tiếp tục/hủy.
7. Chỉ sau khi các bước trên đạt mới chạy build `.exe` và thử trên một thư mục sạch không có môi trường phát triển.

## Tiêu chí đạt
- Tạo được cả WAV và MP3, tệp mở/phát được.
- Không mất chữ, không đọc thành tiếng chỉ dẫn `[nghỉ 2s]`; khoảng nghỉ gần đúng 2 giây.
- Ba profile tạo cấu hình khác nhau, không quảng cáo khả năng biểu cảm/cảm xúc mà model không thực sự hỗ trợ.
- Không treo giao diện; hủy tác vụ hoạt động; lịch sử ghi đúng tệp.
- RAM không tăng vô hạn qua nhiều lượt; trên máy RAM 8 GB phải ưu tiên CPU, xử lý tuần tự và văn bản chia đoạn.
- Bản `.exe` chạy được trên máy sạch, không cần cài Python/Node.

## Trạng thái trung thực của bước 22
Đã bổ sung bộ chẩn đoán và quy trình nghiệm thu Windows vào source. Môi trường xây dựng hiện tại không phải máy Windows 11 mục tiêu, do đó chưa thể chạy model thật, đo RAM/thời gian thực tế, nghe WAV/MP3 hoặc xác nhận bản `.exe`. Không coi bước 22 là nghiệm thu phần cứng hoàn tất.
