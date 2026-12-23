# BƯỚC 8 – Hoàn thiện danh mục giọng đọc

## Nội dung
- Rà soát thành phần `VoiceSelector` hiện có: danh sách giọng, phân nhóm/lọc, chọn giọng, nghe thử, trạng thái đang tải/đang phát và quản lý giọng nhân bản.
- Giữ nguyên API nghe thử và cơ chế khóa phát đồng thời để tránh chồng âm thanh.
- Chuẩn hóa metadata gói frontend sang tên `ngoi-sao-xanh-voice-studio` và mô tả sản phẩm riêng.

## Trạng thái kiểm chứng
- Đã kiểm tra cấu trúc JSON của `package.json`.
- Chưa chạy được build frontend trong môi trường đóng gói này vì thư mục `node_modules` không có sẵn; không tuyên bố build hoặc chạy TTS thành công.
- Chức năng nghe thử giọng phụ thuộc backend/model đã cài và cần xác nhận trên máy Windows đích.

## Bước tiếp theo
Tích hợp kiểm thử end-to-end giữa chọn giọng, nghe thử, tạo âm thanh và lưu MP3/WAV; sau đó mới đóng gói bộ cài Windows.
