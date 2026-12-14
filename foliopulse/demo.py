"""Local demo mode: the Firestore emulator and a made-up user, no Google sign-in.

Only switches on when both FOLIOPULSE_DEMO=1 and FIRESTORE_EMULATOR_HOST are
set, so it can never read or write the real database.
"""

from __future__ import annotations

import os

import firebase_admin
from firebase_admin import credentials
from google.auth.credentials import AnonymousCredentials

DEMO_EMAIL = "demo@example.com"
DEMO_PROJECT = "demo-foliopulse"


def demo_mode_enabled(env=os.environ) -> bool:
    return env.get("FOLIOPULSE_DEMO") == "1" and bool(env.get("FIRESTORE_EMULATOR_HOST"))


class _EmulatorCredential(credentials.Base):
    """The emulator needs no real credential; the Admin SDK still wants one."""

    def get_credential(self):
        return AnonymousCredentials()


def init_emulator_app():
    return firebase_admin.initialize_app(_EmulatorCredential(), {"projectId": DEMO_PROJECT})
