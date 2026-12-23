# BƯỚC 37 – Sửa quy trình tự phục hồi frontend và đồng bộ runtime Windows

## Mục tiêu
Khắc phục một lỗi logic đã xác định ở launcher: trước đây chỉ cần thư mục `node_modules` tồn tại là bỏ qua `npm ci`. Trường hợp thư mục có nhưng thiếu TypeScript/Vite hoặc package bị hỏng sẽ làm build thất bại lặp lại.

## Thay đổi
1. `run_desktop_app.bat` kiểm tra đồng thời `dist/index.html`, `node_modules/.bin/tsc.cmd` và `node_modules/.bin/vite.cmd`.
2. Nếu frontend chưa đủ điều kiện, launcher chạy `npm ci --no-audit --no-fund` theo `package-lock.json`, sau đó build lại.
3. Nếu thiếu `package-lock.json`, launcher dừng an toàn thay vì cài dependency không khóa phiên bản.
4. Nếu Python ở project và BACKUP đều không đáp ứng import runtime, launcher đồng bộ `.venv` bằng `uv sync --frozen --group desktop` và kiểm tra import sau cài đặt.
5. Nếu thiếu `uv.lock`, launcher dừng với thông báo rõ ràng; không tự xóa hay ghi đè môi trường BACKUP.
6. Công cụ chẩn đoán bổ sung kiểm tra CLI TypeScript, Vite và `dist/index.html`, không chỉ kiểm tra sự tồn tại của `node_modules`.

## Kiểm tra đã thực hiện trong môi trường làm việc
- Đã kiểm tra nội dung `pyproject.toml`: nhóm dependency `desktop` tồn tại và gồm `pywebview>=5.0`; dependency runtime VieNeu/ONNX nằm trong nhóm mặc định.
- Đã kiểm tra `package.json` và `package-lock.json` có cấu trúc JSON hợp lệ.
- Đã kiểm tra cú pháp/điều kiện bằng các phép rà soát tĩnh của launcher và PowerShell script.
- Đã kiểm tra ZIP sau khi đóng gói.

## Giới hạn chưa được xác nhận
- Không thể thực thi `.bat`/PowerShell trên Windows từ môi trường Linux hiện tại.
- Chưa cài dependency qua mạng trong phiên này.
- Chưa chạy build React, chưa khởi chạy desktop, chưa nạp model VieNeu thật, chưa tạo WAV/MP3 và chưa tạo EXE.

## Cách dùng
Giải nén source vào thư mục dự án mới (không đè lên BACKUP), sau đó chạy `run_desktop_app.bat`. Launcher sẽ tự kiểm tra frontend và Python, chỉ đồng bộ theo lockfile khi môi trường hiện có không dùng được.

**Kết luận:** BƯỚC 37 hoàn thành ở mức sửa logic bootstrap và chẩn đoán. Đây chưa phải bản phát hành và không được xem là bằng chứng model đã sinh giọng thành công.
