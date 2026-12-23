#!/usr/bin/env python3
"""Smoke test VieNeu-TTS v3 Turbo ONNX on the current Windows/Linux machine.

Loads only already-cached model files, synthesizes a short Vietnamese sentence,
and writes a WAV. It never downloads, moves, or deletes model files.
"""
from __future__ import annotations
import argparse
import os
import sys
from pathlib import Path

from kiem_tra_model_vieneu import cache_candidates, inspect_cache

DEFAULT_TEXT = "Kính chào đồng chí. Đây là bài kiểm tra giọng đọc của phần mềm Ngôi Sao Xanh Voice Studio."


def find_ready_cache(explicit: Path | None = None):
    candidates = [explicit] if explicit else cache_candidates()
    for cache in candidates:
        report = inspect_cache(cache)
        if report["ready"]:
            return report
    return None


def run_smoke_test(text: str, output: Path, cache: Path | None = None, voice: str | None = None) -> Path:
    report = find_ready_cache(cache)
    if report is None:
        raise RuntimeError("Không tìm thấy đầy đủ model VieNeu và MOSS codec trong cache hiện có. Không tự tải lại model.")

    # Imports occur after cache validation so missing optional packages produce a
    # clear, actionable error without touching or changing the model cache.
    try:
        from vieneu import Vieneu
    except Exception as exc:
        raise RuntimeError(f"Không nạp được thư viện VieNeu: {exc}") from exc

    model_snapshot = report["model_snapshot"]
    codec_snapshot = report["codec_snapshot"]
    engine = None
    try:
        engine = Vieneu(
            mode="v3turbo",
            backend="onnx",
            device="cpu",
            precision="int8",
            onnx_dir=str(model_snapshot / "onnx_int8"),
            codec_dir=str(codec_snapshot),
            backbone_repo=str(model_snapshot),
            threads=min(max((os.cpu_count() or 2) // 2, 1), 4),
        )
        selected_voice = voice or getattr(engine, "_default_voice", None) or "Hải Đăng"
        audio = engine.infer(text, voice=selected_voice, apply_watermark=True)
        if audio is None or len(audio) == 0:
            raise RuntimeError("Model đã chạy nhưng không tạo ra dữ liệu âm thanh.")
        output.parent.mkdir(parents=True, exist_ok=True)
        engine.save(audio, output)
        if not output.is_file() or output.stat().st_size < 1024:
            raise RuntimeError("Không tạo được file WAV hợp lệ.")
        return output
    finally:
        if engine is not None:
            try:
                engine.close()
            except Exception:
                pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm thử sinh giọng VieNeu thật bằng model đã có trong cache.")
    parser.add_argument("--cache", type=Path, help="Thư mục HF_HOME cụ thể; bỏ trống để tự tìm cache đã biết")
    parser.add_argument("--voice", help="Tên giọng preset; mặc định dùng giọng mặc định của model")
    parser.add_argument("--text", default=DEFAULT_TEXT, help="Câu tiếng Việt ngắn để kiểm thử")
    parser.add_argument("--output", type=Path, default=Path("outputs") / "kiem-thu-vieneu.wav")
    args = parser.parse_args()
    try:
        path = run_smoke_test(args.text, args.output, args.cache, args.voice)
    except Exception as exc:
        print(f"[THAT BAI] {exc}", file=sys.stderr)
        return 1
    print("[THANH CONG] VieNeu ONNX đã sinh âm thanh thật.")
    print(f"File WAV: {path.resolve()}")
    print("Lưu ý: hãy nghe thử file để đánh giá chất lượng giọng đọc; bước này chưa kiểm thử MP3 hoặc toàn bộ giao diện.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
