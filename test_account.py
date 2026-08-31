import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, AccountLocators, ConstructorLocators
from config import Urls, TestData


class TestAccount:

    def test_account_page_opens(self, driver, wait, login):
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains(ACCOUNT_ENDPOINT))
        assert wait.until(EC.visibility_of_element_located(AccountLocators.LOGOUT_BUTTON)).is_displayed()

    def test_constructor_from_account(self, driver, wait, login):
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains(ACCOUNT_ENDPOINT))
        wait.until(EC.element_to_be_clickable(ConstructorLocators.CONSTRUCTOR_LINK)).click()
        wait.until(EC.url_to_be(URL))
        assert driver.current_url == URL

    def test_constructor_from_account_by_logo(self, driver, wait, login):
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains(ACCOUNT_ENDPOINT))
        wait.until(EC.element_to_be_clickable(ConstructorLocators.LOGO)).click()
        wait.until(EC.url_to_be(URL))
        assert driver.current_url == URL

    def test_logout_from_account(self, driver, wait, login):
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains(ACCOUNT_ENDPOINT))
        wait.until(EC.element_to_be_clickable(AccountLocators.LOGOUT_BUTTON)).click()
        wait.until(EC.url_contains(LOGIN_ENDPOINT))
        assert LOGIN_ENDPOINT in driver.current_url

