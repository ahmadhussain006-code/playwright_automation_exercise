"""
UI test for the Register User scenario on Automation Exercise.
"""

from __future__ import annotations

from pages.account_created_page import AccountCreatedPage
from pages.home_page import HomePage
from pages.login_signup_page import LoginSignupPage
from pages.registration_page import RegistrationPage
from utils import ai_helper, config


def test_register_user(page, log, test_user, browser_name):
    """
    Register a new user and validate all major checkpoints.
    """
    log.info("Starting Register User test on browser: %s", browser_name)

    home_page = HomePage(page)
    login_signup_page = LoginSignupPage(page)
    registration_page = RegistrationPage(page)
    account_created_page = AccountCreatedPage(page)

    home_page.navigate(config.BASE_URL)

    assert home_page.is_home_page_visible(), "Home page is not visible."
    log.info("Home page is visible.")

    ai_helper.ai_assert_page_looks_correct(
        page,
        "The home page of an e-commerce website should be visible with a navigation bar and product listings",
    )

    home_page.click_signup_login()

    assert login_signup_page.is_new_user_signup_visible(), (
        "'New User Signup!' heading is not visible."
    )
    log.info("'New User Signup!' heading is visible.")

    ai_helper.ai_assert_page_looks_correct(
        page,
        "A signup/login page with a New User Signup form on the right side is visible",
    )

    login_signup_page.enter_signup_name(test_user["name"])
    login_signup_page.enter_signup_email(test_user["email"])
    login_signup_page.click_signup_button()

    assert registration_page.is_account_information_visible(), (
        "'ENTER ACCOUNT INFORMATION' heading is not visible."
    )
    log.info("'ENTER ACCOUNT INFORMATION' heading is visible.")

    registration_page.select_title_mr()
    registration_page.enter_password(test_user["password"])
    registration_page.select_date_of_birth(
        test_user["dob_day"],
        test_user["dob_month"],
        test_user["dob_year"],
    )
    registration_page.check_newsletter()
    registration_page.check_special_offers()
    registration_page.enter_first_name(test_user["first_name"])
    registration_page.enter_last_name(test_user["last_name"])
    registration_page.enter_address(test_user["address"])
    registration_page.select_country(test_user["country"])
    registration_page.enter_state(test_user["state"])
    registration_page.enter_city(test_user["city"])
    registration_page.enter_zipcode(test_user["zipcode"])
    registration_page.enter_mobile_number(test_user["mobile"])
    registration_page.click_create_account()

    assert account_created_page.is_account_created_visible(), (
        "'ACCOUNT CREATED!' message is not visible."
    )
    log.info("'ACCOUNT CREATED!' message is visible.")

    ai_helper.ai_assert_page_looks_correct(
        page,
        "Account created success page with congratulations message is visible",
    )

    account_created_page.click_continue()

    assert home_page.is_logged_in_as_visible(config.TEST_FIRST_NAME), (
        f"'Logged in as {config.TEST_FIRST_NAME}' is not visible."
    )
    log.info("'Logged in as %s' is visible.", config.TEST_FIRST_NAME)