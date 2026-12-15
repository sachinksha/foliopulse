"""Dashboard CSS, parameterised by the UI font scale and the light/dark theme.

The active palette is published as CSS custom properties (``--fp-profit``,
``--fp-text`` ...), so HTML snippets elsewhere use ``var(--fp-...)`` and never
hard-code a colour. Plotly charts can't read CSS variables and take the
palette dict directly (see foliopulse.charts).
"""

from foliopulse.config import get_palette


def css_var(key: str) -> str:
    """CSS variable name for a palette key, e.g. TEXT_MUTED -> --fp-text-muted."""
    return "--fp-" + key.lower().replace("_", "-")


def theme_mode(context_theme_type: str | None) -> str:
    """Normalise st.context.theme.type (may be None on first load) to light/dark."""
    return "light" if context_theme_type == "light" else "dark"


def dashboard_css(font_scale: float, mode: str = "dark") -> str:
    """Return the <style> block used across the dashboard."""
    palette = get_palette(mode)
    variables = "\n".join(f"            {css_var(k)}: {v};" for k, v in palette.items())

    return f"""
    <style>
        :root {{
{variables}
        }}

        header[data-testid="stHeader"] {{
            opacity: 0;
            transition: opacity 0.25s ease-in-out;
            z-index: 999999;
        }}
        header[data-testid="stHeader"]:hover {{
            opacity: 1;
        }}

        .block-container {{
            padding-top: 0.4rem !important;
            padding-bottom: 0.4rem !important;
            padding-left: 0.6rem !important;
            padding-right: 0.6rem !important;
            max-width: 100% !important;
        }}

        div[data-testid="stVerticalBlock"] {{
            gap: 0.25rem !important;
        }}

        div[data-testid="stExpanderDetails"] {{
            padding: 0rem 0.2rem 0.2rem 0.2rem !important;
        }}

        /* Streamlit gives every markdown block margin-bottom:-1rem, so our
           cards and table cells reserved 16px less than they draw and the next
           element (the table expander, the first table row) covered them. */
        div[data-testid="stMarkdownContainer"]:has(> .stat-card, > .index-card, > .fp-th, > .fp-cell) {{
            margin-bottom: 0 !important;
        }}
        .fp-th, .fp-cell {{
            line-height: 1.35;
        }}

        /* The invisible theme-sync component takes no room in the layout. */
        .st-key-fp_theme_sync {{
            position: absolute !important;
            height: 0 !important;
            overflow: hidden !important;
        }}

        /* Numbers line up in columns and don't jitter on refresh. */
        .stat-value, .index-val, .index-chg, .fp-cell, .sticky-pnl-val {{
            font-variant-numeric: tabular-nums;
        }}

        /* ---------- headline stat cards ---------- */
        .stat-card {{
            --accent: var(--fp-border-strong);
            background-color: var(--fp-stat-bg);
            padding: 0.45rem 0.7rem;
            border-radius: 8px;
            border: 1px solid var(--fp-border);
            border-left: 4px solid var(--accent);
            box-shadow: var(--fp-shadow);
            text-align: left;
            margin-bottom: 0.2rem;
        }}
        .stat-label {{
            font-size: {0.85 * font_scale:.2f}rem;
            color: var(--fp-text-muted);
            font-weight: 700;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }}
        .stat-value {{
            font-size: {1.45 * font_scale:.2f}rem;
            font-weight: 800;
            color: var(--fp-text);
            margin-top: 0.05rem;
            white-space: nowrap;
        }}
        .stat-value.accent {{
            color: var(--accent);
        }}

        /* Small square link-buttons (detach / dock the P&L card). */
        .fp-icon-link {{
            text-decoration: none !important;
            color: var(--fp-text-muted) !important;
            background-color: transparent;
            border: 1px solid var(--fp-border-strong);
            border-radius: 5px;
            padding: 1px 6px;
            font-size: 0.8rem;
            font-weight: 700;
            line-height: 1.3;
            transition: color 0.15s ease, border-color 0.15s ease, background-color 0.15s ease;
        }}
        .fp-icon-link:hover {{
            color: var(--fp-text) !important;
            border-color: var(--fp-text-muted);
            background-color: var(--fp-card-bg);
        }}

        /* ---------- market index cards ---------- */
        .index-card {{
            background-color: var(--fp-card-bg);
            padding: 0.4rem 0.6rem;
            border-radius: 8px;
            border: 1px solid var(--fp-border);
            box-shadow: var(--fp-shadow);
            margin-bottom: 0.2rem;
        }}
        .index-head {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            gap: 0.5rem;
        }}
        .index-val {{
            text-align: right;
        }}
        .index-pts {{
            font-size: 0.6em;
            font-weight: 700;
        }}
        .index-label {{
            font-size: {0.85 * font_scale:.2f}rem;
            color: var(--fp-text-subtle);
            font-weight: 700;
            letter-spacing: 0.02em;
            white-space: nowrap;
        }}
        .index-val {{
            font-size: {1.45 * font_scale:.2f}rem;
            font-weight: 800;
            color: var(--fp-text);
            margin-top: 0.05rem;
            white-space: nowrap;
        }}
        .index-chg {{
            font-size: {0.85 * font_scale:.2f}rem;
            font-weight: 700;
            white-space: nowrap;
        }}

        /* ---------- portfolio table ---------- */
        .fp-th {{
            font-weight: 800;
            color: var(--fp-text-muted);
            border-bottom: 2px solid var(--fp-border-strong);
            white-space: nowrap;
        }}
        .fp-cell {{
            color: var(--fp-text);
            border-bottom: 1px solid var(--fp-row-border);
            white-space: nowrap;
        }}
        .fp-cell.summary {{
            background-color: var(--fp-summary-bg);
            font-weight: 700;
        }}
        .fp-badge {{
            font-size: 0.78em;
            font-weight: 700;
            letter-spacing: 0.03em;
            padding: 2px 6px;
            border-radius: 4px;
            color: var(--badge);
            background-color: color-mix(in srgb, var(--badge) 14%, transparent);
            border: 1px solid color-mix(in srgb, var(--badge) 30%, transparent);
        }}

        /* ---------- detached floating P&L card ---------- */
        .sticky-pnl-card-wrapper {{
            position: fixed !important;
            bottom: 24px !important;
            right: 24px !important;
            z-index: 9999999 !important;
            transform: translate3d(0, 0, 0);
            will-change: transform;
        }}
        .sticky-pnl-card {{
            --accent: var(--fp-border-strong);
            background-color: color-mix(in srgb, var(--fp-stat-bg) 88%, transparent);
            border: 1px solid var(--fp-border);
            border-left: 4px solid var(--accent);
            border-radius: 12px;
            padding: 10px 18px;
            box-shadow: var(--fp-shadow-float);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            display: flex;
            align-items: center;
            gap: 16px;
        }}
        .sticky-pnl-label {{
            font-size: 0.75rem;
            color: var(--fp-text-muted);
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .sticky-pnl-val {{
            font-size: 1.25rem;
            font-weight: 800;
            color: var(--accent);
            white-space: nowrap;
        }}
    </style>
"""
