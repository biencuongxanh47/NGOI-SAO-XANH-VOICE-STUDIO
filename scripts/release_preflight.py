#!/usr/bin/env python3
"""Static preflight for the NGOI SAO XANH VOICE STUDIO Windows release."""
from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "Python lockfile": "uv.lock",
    "Frontend lockfile": "app-desktop/cit-voice-app/package-lock.json",
    "Windows build script": "scripts/build_desktop_exe.bat",
    "Windows installer script": "scripts/make_installer.bat",
    "Inno Setup definition": "scripts/installer.iss",
    "App icon": "assets/icons/icon.ico",
    "Splash generator": "assets/brand/make_splash.py",
    "Windows release workflow": ".github/workflows/release-windows.yml",
    "Core inference entry": "apps/web_stream.py",
    "Desktop entry": "apps/desktop_app.py",
    "Model diagnostic": "scripts/kiem_tra_model_vieneu.py",
    "Audio diagnostic": "scripts/kiem_tra_file_am_thanh.py",
    "License": "LICENSE",
    "Third-party notices": "THIRD-PARTY-NOTICES.md",
}

def main() -> int:
    failed = []
    print("NGOI SAO XANH VOICE STUDIO - WINDOWS RELEASE PREFLIGHT")
    print(f"Source: {ROOT}")
    for label, rel in REQUIRED.items():
        ok = (ROOT / rel).is_file()
        print(f"[{'OK' if ok else 'MISSING'}] {label}: {rel}")
        if not ok:
            failed.append(rel)
    workflow = (ROOT / ".github/workflows/release-windows.yml").read_text(encoding="utf-8")
    for needle in ("uv sync --frozen --group desktop", "npm ci", "npm run build", "scripts\\build_desktop_exe.bat", "scripts\\make_installer.bat", "softprops/action-gh-release@v2"):
        ok = needle in workflow
        print(f"[{'OK' if ok else 'REVIEW'}] Workflow contains: {needle}")
        if not ok:
            failed.append(f"workflow:{needle}")
    print("\nKET LUAN: " + ("STATIC PREFLIGHT PASS" if not failed else "BLOCKED - SEE ITEMS ABOVE"))
    print("Luu y: preflight chi kiem tra file/cau hinh; khong build EXE, khong nap model, khong tao am thanh.")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
