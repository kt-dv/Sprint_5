import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, RegistrationLocators
from config import Urls, TestData


class TestLogin:
    """Тесты для проверки входа в аккаунт"""

    def test_login_from_main_page(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: вход через кнопку «Войти в аккаунт» на главной странице"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(TestData.EMAIL)
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(TestData.PASSWORD)
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON)).is_displayed()

    def test_account_redirects_to_login(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: переход по кнопке «Личный кабинет» перенаправляет на страницу входа"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains(Urls.LOGIN_ENDPOINT))
        assert Urls.LOGIN_ENDPOINT in driver.current_url

    def test_login_from_registration_page(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: вход через кнопку «Войти» на странице регистрации"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_LINK)).click()

        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(TestData.EMAIL)
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(TestData.PASSWORD)
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON)).is_displayed()

    def test_login_from_password_recovery_page(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: вход через кнопку «Войти» на странице восстановления пароля"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.FORGOT_PASSWORD_LINK)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_LINK)).click()

        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(TestData.EMAIL)
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(TestData.PASSWORD)
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON)).is_displayed()