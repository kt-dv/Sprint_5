import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators,
    ConstructorLocators
)
from config import URL, EMAIL, PASSWORD


class TestAccount:
    """Тесты для личного кабинета и конструктора"""

    def test_account_page_opens(self, driver, wait, login):
        """Тест: открытие страницы личного кабинета"""
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains("/account"))
        logout_button = wait.until(EC.visibility_of_element_located(AccountLocators.LOGOUT_BUTTON))
        assert logout_button.is_displayed()

    def test_constructor_from_account(self, driver, wait, login):
        """Тест: переход в конструктор из личного кабинета по кнопке «Конструктор»"""
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains("/account"))
        wait.until(EC.element_to_be_clickable(ConstructorLocators.CONSTRUCTOR_LINK)).click()
        wait.until(EC.url_to_be(URL))
        assert driver.current_url == URL

    def test_constructor_from_account_by_logo(self, driver, wait, login):
        """Тест: переход в конструктор из личного кабинета по клику на логотип"""
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains("/account"))
        wait.until(EC.element_to_be_clickable(ConstructorLocators.LOGO)).click()
        wait.until(EC.url_to_be(URL))
        assert driver.current_url == URL

    def test_logout_from_account(self, driver, wait, login):
        """Тест: выход из личного кабинета"""
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains("/account"))
        logout_button = wait.until(EC.element_to_be_clickable(AccountLocators.LOGOUT_BUTTON))
        logout_button.click()
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

    def test_constructor_buns_tab(self, driver, wait):
        """Тест: проверка переключения на вкладку «Булки»"""
        buns_tab = wait.until(EC.visibility_of_element_located(ConstructorLocators.BUNS_TAB))
        buns_tab.click()
        assert buns_tab.is_displayed()

    def test_constructor_sauces_tab(self, driver, wait):
        """Тест: проверка переключения на вкладку «Соусы»"""
        sauces_tab = wait.until(EC.visibility_of_element_located(ConstructorLocators.SAUCES_TAB))
        sauces_tab.click()
        assert sauces_tab.is_displayed()

    def test_constructor_fillings_tab(self, driver, wait):
        """Тест: проверка переключения на вкладку «Начинки»"""
        fillings_tab = wait.until(EC.visibility_of_element_located(ConstructorLocators.FILLINGS_TAB))
        fillings_tab.click()
        assert fillings_tab.is_displayed()