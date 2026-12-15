"""Rerun the app when the user switches Streamlit's light/dark theme.

Streamlit reports the theme to Python (st.context.theme.type) only when a rerun
happens, and switching theme in Settings doesn't cause one. This invisible
component watches the theme in the browser and sends the new type back, which
reruns the app so the CSS palette and the Plotly charts follow at once.
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

_component = components.declare_component("fp_theme_sync", path=str(Path(__file__).parent))

KEY = "fp_theme_sync"


def current_theme_type() -> str | None:
    """'light'/'dark' as the browser shows it, or None if not yet known."""
    known = st.context.theme.type
    reported = _component(known=known, key=KEY, default=None, height=0)
    return reported or known
