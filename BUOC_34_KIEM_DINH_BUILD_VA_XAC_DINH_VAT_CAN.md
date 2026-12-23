# BƯỚC 34 – KIỂM ĐỊNH BUILD VÀ XÁC ĐỊNH VẬT CẢN PHÁT HÀNH

Ngày kiểm tra: 23/12/2026

## 1. Các kiểm tra đã chạy trong môi trường hiện tại

| Hạng mục | Kết quả | Ý nghĩa |
|---|---|---|
| Release preflight | PASS | 14 tệp bắt buộc và 6 dấu hiệu cấu hình workflow hiện diện |
| Biên dịch cú pháp Python | PASS | 178 tệp Python được biên dịch, không phát hiện lỗi cú pháp |
| Thu thập pytest | BLOCKED | Dừng ở `tests/test_bambu.py` do thiếu dependency `sea_g2p` trong môi trường thực thi hiện tại |
| Frontend npm ci | BLOCKED | Lệnh cài dependency không hoàn tất trong thời gian chờ; chưa có `node_modules` |
| Windows PyInstaller/Inno Setup | NOT RUN | Môi trường hiện tại không phải Windows; không thể xác nhận EXE/installer |
| VieNeu ONNX inference và tạo WAV/MP3 | NOT RUN | Không có model cache của máy người dùng trong runtime này; không thể xác nhận sinh âm thanh thật |

## 2. Kết quả cụ thể

- `python scripts/release_preflight.py`: `STATIC PREFLIGHT PASS`, exit code 0.
- Python syntax: 178 tệp được kiểm tra, 0 lỗi.
- `python -m pytest -q --disable-warnings --maxfail=1`: lỗi thu thập vì `ModuleNotFoundError: No module named 'sea_g2p'`.
- `npm ci --ignore-scripts --no-audit --no-fund`: không hoàn tất trong giới hạn 120 giây; không được tính là build frontend thành công.

## 3. Kết luận trung thực

Bước 34 hoàn thành phần kiểm định tĩnh và lập danh sách vật cản. Chưa đủ điều kiện gọi là bản phát hành. Không có bằng chứng rằng model VieNeu đã nạp được, âm thanh đã sinh, frontend đã build hoặc EXE đã đóng gói thành công.

## 4. Điều kiện cần trước khi phát hành

1. Cài đủ dependency Python từ `uv.lock`, đặc biệt `sea-g2p`, trong môi trường Windows/Python 3.11 dự kiến.
2. Cài frontend bằng `npm ci` và build bằng `npm run build`.
3. Chạy model VieNeu-TTS-v3-Turbo ONNX trên CPU; tạo WAV thử, nghe kiểm tra và chuyển MP3.
4. Chạy bộ test đầy đủ.
5. Build PyInstaller và Inno Setup trên Windows; cài thử trên máy sạch.
6. Sau khi có kết quả đạt, mới tạo GitHub Release và phát hành.

## 5. Lưu ý an toàn

Không xóa thư mục BACKUP, không xóa Hugging Face cache, không tải lại model khi chưa xác định thiếu thành phần. Bản ZIP bước này là source kèm báo cáo kiểm định, không phải bộ cài.
