from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def test_windows_and_frontend_brand_assets_exist_and_are_valid():
    paths = [
        ROOT / 'assets/brand/ngoi-sao-xanh-voice-studio-banner.png',
        ROOT / 'assets/brand/ngoi-sao-xanh-voice-studio-logo.png',
        ROOT / 'assets/icons/icon.ico',
        ROOT / 'assets/icons/icon.png',
        ROOT / 'assets/splash.png',
        ROOT / 'app-desktop/cit-voice-app/public/favicon.ico',
        ROOT / 'app-desktop/cit-voice-app/public/ngoi-sao-xanh-icon.png',
    ]
    for path in paths:
        assert path.is_file(), path
        with Image.open(path) as image:
            image.verify()


def test_app_icon_is_square_and_high_resolution():
    with Image.open(ROOT / 'assets/icons/icon.png') as image:
        assert image.size == (1024, 1024)


def test_splash_uses_brand_artwork():
    with Image.open(ROOT / 'assets/splash.png') as image:
        assert image.size == (640, 380)
