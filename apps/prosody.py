"""Phân tích nhịp đọc và khoảng nghỉ cho văn bản tiếng Việt.

Module tạo kế hoạch ngắt nghỉ độc lập với engine. Không sửa nội dung câu,
không tự đọc/diễn giải số liệu; caller truyền pause_ms vào pipeline nếu engine
hỗ trợ hoặc dùng để chèn silence khi ghép các đoạn âm thanh.
"""
from __future__ import annotations
from dataclasses import dataclass
import re
from typing import List

@dataclass(frozen=True)
class SpeechUnit:
    text: str
    pause_after_ms: int
    boundary: str

@dataclass(frozen=True)
class ProsodySettings:
    comma_ms: int = 140
    semicolon_ms: int = 220
    sentence_ms: int = 320
    paragraph_ms: int = 560
    max_chars: int = 420

    def __post_init__(self):
        for name in ("comma_ms", "semicolon_ms", "sentence_ms", "paragraph_ms"):
            value = getattr(self, name)
            if not 0 <= value <= 3000:
                raise ValueError(f"{name} phải trong khoảng 0–3000 ms")
        if not 80 <= self.max_chars <= 3000:
            raise ValueError("max_chars phải trong khoảng 80–3000")

def _split_long(text: str, limit: int) -> List[str]:
    """Chia phần quá dài theo dấu câu/ranh giới từ, không cắt giữa từ."""
    out = []
    while len(text) > limit:
        cut = max(text.rfind(mark, 0, limit + 1) for mark in (",", ";", ":", " "))
        if cut < int(limit * 0.55):
            cut = text.rfind(" ", 0, limit + 1)
        if cut <= 0:
            cut = limit
        else:
            cut += 1
        out.append(text[:cut].strip())
        text = text[cut:].strip()
    if text:
        out.append(text)
    return out

def plan_speech(text: str, settings: ProsodySettings | None = None) -> List[SpeechUnit]:
    """Tạo các đơn vị đọc với khoảng nghỉ sau mỗi đơn vị."""
    settings = settings or ProsodySettings()
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", normalized) if p.strip()]
    units: List[SpeechUnit] = []
    for p_index, paragraph in enumerate(paragraphs):
        # Tách theo câu, giữ nguyên dấu kết câu.
        sentences = re.findall(r"[^.!?…]+(?:[.!?…]+|$)", paragraph)
        if not sentences:
            sentences = [paragraph]
        for sentence in sentences:
            sentence = re.sub(r"\s+", " ", sentence).strip()
            if not sentence:
                continue
            # Ngắt nhịp ở dấu phẩy/chấm phẩy trong câu dài; dấu câu vẫn nằm trong text.
            chunks = re.split(r"(?<=[,;:])\s+", sentence)
            for idx, chunk in enumerate(chunks):
                for part in _split_long(chunk.strip(), settings.max_chars):
                    is_last_chunk = idx == len(chunks) - 1 and part == _split_long(chunk.strip(), settings.max_chars)[-1]
                    if is_last_chunk and re.search(r"[.!?…]+$", part):
                        pause, boundary = settings.sentence_ms, "sentence"
                    elif re.search(r";$", part):
                        pause, boundary = settings.semicolon_ms, "semicolon"
                    elif re.search(r"[, :]$", part):
                        pause, boundary = settings.comma_ms, "comma"
                    else:
                        pause, boundary = settings.comma_ms, "continuation"
                    units.append(SpeechUnit(part, pause, boundary))
        if units and p_index < len(paragraphs) - 1:
            last = units[-1]
            units[-1] = SpeechUnit(last.text, settings.paragraph_ms, "paragraph")
    return units

def total_silence_ms(units: List[SpeechUnit]) -> int:
    return sum(unit.pause_after_ms for unit in units)
