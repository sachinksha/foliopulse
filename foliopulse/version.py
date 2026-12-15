"""The app's version and the git commit it runs from, shown in the sidebar.

Bump __version__ for each release you want to name (see "Versions" in the
README); the commit tells every deploy apart even between releases.
"""

from __future__ import annotations

import os
import subprocess
from functools import lru_cache
from pathlib import Path

__version__ = "1.0.0"

_REPO_ROOT = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=1)
def build_id() -> str:
    """Short git commit of the running code, or 'dev' when git isn't available."""
    from_env = os.environ.get("GITHUB_SHA") or os.environ.get("BUILD_SHA")
    if from_env:
        return from_env[:7]
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short=7", "HEAD"],
            cwd=_REPO_ROOT, capture_output=True, text=True, timeout=2, check=True,
        )
        return out.stdout.strip() or "dev"
    except (OSError, subprocess.SubprocessError):
        return "dev"


def version_label() -> str:
    """e.g. 'v1.0.0 · 16aa921'."""
    return f"v{__version__} · {build_id()}"
