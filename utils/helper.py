"""
Helper utilities for the Playwright automation framework.
"""

from __future__ import annotations

from datetime import datetime
import random
import string


def generate_unique_email() -> str:
    """
    Generate a unique email address for each test run.
    """
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=4))
    return f"testuser_{timestamp}_{suffix}@example.com"


def timestamp_string() -> str:
    """
    Return a safe timestamp string for filenames.
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")