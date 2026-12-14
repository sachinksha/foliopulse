"""Write a made-up portfolio for demo@example.com into the Firestore emulator.

For screenshots and trying the app without a Google account. Refuses to run
unless FIRESTORE_EMULATOR_HOST is set, so it can never touch the real database.

    FIRESTORE_EMULATOR_HOST=127.0.0.1:8080 python -m scripts.seed_demo
"""

import os
import sys

if not os.environ.get("FIRESTORE_EMULATOR_HOST"):
    sys.exit("Set FIRESTORE_EMULATOR_HOST (e.g. 127.0.0.1:8080); this script only writes to the emulator.")

from firebase_admin import firestore

from foliopulse.demo import DEMO_EMAIL, init_emulator_app


import yfinance as yf

# Well-known large caps. Buy prices are set from the latest close times a
# made-up factor, so the demo looks like a realistic mix of gains and losses
# whenever it is reseeded. Not a recommendation.
DEMO_HOLDINGS = [
    # symbol, quantity, buy price as a fraction of the latest close
    ("RELIANCE.NS", 40, 0.92),
    ("TCS.NS", 12, 1.04),
    ("HDFCBANK.NS", 30, 0.88),
    ("INFY.NS", 25, 0.97),
    ("ITC.NS", 120, 1.06),
    ("LT.NS", 10, 0.85),
]


def round_price(value):
    return round(value / 5) * 5 if value > 500 else round(value, 1)


def holding(symbol, qty, factor):
    close = float(yf.Ticker(symbol).history(period="5d")["Close"].iloc[-1])
    buy = round_price(close * factor)
    sl = round_price(buy * 0.92)
    return {
        "symbol": symbol,
        "avg_buy_price": buy,
        "quantity": qty,
        "trade_type": "DELIVERY",
        "stop_loss": sl,
        "trailing_sl": max(sl, round_price(close * 0.94)),
        "target_1": round_price(buy * 1.15),
        "target_2": round_price(buy * 1.25),
        "manual_ltp": 0.0,
    }


DEMO_CONFIG = {
    "refresh_seconds": 10,
    "watchlist": [holding(*h) for h in DEMO_HOLDINGS],
}

init_emulator_app()
firestore.client().collection("user_configs").document(DEMO_EMAIL).set(DEMO_CONFIG)
print(f"Seeded {len(DEMO_CONFIG['watchlist'])} holdings for {DEMO_EMAIL}.")
