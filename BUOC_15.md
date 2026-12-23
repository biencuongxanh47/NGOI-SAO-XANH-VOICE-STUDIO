# Bước 15 – Tích hợp chế độ đọc vào giao diện

## Đã thực hiện
- Thêm bộ chọn chế độ đọc vào vùng soạn thảo chính: Thời sự nghiêm túc, Tuyên truyền truyền cảm, Tiêu chuẩn.
- Khi đổi chế độ, ứng dụng đặt tốc độ tương ứng (0,94x; 0,98x; 1,00x).
- Tốc độ đang được truyền vào hàm `generateToHistory` hiện hữu, vì vậy được gửi theo payload tới API tổng hợp âm thanh hiện tại.
- Khóa bộ chọn trong lúc đang tạo âm thanh.
- Có chú thích rõ: preset không giả lập cảm xúc; sắc thái thực tế phụ thuộc giọng và model.

## Giới hạn cần nói rõ
- `pause_ms` của preset chưa được áp dụng vào bộ máy TTS; API hiện tại không hỗ trợ khoảng nghỉ qua tham số `silence_duration` (được ghi rõ là tham số tương thích cũ, không có tác dụng). Không tự nhận đã tích hợp khoảng nghỉ.
- Chưa chạy được frontend build trong môi trường tạo gói vì ZIP nguồn không kèm `node_modules`. Cần build/kiểm thử Windows sau khi cài dependencies.
- Chưa kiểm thử phát âm thực tế trên model VieNeu.
