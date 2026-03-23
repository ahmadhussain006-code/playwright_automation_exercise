"""
Login and signup page object for Automation Exercise.
"""

from __future__ import annotations

from pages.base_page import BasePage


class LoginSignupPage(BasePage):
    """
    Page object for the login/signup page.
    """

    NEW_USER_SIGNUP_HEADING = "h2:has-text('New User Signup!')"
    SIGNUP_NAME_INPUT = "input[data-qa='signup-name']"
    SIGNUP_EMAIL_INPUT = "input[data-qa='signup-email']"
    SIGNUP_BUTTON = "button[data-qa='signup-button']"

    def is_new_user_signup_visible(self) -> bool:
        """
        Check whether 'New User Signup!' heading is visible.
        """
        return self.page.locator(self.NEW_USER_SIGNUP_HEADING).is_visible()

    def enter_signup_name(self, name: str) -> None:
        """
        Enter name in signup form.
        """
        self.fill(self.SIGNUP_NAME_INPUT, name)

    def enter_signup_email(self, email: str) -> None:
        """
        Enter email in signup form.
        """
        self.fill(self.SIGNUP_EMAIL_INPUT, email)

    def click_signup_button(self) -> None:
        """
        Click signup button.
        """
        self.click(self.SIGNUP_BUTTON)