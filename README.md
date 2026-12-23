# NGÔI SAO XANH VOICE STUDIO

Ứng dụng desktop chuyển văn bản tiếng Việt thành giọng nói, định hướng chạy cục bộ trên Windows bằng VieNeu-TTS v3 Turbo (ONNX/CPU).

## Trạng thái

Kho mã nguồn đang được khởi tạo. Chưa có bản phát hành Windows (.exe). Chỉ công bố bản cài đặt sau khi CI, kiểm thử model thật và kiểm thử cài đặt trên Windows đạt yêu cầu.

## Nguyên tắc dự án

- Không đưa model ONNX, cache Hugging Face, file âm thanh người dùng, khóa API hoặc dữ liệu cá nhân vào Git.
- Giữ nguyên LICENSE, NOTICE và ghi nhận bản quyền của mã nguồn nền tảng CIT Voice Studio cùng các thư viện/model bên thứ ba.
- Không xem giấy phép mã nguồn là giấy phép bao phủ các model giọng nói.
- Không tạo GitHub Release trước khi kiểm thử thực tế đạt.

## Mục tiêu

- Ứng dụng desktop Windows.
- Tổng hợp tiếng Việt bằng CPU, không yêu cầu GPU NVIDIA.
- Xuất WAV/MP3.
- Hỗ trợ văn bản dài, chia đoạn và lưu lịch sử tác vụ.

