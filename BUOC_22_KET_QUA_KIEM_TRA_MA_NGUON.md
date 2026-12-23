# Kết quả kiểm tra mã nguồn – Bước 22

- `python -m compileall -q apps tests`: đạt.
- Bộ test chọn lọc: 57 đạt; 2 test phát âm không thể chạy do môi trường hiện tại thiếu `sea_g2p` (dependency được khai báo trong `pyproject.toml`). Đây là test bị chặn bởi dependency, không kết luận chức năng phát âm đạt.
- Kiểm thử Windows/PowerShell, nạp VieNeu thật, tạo và nghe WAV/MP3, đo RAM/thời gian: chưa thực hiện trong môi trường này.
- Đã thêm script chẩn đoán read-only và checklist nghiệm thu máy Windows.
