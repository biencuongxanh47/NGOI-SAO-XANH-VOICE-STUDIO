"""Chunked synthesis adapter for long-form narration.

This module deliberately accepts the existing engine's infer/save methods so it
can be tested without downloading or loading a speech model.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional, Any

import numpy as np

from apps.long_text import split_long_text


@dataclass
class SynthesisResult:
    audio: np.ndarray
    sample_rate: int
    chunks_completed: int
    chunks_total: int


def synthesize_long_text(
    engine: Any,
    text: str,
    *,
    voice: Optional[str] = None,
    max_chars: int = 900,
    min_chars: int = 250,
    pause_ms: int = 180,
    sample_rate: int = 24000,
    progress: Optional[Callable[[int, int], None]] = None,
    cancelled: Optional[Callable[[], bool]] = None,
    **infer_kwargs: Any,
) -> SynthesisResult:
    """Synthesize chunks sequentially and join them with a short silence.

    The engine must expose ``infer(text, voice=..., **kwargs)`` and return a
    mono or multi-channel NumPy-compatible waveform. No model is loaded here.
    """
    if pause_ms < 0:
        raise ValueError("pause_ms must be >= 0")
    chunks = split_long_text(text, max_chars=max_chars, min_chars=min_chars)
    if not chunks:
        raise ValueError("Không có văn bản để tổng hợp.")

    silence = np.zeros(int(sample_rate * pause_ms / 1000), dtype=np.float32)
    pieces = []
    for index, chunk in enumerate(chunks, start=1):
        if cancelled and cancelled():
            raise InterruptedError("Đã hủy quá trình tạo giọng đọc.")
        kwargs = dict(infer_kwargs)
        if voice:
            kwargs["voice"] = voice
        audio = np.asarray(engine.infer(chunk, **kwargs), dtype=np.float32)
        if audio.size == 0:
            raise RuntimeError(f"Lõi TTS trả về âm thanh rỗng tại đoạn {index}.")
        pieces.append(audio)
        if progress:
            progress(index, len(chunks))
        if index < len(chunks) and pause_ms:
            shape = (len(silence),) if audio.ndim == 1 else (len(silence),) + audio.shape[1:]
            pieces.append(np.zeros(shape, dtype=np.float32))

    return SynthesisResult(
        audio=np.concatenate(pieces, axis=0),
        sample_rate=sample_rate,
        chunks_completed=len(chunks),
        chunks_total=len(chunks),
    )


def save_synthesis(engine: Any, result: SynthesisResult, output_path: str | Path) -> Path:
    """Save using the engine's native saver when available; otherwise WAV."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if hasattr(engine, "save"):
        engine.save(result.audio, path)
    else:
        import soundfile as sf
        sf.write(str(path), result.audio, result.sample_rate)
    if not path.exists() or path.stat().st_size == 0:
        raise RuntimeError("Không tạo được tệp âm thanh đầu ra.")
    return path
