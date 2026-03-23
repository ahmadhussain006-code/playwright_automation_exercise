"""
Home page object for Automation Exercise.
"""

from __future__ import annotations

from pages.base_page import BasePage


class HomePage(BasePage):
    """
    Page object for the home page.
    """

    SIGNUP_LOGIN_LINK = "a[href='/login']"
    LOGO = "div.logo img"
    LOGGED_IN_AS_TEXT = "ul.navbar-nav li a:has-text('Logged in as')"

    def is_home_page_visible(self) -> bool:
        """
        Check whether home page is visible.
        """
        return self.page.locator(self.LOGO).is_visible()

    def click_signup_login(self) -> None:
        """
        Click the Signup / Login link.
        """
        self.click(self.SIGNUP_LOGIN_LINK)

    def is_logged_in_as_visible(self, username: str) -> bool:
        """
        Check whether 'Logged in as <username>' is visible.
        """
        locator = self.page.locator(f"ul.navbar-nav li a:has-text('Logged in as {username}')")
        return locator.is_visible()