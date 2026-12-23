# BƯỚC 28 – Bổ sung kiểm thử sinh âm thanh VieNeu thực tế

## Đã thực hiện
- Thêm `scripts/kiem_thu_sinh_am_vieneu.py`: tự tìm cache VieNeu/MOSS đã có, nạp backend ONNX CPU INT8, sinh một câu tiếng Việt và lưu WAV.
- Thêm `packaging/windows/kiem-thu-sinh-am-vieneu.bat` để chạy kiểm thử bằng một thao tác trên Windows.
- Công cụ không tải lại, di chuyển hoặc xóa model. Nếu thiếu model hoặc thư viện, báo lỗi cụ thể và dừng.
- Mặc định giới hạn luồng CPU tối đa 4 để phù hợp máy RAM 8 GB/CPU 6 nhân; người dùng vẫn có thể nghe WAV để đánh giá.

## Phạm vi kiểm chứng trong môi trường phát triển
- Kiểm tra cú pháp script và chạy unit test giả lập engine để xác nhận luồng điều phối, chọn giọng, ghi WAV và đóng engine.
- Unit test giả lập KHÔNG phải kết quả chạy model ONNX thật.

## Chưa thể xác nhận
- Không có bản cache model Windows người dùng được gắn trực tiếp trong môi trường phát triển hiện tại.
- Chưa nạp được model thật, chưa nghe WAV, chưa xác minh MP3, chưa build giao diện hoặc `.exe`.
- Bước này chuẩn bị công cụ một lần chạy để xác minh trên máy Windows khi cần; không yêu cầu tải lại model.

## Chạy trên Windows khi cần
Mở `packaging\\windows\\kiem-thu-sinh-am-vieneu.bat`. Nếu thành công, file nằm tại `outputs\\kiem-thu-vieneu.wav`.
