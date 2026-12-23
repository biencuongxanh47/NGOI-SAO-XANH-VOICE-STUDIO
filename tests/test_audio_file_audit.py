import struct
import wave
from pathlib import Path
import pytest
from scripts.kiem_tra_file_am_thanh import inspect, inspect_wav, inspect_mp3


def make_wav(path: Path, frames=1600):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
        w.writeframes(b'\0\0' * frames)


def test_valid_wav_reports_duration(tmp_path):
    p = tmp_path / 'sample.wav'; make_wav(p)
    r = inspect(p)
    assert r['format'] == 'wav' and r['sample_rate'] == 16000
    assert r['duration_seconds'] == 0.1


def test_empty_wav_rejected(tmp_path):
    p = tmp_path / 'empty.wav'; make_wav(p, 0)
    with pytest.raises(ValueError): inspect_wav(p)


def test_bad_wav_rejected(tmp_path):
    p = tmp_path / 'bad.wav'; p.write_bytes(b'not wave')
    with pytest.raises(Exception): inspect_wav(p)


def test_valid_mp3_header(tmp_path):
    p = tmp_path / 'sample.mp3'
    # ID3v2 header followed by a plausible MPEG-1 Layer III frame header.
    p.write_bytes(b'ID3\x04\x00\x00\x00\x00\x00\x00' + bytes.fromhex('FF FB 90 64') + b'\x00' * 128)
    assert inspect_mp3(p)['frame_header_found'] is True


def test_invalid_mp3_rejected(tmp_path):
    p = tmp_path / 'bad.mp3'; p.write_bytes(b'not an mp3 data')
    with pytest.raises(ValueError): inspect_mp3(p)


def test_missing_file_rejected(tmp_path):
    with pytest.raises(FileNotFoundError): inspect(tmp_path / 'missing.wav')


def test_unsupported_extension_rejected(tmp_path):
    p = tmp_path / 'audio.ogg'; p.write_bytes(b'1234')
    with pytest.raises(ValueError): inspect(p)
