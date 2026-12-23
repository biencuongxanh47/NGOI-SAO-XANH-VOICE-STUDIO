# Bước 17 – Bộ điều phối TTS có ngắt nghỉ theo ngữ điệu

## Đã thực hiện
- Thêm `apps/prosody_tts.py`: adapter nhận engine TTS hiện có, phân tích văn bản bằng `apps.prosody.plan_speech`, tổng hợp tuần tự từng đơn vị và chèn silence theo ranh giới câu/đoạn.
- Hỗ trợ truyền voice và tham số suy luận xuống engine.
- Có callback tiến độ và hủy tác vụ.
- Không tải model, không thay thế lõi TTS, không thay đổi endpoint đang chạy.
- Thêm `tests/test_prosody_tts.py` với 3 kiểm thử: khoảng nghỉ câu/đoạn, hủy tác vụ, văn bản rỗng.

## Kết quả kiểm tra
- `pytest tests/test_prosody_tts.py`: 3 passed.
- `compileall` các module liên quan: đạt.

## Giới hạn
Adapter đã được kiểm thử bằng engine giả lập, chưa nối vào endpoint TTS đang chạy và chưa xác nhận chất lượng âm thanh với model VieNeu thật. Không coi đây là kiểm thử end-to-end.
