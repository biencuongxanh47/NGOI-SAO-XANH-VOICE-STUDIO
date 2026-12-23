# BƯỚC 33 – RÀ SOÁT CỬA PHÁT HÀNH WINDOWS

## Phạm vi đã thực hiện
- Bổ sung `scripts/release_preflight.py` để kiểm tra trước khi phát hành.
- Kiểm tra sự hiện diện của lockfile Python/npm, script build desktop, script Inno Setup, icon, splash generator, entry point backend/desktop, công cụ chẩn đoán và hồ sơ giấy phép.
- Kiểm tra tĩnh workflow Windows có các lệnh cài dependency, build frontend, build desktop, tạo installer và publish GitHub Release.

## Kết quả thực tế
- Static preflight: **PASS**, tất cả 20 mục kiểm tra trong lần chạy này đều đạt.
- Python syntax compile cho script preflight: đạt.
- Đã tạo ZIP source BƯỚC 33 và kiểm tra tính toàn vẹn ZIP.

## Giới hạn không được đánh đồng
Bước này KHÔNG chứng minh:
- GitHub Actions đã chạy thành công (chưa có repository người dùng để chạy).
- PyInstaller/Inno Setup đã tạo được `.exe`/Setup.exe trên Windows.
- VieNeu ONNX đã được nạp và suy luận thành công trên máy người dùng.
- Đã nghe kiểm tra chất lượng WAV/MP3 sinh từ model thật.

## Cách dùng trên Windows (khi cần)
Mở CMD tại thư mục source và chạy:

```bat
.venv\Scripts\python.exe scripts\release_preflight.py
```

Nếu báo `STATIC PREFLIGHT PASS`, chỉ có nghĩa là các file/cấu hình phát hành cơ bản có mặt. Muốn phát hành chính thức vẫn phải chạy build Windows và kiểm thử model thật.
