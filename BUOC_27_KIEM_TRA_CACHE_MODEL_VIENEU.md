# BƯỚC 27 – Kiểm tra và tái sử dụng model VieNeu hiện có

## Mục tiêu
Tránh tải lại model ONNX VieNeu-TTS v3 Turbo và MOSS codec đã có trên máy người dùng; cung cấp công cụ kiểm tra trước khi chạy ứng dụng.

## Đã thực hiện
- Thêm `scripts/kiem_tra_model_vieneu.py` để tìm cache theo `HF_HOME`, cache trong dự án, cache Hugging Face mặc định và thư mục BACKUP đã thống nhất.
- Kiểm tra các tệp ONNX INT8, dữ liệu đi kèm, cấu hình, tokenizer, denoiser, speaker encoder và MOSS codec.
- Thêm `packaging/windows/kiem-tra-model-vieneu.bat` để người dùng Windows chạy kiểm tra bằng một thao tác khi cần.
- Công cụ chỉ đọc cache, không xóa, di chuyển hoặc tự tải lại model.
- Báo rõ đây là kiểm tra sự hiện diện của tệp, không khẳng định model đã nạp hoặc sinh âm thanh thành công.

## Kiểm thử đã chạy trong môi trường phát triển
- `python -m compileall -q apps scripts tests`: PASS.
- `pytest tests/test_vieneu_cache_diagnostic.py tests/test_runtime_paths_hf_cache.py tests/test_model_catalog.py tests/test_model_downloader.py tests/test_onnx_startup_cache.py`: **71 passed**.

## Chưa thể xác nhận
- Không có cache model thật của máy Windows trong môi trường hiện tại để xác minh đầy đủ từng tệp.
- Chưa nạp VieNeu ONNX trên Windows, chưa tổng hợp giọng nói thật, chưa nghe thử và chưa xác minh MP3/WAV.
- Chưa build frontend hoặc `.exe`; chưa có repository GitHub để chạy CI.

## Cách dùng trên Windows (khi cần kiểm tra)
Chạy `packaging\windows\kiem-tra-model-vieneu.bat` trong thư mục dự án. Kết quả `[DA CO DU MODEL]` chỉ xác nhận file model và codec đủ theo danh mục, không phải kiểm thử suy luận.
