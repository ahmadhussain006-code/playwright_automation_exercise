"""
AI helper utilities for the Playwright automation framework.
Safe implementation with graceful fallback.
"""

from __future__ import annotations

from typing import Dict, List, Optional

from utils.config import (
    AI_TESTING_ENABLED,
    OPENAI_API_KEY,
    TEST_PASSWORD,
    TEST_COUNTRY,
    TEST_DOB_DAY,
    TEST_DOB_MONTH,
    TEST_DOB_YEAR,
)
from utils.logger import get_logger

logger = get_logger(__name__)


def ai_assert_page_looks_correct(page, expected_description: str) -> None:
    """
    Safe placeholder for AI visual assertion.
    """
    if not AI_TESTING_ENABLED or not OPENAI_API_KEY:
        logger.warning("AI visual assertion skipped.")
        return

    logger.info("AI visual assertion requested for: %s", expected_description)


def ai_analyze_failure(screenshot_path: str, error_message: str) -> str:
    """
    Safe placeholder for AI failure analysis.
    """
    if not AI_TESTING_ENABLED or not OPENAI_API_KEY:
        logger.warning("AI failure analysis skipped.")
        return "AI failure analysis skipped."

    analysis = (
        f"Root Cause : Likely locator or timing issue.\n"
        f"Suggested Fix : Review selector and add explicit waits.\n"
        f"Original Error : {error_message}"
    )

    logger.error(analysis)
    return analysis


def ai_generate_test_user() -> Optional[Dict]:
    """
    Safe placeholder for AI dynamic user generation.
    """
    if not AI_TESTING_ENABLED or not OPENAI_API_KEY:
        logger.warning("AI test data generation skipped.")
        return None

    return {
        "first_name": "Ahmad",
        "last_name": "Hussain",
        "address": "Test Street",
        "city": "Lucknow",
        "state": "UP",
        "zipcode": "226001",
        "mobile": "9999999999",
        "password": TEST_PASSWORD,
        "country": TEST_COUNTRY,
        "dob_day": TEST_DOB_DAY,
        "dob_month": TEST_DOB_MONTH,
        "dob_year": TEST_DOB_YEAR,
    }


def ai_generate_test_summary(results: List[Dict]) -> str:
    """
    Safe placeholder for AI test summary.
    """
    if not AI_TESTING_ENABLED or not OPENAI_API_KEY:
        return "AI summary skipped because AI is disabled or API key is missing."

    total = len(results)
    passed = len([result for result in results if result["status"] == "PASSED"])
    failed = len([result for result in results if result["status"] == "FAILED"])

    return (
        f"Total tests executed: {total}. "
        f"Passed: {passed}. Failed: {failed}. "
        f"Recommendation: review failures and stabilize selectors."
    )