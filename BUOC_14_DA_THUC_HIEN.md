# Bước 14 – Chế độ đọc bản tin

Đã thêm `apps/news_reading_profiles.py` với ba preset:
- Thời sự nghiêm túc
- Tuyên truyền truyền cảm
- Tiêu chuẩn

Mỗi preset cung cấp tốc độ và khoảng nghỉ để truyền vào pipeline tổng hợp. Có hàm chuẩn hóa khoảng trắng/dấu câu nhưng không tự ý thay đổi số liệu, ngày tháng hoặc nội dung.

**Giới hạn cần nói rõ:** preset “Tuyên truyền truyền cảm” hiện chỉ điều chỉnh nhịp độ và khoảng nghỉ. Chưa thể cam kết điều khiển cảm xúc/cao độ nếu engine/model đang dùng không cung cấp tham số tương ứng. Bước này chưa tuyên bố đã tích hợp vào giao diện hoặc kiểm thử giọng đọc thật trên Windows.
