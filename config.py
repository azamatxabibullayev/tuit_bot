import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def _required(name):
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"{name} is not set. Define it in the .env file next to bot.py (see .env.example).")
    return value


TOKEN = _required("BOT_TOKEN")

try:
    ADMIN_IDS = [int(item) for item in _required("ADMIN_IDS").split(",") if item.strip()]
except ValueError:
    raise RuntimeError("ADMIN_IDS must be a comma-separated list of numeric Telegram IDs.") from None
