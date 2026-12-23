# BƯỚC 28 – Công cụ kiểm thử sinh âm thanh VieNeu trên máy Windows

## Đã bổ sung
- `scripts/kiem_thu_sinh_am_vieneu.py`: tự tìm cache VieNeu-TTS v3 Turbo và MOSS codec đã có; dùng backend ONNX CPU, INT8; sinh câu tiếng Việt mẫu; ghi WAV.
- `packaging/windows/kiem-thu-sinh-am-vieneu.bat`: chạy công cụ bằng một thao tác trên Windows.
- Giới hạn luồng CPU tối đa 4 cho smoke test, phù hợp cấu hình máy đích đã nêu.
- Không tải lại, di chuyển hoặc xóa model. Nếu thiếu thành phần hoặc thư viện, công cụ báo lỗi và dừng.

## Kiểm tra trong môi trường phát triển
- `python -m compileall -q apps src scripts tests`: đạt.
- Bộ kiểm thử liên quan: **72 passed**.
- Có 1 cảnh báo Hugging Face về symlink trên hệ thống kiểm thử; không làm thất bại test.

## Giới hạn quan trọng
Các test trên xác nhận cú pháp, cache discovery, và luồng điều phối qua engine giả lập. Môi trường phát triển không chứa cache model của máy Windows, vì vậy **chưa xác nhận nạp ONNX thật, chưa sinh WAV thật, chưa nghe chất lượng giọng, chưa kiểm thử MP3, chưa build `.exe`**. Không được hiểu 72 test là model thật đã chạy.

## Cách chạy khi cần trên máy Windows
Mở `packaging\\windows\\kiem-thu-sinh-am-vieneu.bat` trong thư mục dự án. Nếu model và thư viện đã sẵn sàng, WAV được lưu tại `outputs\\kiem-thu-vieneu.wav`. Giữ nguyên thư mục BACKUP và cache model cũ.
