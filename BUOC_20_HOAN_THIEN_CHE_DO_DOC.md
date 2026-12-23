# BƯỚC 20 – Hoàn thiện các chế độ đọc

## Đã tích hợp

- Giao diện gửi lựa chọn `news`, `inspiring` hoặc `standard` cùng yêu cầu tạo giọng đọc.
- Backend kiểm tra profile hợp lệ và tạo cấu hình nhịp đọc riêng cho từng chế độ.
- Thời sự nghiêm túc: nhịp bình tĩnh, khoảng nghỉ dấu phẩy 120 ms, chấm phẩy 220 ms, kết câu 340 ms, hết đoạn 620 ms; tốc độ mặc định giao diện 0,94x.
- Tuyên truyền truyền cảm: nhịp nhấn nhá hơn, khoảng nghỉ 180/280/420/700 ms; tốc độ mặc định giao diện 0,98x.
- Tiêu chuẩn: nhịp gọn hơn, khoảng nghỉ 100/160/220/360 ms; tốc độ mặc định 1,0x.
- Tốc độ vẫn có thể được người dùng điều chỉnh thủ công ở giao diện.
- Giữ xử lý thẻ nghỉ thủ công `[nghỉ Ns]`, từ điển phát âm, chia đơn vị dài, ghi tuần tự ra WAV và hủy tác vụ.
- Không giả lập thay đổi cao độ/cảm xúc mà model TTS chưa hỗ trợ. Tính truyền cảm thực tế còn phụ thuộc model và giọng được chọn.

## Kiểm thử

- Python compile: đạt.
- Bộ kiểm thử prosody/long text và profile: 15/15 đạt.
- Chưa build frontend: môi trường đóng gói hiện tại không có `node_modules`.
- Chưa chạy model VieNeu thật trên máy Windows đích; chưa xác nhận chất lượng giọng thực tế.

## Phạm vi cần kiểm thử tiếp

Profile nhịp đọc được áp dụng ở luồng tạo thông thường. Luồng bật phụ đề hoặc sửa từng câu vẫn giữ pipeline cue/segment cũ để không làm sai mốc thời gian và khả năng thay câu; profile khoảng nghỉ chưa được đồng bộ vào hai chế độ đặc biệt này.
