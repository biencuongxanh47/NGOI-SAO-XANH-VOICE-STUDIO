# BƯỚC 30 – Kiểm thử tích hợp các chức năng lõi

## Phạm vi
Bổ sung tiện ích Windows `packaging/windows/kiem-thu-chuc-nang-cot-loi.bat` để chạy có chọn lọc bốn nhóm kiểm thử hiện có:
- Kiểm tra cấu trúc WAV/MP3 (`test_audio_file_audit.py`).
- Lưu trữ/lịch sử tác vụ (`test_history_store.py`).
- Tách văn bản dài (`test_long_text_splitter.py`).
- Sinh lời đọc có nhịp nghỉ (`test_prosody_tts.py`).

Script ưu tiên Python trong `.venv`, ghi kết quả vào `logs/kiem-thu-chuc-nang-cot-loi.log` và trả mã thoát để dễ xác định đạt/không đạt.

## Kết quả đã chạy trong môi trường hiện tại
Lệnh:
`python -m pytest tests/test_audio_file_audit.py tests/test_history_store.py tests/test_long_text_splitter.py tests/test_prosody_tts.py -q`

Kết quả: **34 passed**.

## Giới hạn cần nói rõ
- Đây là kiểm thử tự động trên môi trường phát triển hiện tại; không phải chạy trên máy Windows của người dùng.
- Chưa nạp model VieNeu thật và chưa tạo/ nghe thử file âm thanh bằng model thật.
- Chưa xác nhận encoder MP3, build frontend hoặc đóng gói `.exe` trên Windows.
- Chưa chạy toàn bộ test suite; một số test phụ thuộc `sea_g2p` chưa có trong môi trường.

## Cách chạy trên Windows
Chạy `packaging\\windows\\kiem-thu-chuc-nang-cot-loi.bat`. Không cần tải lại model. Script không xóa hoặc di chuyển dữ liệu/model hiện có.
