"""End-to-end long-form TTS export helpers for the desktop application.

The caller supplies the already-selected local TTS engine. This module does not
load/download models and therefore remains testable without model weights.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable, Optional
import shutil
import subprocess
import tempfile

import numpy as np

from apps.long_text_tts import synthesize_long_text


def export_long_text(
    engine: Any,
    text: str,
    output_path: str | Path,
    *,
    voice: Optional[str] = None,
    sample_rate: int = 24000,
    max_chars: int = 900,
    min_chars: int = 250,
    pause_ms: int = 180,
    progress: Optional[Callable[[int, int], None]] = None,
    cancelled: Optional[Callable[[], bool]] = None,
    **infer_kwargs: Any,
) -> Path:
    """Generate a long narration and export WAV or MP3 to ``output_path``."""
    target = Path(output_path).expanduser().resolve()
    ext = target.suffix.lower()
    if ext not in {".wav", ".mp3"}:
        raise ValueError("Định dạng xuất chỉ hỗ trợ WAV hoặc MP3.")
    target.parent.mkdir(parents=True, exist_ok=True)

    result = synthesize_long_text(
        engine, text, voice=voice, sample_rate=sample_rate,
        max_chars=max_chars, min_chars=min_chars, pause_ms=pause_ms,
        progress=progress, cancelled=cancelled, **infer_kwargs,
    )
    audio = np.asarray(result.audio, dtype=np.float32)
    if audio.size == 0:
        raise RuntimeError("Không có dữ liệu âm thanh để xuất.")

    import soundfile as sf
    if ext == ".wav":
        sf.write(str(target), audio, result.sample_rate, format="WAV", subtype="PCM_16")
    else:
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise RuntimeError("Chưa tìm thấy FFmpeg. Cài FFmpeg hoặc xuất WAV trước.")
        with tempfile.TemporaryDirectory(prefix="ngoisao_voice_") as tmp:
            wav_path = Path(tmp) / "render.wav"
            sf.write(str(wav_path), audio, result.sample_rate, format="WAV", subtype="PCM_16")
            completed = subprocess.run(
                [ffmpeg, "-y", "-loglevel", "error", "-i", str(wav_path),
                 "-codec:a", "libmp3lame", "-q:a", "2", str(target)],
                capture_output=True, text=True,
            )
            if completed.returncode != 0:
                raise RuntimeError("FFmpeg không xuất được MP3: " + (completed.stderr.strip() or "lỗi không xác định"))
    if not target.exists() or target.stat().st_size == 0:
        raise RuntimeError("Tệp đầu ra không được tạo hoặc có dung lượng bằng 0.")
    return target
