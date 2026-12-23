# BƯỚC 31 – Chuẩn hóa định danh và quy trình đóng gói Windows

## Thay đổi
- Đồng bộ tên thư mục phát hành và executable Windows thành `NGOI-SAO-XANH-VOICE-STUDIO`.
- Đồng bộ Inno Setup: tên executable, thư mục đầu vào và tên file cài đặt.
- Đồng bộ workflow GitHub Actions Windows với tên artifact mới.
- Đồng bộ tiện ích chẩn đoán để tìm đúng executable mới.
- Giữ nguyên tên package Python `vieneu` và thông tin NOTICE/giấy phép của engine gốc; không đổi nhận dạng tác giả upstream.

## Kiểm tra đã thực hiện trong môi trường hiện tại
- Rà soát và xác nhận không còn chuỗi `CIT-Voice-Studio` trong 5 tệp cấu hình đóng gói Windows đã chỉnh.
- Kiểm tra sự nhất quán giữa `--name` của PyInstaller, đường dẫn output, Inno Setup và workflow Windows.
- Kiểm tra cú pháp YAML bằng PyYAML nếu thư viện có sẵn; kiểm tra cấu trúc batch/iss theo đối chiếu tĩnh.

## Giới hạn
- Không thể chạy `.bat`, PyInstaller Windows hoặc Inno Setup trong môi trường Linux hiện tại.
- Chưa tạo được `.exe` hoặc Setup.exe; cần Windows runner hoặc máy Windows.
- Chưa xác nhận chạy model VieNeu thật hay xuất MP3/WAV bằng model.
