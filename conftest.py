"""
Pytest fixtures and hooks for the Playwright automation framework.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import pytest
import pytest_html
from playwright.sync_api import sync_playwright

from utils import ai_helper
from utils.config import (
    AI_TESTING_ENABLED,
    BROWSER,
    HEADLESS,
    SLOW_MO,
    TIMEOUT,
    USE_AI_DATA,
    TEST_NAME,
    TEST_FIRST_NAME,
    TEST_LAST_NAME,
    TEST_PASSWORD,
    TEST_ADDRESS,
    TEST_COUNTRY,
    TEST_STATE,
    TEST_CITY,
    TEST_ZIPCODE,
    TEST_MOBILE,
    TEST_DOB_DAY,
    TEST_DOB_MONTH,
    TEST_DOB_YEAR,
)
from utils.helper import generate_unique_email, timestamp_string
from utils.logger import get_logger

logger = get_logger(__name__)
TEST_RESULTS: List[Dict] = []


def pytest_addoption(parser):
    """
    Add custom browser option.
    """
    parser.addoption(
        "--browser-name",
        action="store",
        default=BROWSER,
        help="Browser to run tests on: chromium, firefox, or webkit",
    )


@pytest.fixture(scope="session")
def browser_name(request):
    """
    Get browser name from CLI option.
    """
    return request.config.getoption("--browser-name").lower()


@pytest.fixture(scope="session")
def playwright_instance():
    """
    Start Playwright once per session.
    """
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="function")
def browser(playwright_instance, browser_name):
    """
    Launch browser for each test.
    """
    browser_type = getattr(playwright_instance, browser_name)
    browser = browser_type.launch(headless=HEADLESS, slow_mo=SLOW_MO)
    logger.info("Launched browser: %s", browser_name)
    yield browser
    browser.close()
    logger.info("Closed browser: %s", browser_name)


@pytest.fixture(scope="function")
def context(browser):
    """
    Create browser context for each test.
    """
    context = browser.new_context(viewport={"width": 1536, "height": 864})
    context.set_default_timeout(TIMEOUT)
    yield context
    context.close()
    logger.info("Closed browser context")


@pytest.fixture(scope="function")
def page(context):
    """
    Create page for each test.
    """
    page = context.new_page()
    yield page
    page.close()
    logger.info("Closed page")


@pytest.fixture(scope="function")
def log():
    """
    Provide logger fixture to tests.
    """
    return logger


@pytest.fixture(scope="function")
def test_user():
    """
    Provide test user data.
    """
    if USE_AI_DATA and AI_TESTING_ENABLED:
        user = ai_helper.ai_generate_test_user()
        if user:
            user["name"] = f"{user['first_name']} {user['last_name']}"
            user["email"] = generate_unique_email()
            return user

    return {
        "name": TEST_NAME,
        "first_name": TEST_FIRST_NAME,
        "last_name": TEST_LAST_NAME,
        "email": generate_unique_email(),
        "password": TEST_PASSWORD,
        "address": TEST_ADDRESS,
        "country": TEST_COUNTRY,
        "state": TEST_STATE,
        "city": TEST_CITY,
        "zipcode": TEST_ZIPCODE,
        "mobile": TEST_MOBILE,
        "dob_day": TEST_DOB_DAY,
        "dob_month": TEST_DOB_MONTH,
        "dob_year": TEST_DOB_YEAR,
    }


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot on test failure and attach it to report.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    extras = getattr(report, "extras", [])

    if report.failed:
        test_page = item.funcargs.get("page")
        current_browser = item.funcargs.get("browser_name", BROWSER)

        if test_page:
            screenshot_dir = Path("screenshots") / current_browser
            screenshot_dir.mkdir(parents=True, exist_ok=True)

            screenshot_file = screenshot_dir / f"{item.name}_{timestamp_string()}.png"

            try:
                test_page.screenshot(path=str(screenshot_file), full_page=True)
                extras.append(pytest_html.extras.image(str(screenshot_file)))

                if AI_TESTING_ENABLED:
                    error_message = str(call.excinfo.value) if call.excinfo else "Unknown error"
                    ai_helper.ai_analyze_failure(
                        screenshot_path=str(screenshot_file),
                        error_message=error_message,
                    )

                logger.error("Failure screenshot saved: %s", screenshot_file)

            except Exception as exc:
                logger.exception("Could not capture screenshot: %s", exc)

    report.extras = extras

    duration = getattr(report, "duration", 0.0)
    TEST_RESULTS.append(
        {
            "name": item.name,
            "status": report.outcome.upper(),
            "duration": round(duration, 2),
        }
    )


def pytest_sessionfinish(session, exitstatus):
    """
    Generate summary after all tests complete.
    """
    try:
        reports_dir = Path("reports")
        reports_dir.mkdir(parents=True, exist_ok=True)

        summary_text = ai_helper.ai_generate_test_summary(TEST_RESULTS)
        summary_file = reports_dir / "ai_test_summary.txt"
        summary_file.write_text(summary_text, encoding="utf-8")

        logger.info("AI test summary saved: %s", summary_file)
    except Exception as exc:
        logger.exception("Failed to generate test summary: %s", exc)


@pytest.hookimpl(optionalhook=True)
def pytest_html_results_summary(prefix, summary, postfix):
    """
    Add custom text to pytest-html summary.
    """
    summary.append("Automation framework execution completed.")


@pytest.hookimpl(optionalhook=True)
def pytest_configure(config):
    """
    Safe pytest configure hook.
    """
    logger.info("Pytest configuration initialized.")