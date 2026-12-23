"""Tích hợp kế hoạch ngắt nghỉ tiếng Việt vào tổng hợp TTS theo từng đơn vị.

Engine adapter: engine.infer(text, voice=..., **kwargs) -> waveform.
Không tải model và không thay đổi lõi TTS hiện hữu.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable, Optional
import numpy as np
from apps.prosody import ProsodySettings, plan_speech

@dataclass
class ProsodySynthesisResult:
    audio: np.ndarray
    sample_rate: int
    units_completed: int
    units_total: int
    silence_ms: int


def synthesize_with_prosody(
    engine: Any,
    text: str,
    *,
    voice: Optional[str] = None,
    sample_rate: int = 24000,
    settings: Optional[ProsodySettings] = None,
    progress: Optional[Callable[[int, int], None]] = None,
    cancelled: Optional[Callable[[], bool]] = None,
    **infer_kwargs: Any,
) -> ProsodySynthesisResult:
    units = plan_speech(text, settings)
    if not units:
        raise ValueError("Không có văn bản để tổng hợp.")
    parts: list[np.ndarray] = []
    silence_total = 0
    for index, unit in enumerate(units, 1):
        if cancelled and cancelled():
            raise InterruptedError("Đã hủy quá trình tạo giọng đọc.")
        kwargs = dict(infer_kwargs)
        if voice:
            kwargs["voice"] = voice
        audio = np.asarray(engine.infer(unit.text, **kwargs), dtype=np.float32)
        if audio.size == 0:
            raise RuntimeError(f"Lõi TTS trả về âm thanh rỗng tại đơn vị {index}.")
        parts.append(audio)
        pause_samples = round(sample_rate * unit.pause_after_ms / 1000)
        if pause_samples:
            shape = (pause_samples,) if audio.ndim == 1 else (pause_samples,) + audio.shape[1:]
            parts.append(np.zeros(shape, dtype=np.float32))
            silence_total += unit.pause_after_ms
        if progress:
            progress(index, len(units))
    return ProsodySynthesisResult(
        audio=np.concatenate(parts, axis=0), sample_rate=sample_rate,
        units_completed=len(units), units_total=len(units), silence_ms=silence_total,
    )
