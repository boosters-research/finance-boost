"""The version agrees everywhere a release reads it."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_release  # noqa: E402
import fb  # noqa: E402


def test_version_agrees_and_has_release_notes():
    assert fb.VERSION == build_release.VERSION
    assert build_release.notes().startswith(f"## {fb.VERSION} ")


def test_fb_tools_point_at_real_scripts():
    assert all((ROOT / path).is_file() for path, _ in fb.TOOLS.values())
