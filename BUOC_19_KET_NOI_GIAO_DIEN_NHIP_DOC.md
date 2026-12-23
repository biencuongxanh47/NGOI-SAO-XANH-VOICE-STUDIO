# BƯỚC 19 – Kết nối giao diện với luồng tạo giọng đọc

## Kết quả rà soát và tích hợp

- Giao diện `TtsStudio.tsx` gọi `generateToHistory()` trong `features/tts/api.ts`.
- `generateToHistory()` gửi văn bản, voice_id, tốc độ, nhiệt độ, phụ đề và seed tới `POST /api/tts/generate-to-history`.
- Backend `apps/web_stream.py` xử lý endpoint này qua `_generate_to_history()`.
- Nhánh tạo thông thường (không bật sửa từng câu/phụ đề) gọi `_synthesize_prosody_to_file()`, ghi WAV tuần tự ra file, áp dụng từ điển, tốc độ, ngắt nghỉ và cơ chế hủy khi client ngắt kết nối.
- Kết quả được lưu vào lịch sử; giao diện nhận metadata để phát/tải qua URL lịch sử, tránh chuyển toàn bộ audio dài qua bộ nhớ trình duyệt.

## Kiểm thử đã chạy

Lệnh:

`python -m pytest -q tests/test_prosody_tts.py tests/test_long_text_tts.py tests_step16_prosody.py`

Kết quả: **11 passed**.

## Giới hạn chưa xác nhận

- Đây là kiểm thử các module nhịp đọc và xử lý văn bản với test suite hiện có; chưa phải kiểm thử giao diện end-to-end trên Windows.
- Chưa chạy model VieNeu thật trên máy Ryzen 5 / RAM 8 GB của người dùng.
- Chưa xác nhận build frontend trong môi trường Windows đích.
- Khi bật phụ đề hoặc sửa từng câu, backend chuyển sang nhánh `_synthesize_with_cues_to_file`; cần kiểm thử riêng để xác nhận đồng nhất nhịp đọc trong các chế độ đó.

Không tuyên bố bước này đã chứng minh được âm thanh thật trên máy người dùng.
