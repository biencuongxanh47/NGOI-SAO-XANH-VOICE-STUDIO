# BƯỚC 25 – Tái thương hiệu giao diện và gia cố cập nhật an toàn

Ngày thực hiện: 23/12/2026

## Đã thực hiện
- Đổi tên hiển thị trên màn hình khởi động, hộp thoại cập nhật và phần tùy chỉnh không gian làm việc thành NGÔI SAO XANH VOICE STUDIO.
- Đồng bộ tên sản phẩm hiển thị trong metadata của bộ cài Inno Setup và tiêu đề script đóng gói.
- Giữ nguyên executable, thư mục nội bộ và tên file installer kế thừa CIT ở giai đoạn này để không phá vỡ hợp đồng đặt tên mà cơ chế cập nhật hiện tại đang dùng. Đây là tương thích kỹ thuật, không phải tên thương hiệu hiển thị.
- Phát hiện và sửa lỗi bảo mật trong chọn bộ cài cập nhật: khi repository phát hành chưa cấu hình, tiền tố URL rỗng trước đây khiến `startswith("")` chấp nhận cả URL từ domain không tin cậy. Nay không nhận asset nếu chưa có repository; khi đã cấu hình, URL phải thuộc đúng đường dẫn Releases của repository đó.
- Bổ sung kiểm thử hồi quy cho trường hợp chưa cấu hình repository và cập nhật test để giả lập Windows flags khi chạy trên Linux.

## Kiểm thử
- 79/79 test trong 4 nhóm: app update, app updater, desktop startup, desktop window fit: PASS.
- Python compileall: PASS.
- JSON localization parse: PASS.

## Chưa được xác nhận
- Frontend build chưa chạy do chưa có `node_modules` và môi trường này không có cài đặt npm dependencies.
- Chưa chạy GitHub Actions, vì repository riêng chưa được tạo.
- Chưa build `.exe`/Inno Setup trên Windows.
- Chưa chạy model VieNeu thật và chưa tạo/nghe thử MP3/WAV trên máy Windows.
- Logo/icon thương hiệu chính thức chưa thay thế trong bộ icon binary; cần chốt đúng artwork thương hiệu đã chọn và xuất đủ PNG/ICO/ICNS trước phát hành.

## Ghi chú license
- Giữ nguyên NOTICE, LICENSE và attribution của dự án nguồn CIT cùng các thư viện/model bên thứ ba. Tái thương hiệu sản phẩm không đồng nghĩa xóa ghi nhận tác giả hoặc thay đổi license upstream.
