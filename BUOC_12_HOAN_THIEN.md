# Bước 12 – Thư viện giọng đọc

Đã bổ sung vào VoiceSelector:
- Tìm kiếm giọng theo tên, mô tả hoặc ID.
- Lọc riêng danh sách giọng yêu thích.
- Đánh dấu/bỏ đánh dấu yêu thích bằng biểu tượng sao.
- Danh sách yêu thích được lưu cục bộ trong trình duyệt desktop bằng khóa `ngoi_sao_xanh_favorite_voices`.
- Giữ bộ lọc Nam/Nữ/Của tôi và cơ chế chọn/nghe thử hiện có.

Cài đặt giọng mở sẵn đã có component `DefaultVoicePicker` trong mã nguồn nền; bước này giữ nguyên cơ chế đó.

## Kiểm chứng
- Đã kiểm tra thay đổi mã nguồn và cấu trúc TypeScript bằng rà soát tĩnh.
- Chưa chạy `npm run typecheck`/build trong môi trường hiện tại do gói `node_modules` không có trong bản nguồn đã giải nén.
- Chưa kiểm thử tương tác trên Windows thực tế.
