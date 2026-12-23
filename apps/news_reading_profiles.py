"""Preset cấu hình đọc bản tin cho NGÔI SAO XANH VOICE STUDIO.

Các preset chỉ điều chỉnh tham số mà lõi TTS hiện tại hỗ trợ (tốc độ và khoảng
nghỉ). Không giả lập điều khiển cảm xúc/cao độ nếu engine không hỗ trợ.
"""
from __future__ import annotations
from dataclasses import dataclass
import re
from typing import Dict

@dataclass(frozen=True)
class ReadingProfile:
    id: str
    name: str
    description: str
    speed: float
    pause_ms: int
    comma_ms: int
    semicolon_ms: int
    sentence_ms: int
    paragraph_ms: int
    max_unit_chars: int = 420

PROFILES: Dict[str, ReadingProfile] = {
    "news": ReadingProfile("news", "Thời sự nghiêm túc", "Rõ ràng, điềm tĩnh, nhịp đọc vừa phải.", 0.94, 260, 120, 220, 340, 620),
    "inspiring": ReadingProfile("inspiring", "Tuyên truyền truyền cảm", "Nhịp đọc nhấn nhá hơn; hiệu quả còn phụ thuộc giọng và khả năng biểu cảm của model.", 0.98, 320, 180, 280, 420, 700),
    "standard": ReadingProfile("standard", "Tiêu chuẩn", "Nhịp đọc cân bằng cho nội dung thông thường.", 1.0, 180, 100, 160, 220, 360),
}

def get_profile(profile_id: str) -> ReadingProfile:
    try:
        return PROFILES[profile_id]
    except KeyError as exc:
        raise ValueError(f"Chế độ đọc không hợp lệ: {profile_id}") from exc

def prepare_news_text(text: str) -> str:
    """Chuẩn hóa khoảng trắng và dấu câu, không tự ý đổi số liệu/nội dung."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t\u00a0]+", " ", text)
    text = re.sub(r"[ \t]*\n[ \t]*", "\n", text)
    text = re.sub(r"([,;:!?])(?=\S)", r"\1 ", text)
    text = re.sub(r"\.{4,}", "…", text)
    return text.strip()

def build_infer_options(profile_id: str) -> dict:
    profile = get_profile(profile_id)
    return {"speed": profile.speed, "pause_ms": profile.pause_ms, "comma_ms": profile.comma_ms,
            "semicolon_ms": profile.semicolon_ms, "sentence_ms": profile.sentence_ms,
            "paragraph_ms": profile.paragraph_ms, "max_unit_chars": profile.max_unit_chars}
