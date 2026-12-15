import re

import pytest

from foliopulse.config import THEMES, get_palette, readable_text_on
from foliopulse.ui.theme import css_var, dashboard_css, theme_mode


def test_css_scales_font_sizes_with_font_scale():
    css = dashboard_css(2.0)
    assert "font-size: 1.70rem" in css   # 0.85 * 2.0 for stat labels
    assert "font-size: 2.90rem" in css   # 1.45 * 2.0 for stat values


@pytest.mark.parametrize("mode", ["dark", "light"])
def test_css_publishes_the_palette_as_variables(mode):
    css = dashboard_css(1.0, mode)
    for key, value in THEMES[mode].items():
        assert f"{css_var(key)}: {value};" in css


def test_light_and_dark_css_differ():
    assert dashboard_css(1.0, "light") != dashboard_css(1.0, "dark")


def test_rules_use_variables_not_hex_colours():
    css = dashboard_css(1.0, "light")
    rules = css.split("}", 1)[1]          # everything after the :root block
    assert not re.search(r"#[0-9A-Fa-f]{6}", rules)


def test_every_theme_has_the_same_keys():
    assert THEMES["dark"].keys() == THEMES["light"].keys()


@pytest.mark.parametrize("value, expected", [("light", "light"), ("dark", "dark"), (None, "dark"), ("weird", "dark")])
def test_theme_mode_defaults_to_dark(value, expected):
    assert theme_mode(value) == expected


def test_unknown_palette_falls_back_to_dark():
    assert get_palette(None) is THEMES["dark"]
    assert get_palette("light") is THEMES["light"]


def test_css_var_naming():
    assert css_var("TEXT_MUTED") == "--fp-text-muted"


def test_readable_text_picks_contrast():
    assert readable_text_on("#FFFFFF") == "#0B0F14"
    assert readable_text_on("#000000") == "#FFFFFF"
    assert readable_text_on("#2563EB") == "#FFFFFF"   # light-theme blue
    assert readable_text_on("#00CC96") == "#0B0F14"   # dark-theme green


def _contrast(a, b):
    def lum(h):
        h = h.lstrip("#")
        out = []
        for i in (0, 2, 4):
            c = int(h[i:i + 2], 16) / 255
            out.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


@pytest.mark.parametrize("mode, page_bg", [("light", "#FFFFFF"), ("dark", "#0E1117")])
def test_semantic_colours_are_legible_on_the_page(mode, page_bg):
    # Bold P&L text and chart lines: at least 3:1 (WCAG large/bold text, UI parts).
    pal = THEMES[mode]
    for key in ("PROFIT", "LOSS", "SL", "TSL", "BUY", "LTP", "BREAKEVEN", "TEXT_MUTED"):
        assert _contrast(pal[key], page_bg) >= 3.0, key
    assert _contrast(pal["TEXT"], page_bg) >= 7.0


def test_theme_sync_component_ships_its_frontend():
    from pathlib import Path

    import foliopulse.ui.theme_sync as sync

    html = (Path(sync.__file__).parent / "index.html").read_text()
    assert "streamlit:componentReady" in html
    assert "streamlit:setComponentValue" in html
    assert "type !== lastSent" in html        # only reports changes, so no rerun loop


def test_theme_sync_container_takes_no_space():
    assert ".st-key-fp_theme_sync" in dashboard_css(1.0)
