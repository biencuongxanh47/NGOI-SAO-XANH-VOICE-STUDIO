# Bước 9 – Xuất âm thanh văn bản dài

- Thêm `apps/long_text_export.py`: điều phối chia văn bản, gọi engine tuần tự, ghép âm thanh và xuất tệp.
- Hỗ trợ WAV trực tiếp bằng SoundFile.
- Hỗ trợ MP3 qua FFmpeg nếu FFmpeg có trong PATH; nếu thiếu, báo lỗi rõ ràng và không giả vờ đã xuất MP3.
- Có callback tiến độ và callback hủy tác vụ.
- Kiểm thử với engine giả lập, không tải model và không chứng minh thay cho kiểm thử TTS thật.

Kiểm thử: `python -m unittest tests.test_long_text_export -v` (2 bài đạt).
