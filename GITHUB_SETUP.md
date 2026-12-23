# Đưa NGÔI SAO XANH VOICE STUDIO lên GitHub

## Trạng thái

Đây là bộ mã nguồn đã chuẩn bị cho repository riêng `ngoi-sao-xanh-voice-studio`. Chưa có repository từ xa và chưa có commit/push nào được thực hiện.

## Quy tắc repository

- Khuyến nghị đặt repository ở chế độ **Private** trong giai đoạn phát triển.
- Không đưa model ONNX, cache Hugging Face, `.venv`, `gpu_venv`, `node_modules`, `dist`, file âm thanh đầu ra, nhật ký hoặc dữ liệu cá nhân lên GitHub.
- Giữ `LICENSE`, `NOTICE`, `THIRD-PARTY-NOTICES.md` và thông tin ghi công mã nguồn nền tảng VieNeu/CIT theo giấy phép tương ứng.
- Model được cài/tải riêng trên máy người dùng; GitHub chỉ lưu mã nguồn và quy trình build.

## Tạo repository lần đầu

1. Tạo repository GitHub tên `ngoi-sao-xanh-voice-studio` (Private).
2. Không khởi tạo README, `.gitignore` hoặc License trên GitHub vì các tệp này đã có trong source.
3. Tải và giải nén ZIP source; mở Terminal tại thư mục chứa `README.md`.
4. Chạy các lệnh sau để đưa source lên nhánh `main`:

```powershell
git init -b main
git add .
git status --short
git commit -m "Initial source: NGÔI SAO XANH VOICE STUDIO"
git remote add origin https://github.com/<TEN_TAI_KHOAN>/ngoi-sao-xanh-voice-studio.git
git push -u origin main
```

Kiểm tra `git status` trước commit để chắc chắn không có model, cache, âm thanh cá nhân hoặc khóa API.

## Kiểm thử và phát hành

- Workflow `CI` chạy kiểm thử Python và kiểm tra/build frontend khi push hoặc tạo pull request.
- Workflow `Windows desktop release` build ứng dụng trên Windows runner, tạo bộ cài Inno Setup (đúng định dạng bộ tự cập nhật kiểm tra) và thêm gói portable ZIP.
- Khi muốn tạo bản phát hành, tạo tag phiên bản, ví dụ:

```powershell
git tag v1.1.1
git push origin v1.1.1
```

Workflow sẽ build bộ cài Windows và gói portable ZIP, sau đó đính kèm cả hai vào GitHub Release. Tag phải trùng phiên bản ứng dụng trong `apps/app_version.py` và `scripts/installer.iss` (hiện là `v1.1.1`). Không coi build CI là xác nhận chất lượng giọng đọc: vẫn cần kiểm thử model thật và nghe file MP3/WAV trên máy Windows trước khi công bố bản ổn định.

## Giới hạn hiện tại

Mã nền hiện vẫn giữ tên executable và một số chuỗi giao diện CIT Voice Studio; đây là phần tái thương hiệu còn phải xử lý. Workflow ghi repository phát hành thực tế từ `GITHUB_REPOSITORY` vào cấu hình lúc build, vì vậy source chưa cấu hình sẽ không tự kiểm tra nhầm repository upstream. Chưa tạo tag phát hành ổn định cho tới khi chạy thành công CI và kiểm thử model thật trên Windows.
