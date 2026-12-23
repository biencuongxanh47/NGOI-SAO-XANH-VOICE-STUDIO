#!/usr/bin/env python3
"""Kiểm tra bộ VieNeu-TTS v3 Turbo ONNX trong cache cục bộ, không tải dữ liệu.

Dùng trước khi chạy ứng dụng hoặc đóng gói. Chỉ xác nhận sự hiện diện của file,
không nạp ONNX và không chứng minh model suy luận thành công.
"""
from __future__ import annotations
import argparse
import os
from pathlib import Path
import sys

MODEL_DIR = "models--pnnbao-ump--VieNeu-TTS-v3-Turbo"
CODEC_DIR = "models--OpenMOSS-Team--MOSS-Audio-Tokenizer-Nano-ONNX"
MODEL_REQUIRED = (
    "onnx_int8/vieneu_prefill.onnx",
    "onnx_int8/vieneu_decode_step.onnx",
    "onnx_int8/vieneu_acoustic_cached.onnx",
    "onnx_int8/vieneu_backbone_shared.data",
    "onnx_int8/vieneu_v3_heads.npz",
    "onnx_int8/config.json",
    "onnx_int8/tokenizer.json",
    "config.json", "denoiser.onnx", "speaker_encoder.onnx",
)
CODEC_REQUIRED = (
    "moss_audio_tokenizer_decode_full.onnx",
    "moss_audio_tokenizer_decode_shared.data",
    "moss_audio_tokenizer_decode_step.onnx",
    "codec_browser_onnx_meta.json",
    "moss_audio_tokenizer_encode.onnx",
    "moss_audio_tokenizer_encode.data",
)


def cache_candidates(root: Path | None = None) -> list[Path]:
    root = root or Path(__file__).resolve().parents[1]
    candidates = [
        Path(os.environ["HF_HOME"]) if os.environ.get("HF_HOME") else None,
        root / "models" / "hf_cache",
        Path.home() / ".cache" / "huggingface",
        root.parent / "DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP" / "cit-voice-studio-main" / "models" / "hf_cache",
    ]
    result, seen = [], set()
    for item in candidates:
        if item is None:
            continue
        key = str(item.resolve()).casefold()
        if key not in seen:
            result.append(item)
            seen.add(key)
    return result


def _latest_snapshot(cache: Path, repo_dir: str) -> Path | None:
    snapshots = cache / "hub" / repo_dir / "snapshots"
    if not snapshots.is_dir():
        return None
    valid = [p for p in snapshots.iterdir() if p.is_dir()]
    return max(valid, key=lambda p: p.stat().st_mtime) if valid else None


def inspect_cache(cache: Path) -> dict:
    model = _latest_snapshot(cache, MODEL_DIR)
    codec = _latest_snapshot(cache, CODEC_DIR)
    missing_model = [f for f in MODEL_REQUIRED if model is None or not (model / f).is_file()]
    missing_codec = [f for f in CODEC_REQUIRED if codec is None or not (codec / f).is_file()]
    return {
        "cache": cache,
        "model_snapshot": model,
        "codec_snapshot": codec,
        "missing_model": missing_model,
        "missing_codec": missing_codec,
        "ready": model is not None and codec is not None and not missing_model and not missing_codec,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra model VieNeu đã có trên máy, không tải lại.")
    parser.add_argument("--cache", type=Path, help="Đường dẫn HF_HOME cần kiểm tra")
    args = parser.parse_args()
    caches = [args.cache] if args.cache else cache_candidates()
    reports = [inspect_cache(p) for p in caches]
    ready = next((r for r in reports if r["ready"]), None)
    if ready:
        print("[DA CO DU MODEL] VieNeu Turbo INT8 + MOSS codec")
        print(f"HF_HOME: {ready['cache']}")
        print(f"VieNeu snapshot: {ready['model_snapshot'].name}")
        print(f"MOSS snapshot: {ready['codec_snapshot'].name}")
        print("Luu y: day la kiem tra file, chua nap model hoac tao am thanh.")
        return 0
    print("[CHUA DU MODEL] Khong co cache nao day du.")
    for report in reports:
        print(f"\nHF_HOME: {report['cache']}")
        if report["model_snapshot"] is None:
            print("  - Khong tim thay snapshot VieNeu Turbo")
        for name in report["missing_model"]:
            print(f"  - Thieu VieNeu: {name}")
        if report["codec_snapshot"] is None:
            print("  - Khong tim thay snapshot MOSS codec")
        for name in report["missing_codec"]:
            print(f"  - Thieu MOSS: {name}")
    print("\nKhong tu dong tai lai model. Hay giu nguyen cache cu de tranh tai trung lap.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
