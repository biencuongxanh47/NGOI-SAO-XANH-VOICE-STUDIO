#!/usr/bin/env python3
"""Audit WAV/MP3 outputs without loading the complete audio into RAM."""
from __future__ import annotations
import argparse
import json
import shutil
import wave
from pathlib import Path


def inspect_wav(path: Path) -> dict:
    with wave.open(str(path), "rb") as f:
        channels = f.getnchannels()
        rate = f.getframerate()
        frames = f.getnframes()
        width = f.getsampwidth()
        if channels < 1 or rate < 8000 or frames < 1 or width not in (1, 2, 3, 4):
            raise ValueError("Thông số WAV không hợp lệ hoặc file không có âm thanh")
        return {"format": "wav", "sample_rate": rate, "channels": channels,
                "duration_seconds": round(frames / rate, 3),
                "sample_width_bytes": width, "size_bytes": path.stat().st_size}


def inspect_mp3(path: Path) -> dict:
    # MP3 có thể bắt đầu bằng thẻ ID3; tìm frame sync trong 64 KiB đầu.
    with path.open("rb") as f:
        head = f.read(65536)
    if len(head) < 4:
        raise ValueError("File MP3 quá ngắn")
    start = 10 if head[:3] == b"ID3" and len(head) >= 10 else 0
    found = False
    for i in range(start, len(head) - 1):
        if head[i] == 0xFF and (head[i + 1] & 0xE0) == 0xE0:
            # Loại các giá trị bitrate/sample-rate bị cấm trong MPEG audio header.
            if i + 3 < len(head) and ((head[i + 2] >> 2) & 0x03) != 0x03 and ((head[i + 2] >> 4) & 0x0F) != 0x0F:
                found = True
                break
    if not found:
        raise ValueError("Không tìm thấy khung MPEG audio hợp lệ trong phần đầu file")
    return {"format": "mp3", "frame_header_found": True, "size_bytes": path.stat().st_size,
            "duration_seconds": None, "note": "Không giải mã toàn bộ; cần trình phát để xác nhận thời lượng/nghe thử."}


def inspect(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy file: {path}")
    if path.stat().st_size == 0:
        raise ValueError("File âm thanh rỗng")
    suffix = path.suffix.lower()
    if suffix == ".wav":
        result = inspect_wav(path)
    elif suffix == ".mp3":
        result = inspect_mp3(path)
    else:
        raise ValueError("Chỉ hỗ trợ kiểm tra WAV và MP3")
    result["path"] = str(path.resolve())
    result["ffmpeg_available"] = shutil.which("ffmpeg") is not None
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra file âm thanh WAV/MP3 sau khi tạo giọng đọc")
    parser.add_argument("file", type=Path)
    parser.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    args = parser.parse_args()
    try:
        report = inspect(args.file)
    except Exception as exc:
        print(f"[KHONG DAT] {exc}")
        return 1
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("[DAT] Cấu trúc file âm thanh cơ bản hợp lệ")
        for key, value in report.items():
            print(f"{key}: {value}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
