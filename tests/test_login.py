import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators, RegistrationLocators
from config import URL, EMAIL, PASSWORD

wait.until(EC.url_contains(LOGIN_ENDPOINT))
assert LOGIN_ENDPOINT in driver.current_url

class TestLogin:
    """Тесты для проверки входа в аккаунт"""

    def test_login_from_main_page(self, driver, wait):
        """Тест: вход через кнопку «Войти в аккаунт» на главной странице"""
        driver.get(URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON))
        assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()

    def test_account_redirects_to_login(self, driver, wait):
        """Тест: переход по кнопке «Личный кабинет» перенаправляет на страницу входа"""
        driver.get(URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

    def test_login_from_registration_page(self, driver, wait):
        """Тест: вход через кнопку «Войти» на странице регистрации"""
        driver.get(URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()

        # Используем локатор из locators.py
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_LINK)).click()

        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON))
        assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()

    def test_login_from_password_recovery_page(self, driver, wait):
        """Тест: вход через кнопку «Войти» на странице восстановления пароля"""
        driver.get(URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.FORGOT_PASSWORD_LINK)).click()

        # Используем локатор из locators.py
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_LINK)).click()

        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON))
        assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()