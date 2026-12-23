from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_desktop_is_declared_as_pep735_dependency_group():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "[dependency-groups]" in pyproject
    section = pyproject.split("[dependency-groups]", 1)[1].split("[tool.pytest", 1)[0]
    assert 'desktop = [\n    "pywebview>=5.0",\n]' in section
    # It is intentionally not a PEP 621 optional extra.
    optional = pyproject.split("[project.optional-dependencies]", 1)[1].split("[", 1)[0]
    assert "desktop =" not in optional


def test_windows_launchers_install_desktop_group():
    for rel in (
        "run_desktop_app.bat",
        "run_stream.bat",
        "update.bat",
        "scripts/build_desktop_exe.bat",
    ):
        content = (ROOT / rel).read_text(encoding="utf-8")
        assert "uv sync --frozen --group desktop" in content
        assert "--extra desktop" not in content


def test_ci_uses_dev_and_desktop_groups():
    workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "uv sync --frozen --group dev --group desktop" in workflow


def test_windows_release_uses_desktop_group():
    workflow = (ROOT / ".github/workflows/release-windows.yml").read_text(encoding="utf-8")
    assert "uv sync --frozen --group desktop" in workflow
    assert "--extra desktop" not in workflow
