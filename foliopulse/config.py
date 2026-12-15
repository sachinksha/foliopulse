"""Static app configuration: labels, colors, units, and the default watchlist."""

APP_CONFIG = {
    "LABELS": {
        "APP_TITLE": "FolioPulse",
        "APP_SUBTITLE": "Live Portfolio & Risk Monitor",
        "SL": "STOP-LOSS",
        "TSL": "TRAILING-SL",
        "BUY": "BUY PRICE",
        "LTP": "LIVE LTP",
        "T1": "TARGET 1",
        "T2": "TARGET 2",
        "BREAKEVEN": "BREAK-EVEN",
        "SUMMARY_WIN": "🟢 TOTAL PROFITS",
        "SUMMARY_LOSS": "🔴 TOTAL LOSSES",
        "SUMMARY_NET": "💼 NET TOTAL",
    },
    "COLORS": {
        "PROFIT_GREEN": "#00CC96",
        "LOSS_RED": "#FF2B2B",
        "SL_ORANGE": "#FF872B",
        "TSL_YELLOW": "#77671F",
        "BREAKEVEN_GRAY": "#94A3B8",
        "BUY_BLUE": "#1F77B4",
        "LTP_RED": "#FF0000",
        "BG_DARK": "#0E1117",
        "BG_CARD": "#161B22",
        "BORDER_CARD": "#30363D",
        "HEADER_BG": "#1F2937",
        "HEADER_BORDER": "#374151",
        "TEXT_MUTED": "#9CA3AF",
    },
    "UNITS": {
        "CURRENCY_SYMBOL": "₹",
        "CRORE": "Cr",
        "LAKH": "L",
        "THOUSAND": "K",
    },
}


# Per-theme palettes. The dashboard follows Streamlit's light/dark setting
# (Settings → Theme); see foliopulse.ui.theme. Every theme has the same keys.
#   Semantic: PROFIT, LOSS and the chart level colours (SL, TSL, BUY, LTP, ...).
#   Surfaces: CARD_BG is a raised card, STAT_BG the headline stat cards.
#   Text:     TEXT for values, TEXT_MUTED for labels, TEXT_SUBTLE for secondary.
THEMES = {
    "dark": {
        "PROFIT": "#00CC96",
        "LOSS": "#FF4B4B",
        "SL": "#FF872B",
        "TSL": "#D4A72C",
        "BUY": "#3B9EE8",
        "LTP": "#FF2D55",
        "BREAKEVEN": "#94A3B8",
        "STAT_BG": "#11161E",
        "CARD_BG": "#161B22",
        "BORDER": "#30363D",
        "BORDER_STRONG": "#3D4651",
        "ROW_BORDER": "#21262D",
        "SUMMARY_BG": "#161B22",
        "TEXT": "#F0F6FC",
        "TEXT_MUTED": "#9CA3AF",
        "TEXT_SUBTLE": "#A3B8CC",
        "CHART_GRID": "rgba(200,200,200,0.10)",
        "CHART_AXIS": "#475569",
        "CHART_LABEL_BG": "rgba(22,27,34,0.92)",
        "SHADOW": "0 1px 2px rgba(0,0,0,0.35)",
        "SHADOW_FLOAT": "0 10px 30px rgba(0,0,0,0.65)",
    },
    "light": {
        "PROFIT": "#059669",
        "LOSS": "#DC2626",
        "SL": "#EA580C",
        "TSL": "#B45309",
        "BUY": "#2563EB",
        "LTP": "#DB2777",
        "BREAKEVEN": "#64748B",
        "STAT_BG": "#FFFFFF",
        "CARD_BG": "#F8FAFC",
        "BORDER": "#E2E8F0",
        "BORDER_STRONG": "#CBD5E1",
        "ROW_BORDER": "#EEF2F6",
        "SUMMARY_BG": "#F1F5F9",
        "TEXT": "#0F172A",
        "TEXT_MUTED": "#64748B",
        "TEXT_SUBTLE": "#475569",
        "CHART_GRID": "rgba(15,23,42,0.07)",
        "CHART_AXIS": "#CBD5E1",
        "CHART_LABEL_BG": "rgba(255,255,255,0.94)",
        "SHADOW": "0 1px 2px rgba(15,23,42,0.05), 0 1px 3px rgba(15,23,42,0.06)",
        "SHADOW_FLOAT": "0 10px 30px rgba(15,23,42,0.18)",
    },
}

DEFAULT_THEME = "dark"


def get_palette(mode: str | None) -> dict:
    """Palette for a Streamlit theme type ("light"/"dark"); unknown means dark."""
    return THEMES.get(mode or DEFAULT_THEME, THEMES[DEFAULT_THEME])


def readable_text_on(hex_color: str) -> str:
    """Near-black or white, whichever reads better on a solid hex background."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    lum = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    # Contrast vs white is 1.05/(lum+0.05); vs near-black ~ (lum+0.05)/0.06.
    return "#0B0F14" if (lum + 0.05) / 0.06 > 1.05 / (lum + 0.05) else "#FFFFFF"


DEFAULT_CONFIG = {
    "refresh_seconds": 10,
    "watchlist": [
        {
            "symbol": "LT.NS",
            "avg_buy_price": 2400.00,
            "quantity": 10,
            "trade_type": "DELIVERY",
            "stop_loss": 2200.00,
            "trailing_sl": 2200.00,
            "target_1": 4800.00,
            "target_2": 4800.00,
            "manual_ltp": 3500.00,
        },
        {
            "symbol": "TITAN.NS",
            "avg_buy_price": 3400.00,
            "quantity": 15,
            "trade_type": "DELIVERY",
            "stop_loss": 3200.00,
            "trailing_sl": 3300.00,
            "target_1": 4800.00,
            "target_2": 4900.00,
            "manual_ltp": 3500.00,
        },
    ],
}


TIMEZONE_NAME = "Asia/Kolkata"


# Shown on the login screen and at the foot of the dashboard.
DISCLAIMER = (
    "For educational purposes only. Not investment, trading or tax advice. "
    "The author is not registered with SEBI as an investment adviser or research analyst. "
    "Charges and P&L are estimates and can differ from your broker's contract note, "
    "and prices may be delayed or wrong: always check your broker's figures. "
    "Zerodha, Dhan and other broker names are trademarks of their owners; "
    "FolioPulse is not affiliated with or endorsed by any broker."
)
