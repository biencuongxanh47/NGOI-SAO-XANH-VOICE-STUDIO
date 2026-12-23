"""Cấu hình repository phát hành.

Mặc định để trống trong source. GitHub Actions ghi đè giá trị này từ
GITHUB_REPOSITORY trong lúc build bản phát hành, tránh kiểm tra nhầm repo upstream.
"""
RELEASES_REPO = ""
