<div align="center">

# ⭐ NGÔI SAO XANH VOICE STUDIO

### Phòng thu giọng nói trí tuệ nhân tạo trên máy tính

Ứng dụng chuyển văn bản thành giọng nói, định hướng phục vụ biên tập bản tin, thuyết minh và nội dung tuyên truyền bằng tiếng Việt.

**Ưu tiên xử lý tại máy · Hỗ trợ xuất tệp âm thanh · Có thể sử dụng mô hình chạy CPU**

</div>

---

## Trạng thái dự án

Đây là mã nguồn đang trong quá trình hoàn thiện và kiểm thử. Không tải mô hình AI hoặc tệp âm thanh cá nhân lên kho mã nguồn.

- Mã nguồn ứng dụng: Python, FastAPI, PyWebView và giao diện React/Vite.
- Mô hình giọng nói: VieNeu-TTS và các mô hình được ứng dụng hỗ trợ; mô hình được tải/cấu hình riêng, không đóng gói trong Git.
- Nền tảng ưu tiên: Windows 11, máy tính không có GPU NVIDIA.
- Đầu ra âm thanh: kiểm tra định dạng được hỗ trợ trong giao diện ứng dụng hiện hành.

> Lưu ý: workflow kiểm tra mã nguồn không đồng nghĩa với việc đã tạo được bộ cài .exe hoặc kiểm thử suy luận giọng nói trên máy Windows thực tế. Bản phát hành chỉ được công bố sau khi các bước đó được xác nhận.

## Cấu trúc chính

- `apps/`: backend, xử lý TTS và trình khởi chạy desktop.
- `src/`: thư viện VieNeu-TTS.
- `app-desktop/cit-voice-app/`: giao diện desktop React/Vite.
- `packaging/windows/`: công cụ kiểm tra và chẩn đoán Windows.
- `.github/workflows/`: quy trình kiểm tra tự động.

## Phát triển

Yêu cầu Python 3.11+, Node.js 24+ và uv.

### Backend Python

```powershell
uv sync --extra desktop --group dev
python -m compileall -q apps src scripts tests
pytest
```

### Giao diện

```powershell
cd app-desktop/cit-voice-app
npm ci
npm test
npm run typecheck
npm run build
```

### Chạy ứng dụng

Tham khảo hướng dẫn và các tệp `.bat` trong thư mục gốc và `packaging/windows/`. Đường dẫn chạy có thể khác nhau theo bản source và môi trường cài đặt.

## Quyền riêng tư và dữ liệu

- Không commit `.env`, khóa API, dữ liệu cá nhân, bản ghi âm, tệp MP3/WAV đầu ra, thư mục cache mô hình hoặc môi trường ảo.
- Không đưa các tệp trọng số mô hình lớn (ONNX, Safetensors, PyTorch) vào repository.
- Người dùng tự tải mô hình từ nguồn phát hành chính thức và cần đọc điều khoản sử dụng của từng mô hình/giọng.

## Nguồn gốc và ghi nhận

Dự án kế thừa và điều chỉnh mã nguồn từ **CIT Voice Studio** và hệ sinh thái **VieNeu-TTS**. Các thông báo bản quyền, giấy phép và ghi nhận tác giả gốc được giữ trong các tệp `LICENSE`, `NOTICE` và tài liệu nguồn tương ứng. Việc đổi tên giao diện không làm thay đổi quyền tác giả hoặc giấy phép của thành phần nguồn.

- Nguồn CIT Voice Studio: https://github.com/Cuongyd196/cit-voice-studio
- Nguồn VieNeu-TTS: https://github.com/pnnbao97/VieNeu-TTS

## Giấy phép

Xem `LICENSE` và `NOTICE`. Các mô hình AI và tài nguyên giọng nói có thể có giấy phép riêng, độc lập với giấy phép mã nguồn ứng dụng.
