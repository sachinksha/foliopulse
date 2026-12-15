import re

from foliopulse import version


def test_version_is_semver():
    assert re.fullmatch(r"\d+\.\d+\.\d+", version.__version__)


def test_build_id_prefers_ci_commit(monkeypatch):
    version.build_id.cache_clear()
    monkeypatch.setenv("GITHUB_SHA", "abcdef1234567")
    try:
        assert version.build_id() == "abcdef1"
    finally:
        version.build_id.cache_clear()


def test_build_id_reads_git_or_falls_back(monkeypatch):
    version.build_id.cache_clear()
    monkeypatch.delenv("GITHUB_SHA", raising=False)
    monkeypatch.delenv("BUILD_SHA", raising=False)
    try:
        assert re.fullmatch(r"[0-9a-f]{7}|dev", version.build_id())
    finally:
        version.build_id.cache_clear()


def test_label_shows_version_and_build():
    assert version.version_label().startswith(f"v{version.__version__} · ")
