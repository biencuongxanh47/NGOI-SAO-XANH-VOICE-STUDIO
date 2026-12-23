# BƯỚC 36 – Đồng bộ metadata frontend và chẩn đoán dependency

## Đã thực hiện
- Đồng bộ `name` ở hai vị trí trong `package-lock.json` với `package.json` (`ngoi-sao-xanh-voice-studio`). Trước đó lockfile vẫn mang tên `cit-voice-app`.
- Bổ sung `packaging/windows/kiem-tra-phu-thuoc.ps1` để kiểm tra Python, uv, Node/npm, môi trường ảo, các type package frontend và các module Python phục vụ VieNeu/desktop.
- Công cụ chỉ chẩn đoán; không tự cài package, không tải model, không sửa/xóa BACKUP.

## Kiểm tra thực tế trong môi trường hiện tại
- Đồng bộ metadata JSON: đạt.
- Chạy `npm run build`: bị chặn ở TypeScript vì `node_modules/@types/node`, `@types/react`, `@types/react-dom` hiện không có tệp định nghĩa `index.d.ts` hợp lệ. Không ghi nhận build thành công.
- Python hiện tại có `fastapi`, `uvicorn`, `soundfile`, `numpy`, `huggingface_hub`, `soxr`, `pytest`; thiếu `onnxruntime`, `sea_g2p`, `webview`, `tokenizers`, `kaldi_native_fbank`.
- Do thiếu các dependency runtime trên, không thể xác nhận nạp VieNeu ONNX hoặc sinh âm thanh thật trong môi trường này.

## Cách sử dụng trên Windows
Chạy `packaging\windows\kiem-tra-phu-thuoc.bat` hoặc mở PowerShell tại thư mục dự án và chạy:
`powershell -ExecutionPolicy Bypass -File .\packaging\windows\kiem-tra-phu-thuoc.ps1`

## Kết luận
BƯỚC 36 hoàn thành ở mức sửa metadata và cung cấp chẩn đoán có thể tái lập. Frontend build, chạy model thật và đóng gói EXE vẫn chưa đạt/được xác nhận. Không được coi đây là bản phát hành.
