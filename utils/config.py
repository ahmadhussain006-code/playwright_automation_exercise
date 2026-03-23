"""
Configuration loader for the automation framework.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# ─────────────────────────────────────────────
# Load .env file
# ─────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH)
else:
    print("⚠ WARNING: .env file not found. Using default values.")

# ─────────────────────────────────────────────
# Helper converters
# ─────────────────────────────────────────────
def _to_bool(value: str | None, default: bool = False) -> bool:
    """Convert environment variable text to boolean."""
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def _to_int(value: str | None, default: int) -> int:
    """Convert environment variable text to integer safely."""
    try:
        return int(value) if value is not None else default
    except (TypeError, ValueError):
        return default


# ─────────────────────────────────────────────
# Application
# ─────────────────────────────────────────────
BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")

# ─────────────────────────────────────────────
# Test User Data
# ─────────────────────────────────────────────
TEST_NAME = os.getenv("TEST_NAME", "Ahmad Hussain")
TEST_FIRST_NAME = os.getenv("TEST_FIRST_NAME", "Ahmad")
TEST_LAST_NAME = os.getenv("TEST_LAST_NAME", "Hussain")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "Test@123")
TEST_ADDRESS = os.getenv("TEST_ADDRESS", "Test Street")
TEST_COUNTRY = os.getenv("TEST_COUNTRY", "India")
TEST_STATE = os.getenv("TEST_STATE", "UP")
TEST_CITY = os.getenv("TEST_CITY", "Lucknow")
TEST_ZIPCODE = os.getenv("TEST_ZIPCODE", "226001")
TEST_MOBILE = os.getenv("TEST_MOBILE", "9999999999")
TEST_DOB_DAY = os.getenv("TEST_DOB_DAY", "24")
TEST_DOB_MONTH = os.getenv("TEST_DOB_MONTH", "November")
TEST_DOB_YEAR = os.getenv("TEST_DOB_YEAR", "1991")

# ─────────────────────────────────────────────
# Browser Config
# ─────────────────────────────────────────────
BROWSER = os.getenv("BROWSER", "chromium")
HEADLESS = _to_bool(os.getenv("HEADLESS"), default=True)
SLOW_MO = _to_int(os.getenv("SLOW_MO"), default=0)
TIMEOUT = _to_int(os.getenv("TIMEOUT"), default=30000)

# ─────────────────────────────────────────────
# Logging
# ─────────────────────────────────────────────
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# ─────────────────────────────────────────────
# AI Config
# ─────────────────────────────────────────────
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "gpt-4o")
AI_TESTING_ENABLED = _to_bool(os.getenv("AI_TESTING_ENABLED"), default=False)
USE_AI_DATA = _to_bool(os.getenv("USE_AI_DATA"), default=False)

# ─────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"

# Create directories safely
for directory in (SCREENSHOTS_DIR, LOGS_DIR, REPORTS_DIR):
    directory.mkdir(parents=True, exist_ok=True)