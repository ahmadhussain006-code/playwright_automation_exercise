"""
Account created page object for Automation Exercise.
"""

from __future__ import annotations

from pages.base_page import BasePage


class AccountCreatedPage(BasePage):
    """
    Page object for the account created confirmation page.
    """

    ACCOUNT_CREATED_MESSAGE = "b:has-text('Account Created!')"
    CONTINUE_BUTTON = "a[data-qa='continue-button']"

    def is_account_created_visible(self) -> bool:
        """
        Check whether account created message is visible.
        """
        return self.page.locator(self.ACCOUNT_CREATED_MESSAGE).is_visible()

    def click_continue(self) -> None:
        """
        Click Continue button.
        """
        self.click(self.CONTINUE_BUTTON)