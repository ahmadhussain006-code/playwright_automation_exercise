"""
Registration page object for Automation Exercise.
"""

from __future__ import annotations

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """
    Page object for the account information / registration page.
    """

    ACCOUNT_INFO_HEADING = "b:has-text('Enter Account Information')"

    TITLE_MR = "#id_gender1"
    PASSWORD_INPUT = "#password"
    DOB_DAY = "#days"
    DOB_MONTH = "#months"
    DOB_YEAR = "#years"

    NEWSLETTER_CHECKBOX = "#newsletter"
    OFFERS_CHECKBOX = "#optin"

    FIRST_NAME_INPUT = "#first_name"
    LAST_NAME_INPUT = "#last_name"
    ADDRESS_INPUT = "#address1"
    COUNTRY_SELECT = "#country"
    STATE_INPUT = "#state"
    CITY_INPUT = "#city"
    ZIPCODE_INPUT = "#zipcode"
    MOBILE_NUMBER_INPUT = "#mobile_number"

    CREATE_ACCOUNT_BUTTON = "button[data-qa='create-account']"

    def is_account_information_visible(self) -> bool:
        """
        Check whether account information heading is visible.
        """
        return self.page.locator(self.ACCOUNT_INFO_HEADING).is_visible()

    def select_title_mr(self) -> None:
        """
        Select title Mr.
        """
        self.click(self.TITLE_MR)

    def enter_password(self, password: str) -> None:
        """
        Enter account password.
        """
        self.fill(self.PASSWORD_INPUT, password)

    def select_date_of_birth(self, day: str, month: str, year: str) -> None:
        """
        Select date of birth values.
        """
        self.logger.info("Selecting DOB: %s-%s-%s", day, month, year)
        self.page.locator(self.DOB_DAY).select_option(day)
        self.page.locator(self.DOB_MONTH).select_option(label=month)
        self.page.locator(self.DOB_YEAR).select_option(year)

    def check_newsletter(self) -> None:
        """
        Check newsletter checkbox.
        """
        locator = self.page.locator(self.NEWSLETTER_CHECKBOX)
        if not locator.is_checked():
            locator.check()

    def check_special_offers(self) -> None:
        """
        Check special offers checkbox.
        """
        locator = self.page.locator(self.OFFERS_CHECKBOX)
        if not locator.is_checked():
            locator.check()

    def enter_first_name(self, first_name: str) -> None:
        """
        Enter first name.
        """
        self.fill(self.FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name: str) -> None:
        """
        Enter last name.
        """
        self.fill(self.LAST_NAME_INPUT, last_name)

    def enter_address(self, address: str) -> None:
        """
        Enter address.
        """
        self.fill(self.ADDRESS_INPUT, address)

    def select_country(self, country: str) -> None:
        """
        Select country.
        """
        self.logger.info("Selecting country: %s", country)
        self.page.locator(self.COUNTRY_SELECT).select_option(label=country)

    def enter_state(self, state: str) -> None:
        """
        Enter state.
        """
        self.fill(self.STATE_INPUT, state)

    def enter_city(self, city: str) -> None:
        """
        Enter city.
        """
        self.fill(self.CITY_INPUT, city)

    def enter_zipcode(self, zipcode: str) -> None:
        """
        Enter zipcode.
        """
        self.fill(self.ZIPCODE_INPUT, zipcode)

    def enter_mobile_number(self, mobile_number: str) -> None:
        """
        Enter mobile number.
        """
        self.fill(self.MOBILE_NUMBER_INPUT, mobile_number)

    def click_create_account(self) -> None:
        """
        Click Create Account button.
        """
        self.click(self.CREATE_ACCOUNT_BUTTON)