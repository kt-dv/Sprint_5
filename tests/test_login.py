import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators, RegistrationLocators
from config import URL, EMAIL, PASSWORD


class TestLogin:
    """Тесты для проверки входа в аккаунт"""

    def test_login_from_main_page(self, driver, wait):
        """Тест: вход через кнопку «Войти в аккаунт» на главной странице"""
        driver.get(URL)

        # Нажимаем «Войти в аккаунт» на главной странице
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Вводим Email
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)

        # Вводим пароль
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)

        # Нажимаем «Войти»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        # Ждём появления «Личного кабинета»
        wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON))

        # Проверяем, что «Личный кабинет» отображается
        assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()

    def test_account_redirects_to_login(self, driver, wait):
        """Тест: переход по кнопке «Личный кабинет» перенаправляет на страницу входа"""
        driver.get(URL)

        # Нажимаем «Личный кабинет»
        wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()

        # Проверяем, что открылась страница входа
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

    def test_login_from_registration_page(self, driver, wait):
        """Тест: вход через кнопку «Войти» на странице регистрации"""
        driver.get(URL)

        # Нажимаем «Войти в аккаунт» на главной странице
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Переходим на форму регистрации
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()

        # Нажимаем «Войти» в форме регистрации
        wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Войти']"))).click()

        # Вводим Email
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)

        # Вводим пароль
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)

        # Нажимаем «Войти»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        # Ждём появления «Личного кабинета»
        wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON))

        # Проверяем успешный вход
        assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()

    def test_login_from_password_recovery_page(self, driver, wait):
        """Тест: вход через кнопку «Войти» на странице восстановления пароля"""
        driver.get(URL)

        # Нажимаем «Войти в аккаунт» на главной странице
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Переходим на страницу восстановления пароля
        wait.until(EC.element_to_be_clickable(RegistrationLocators.FORGOT_PASSWORD_LINK)).click()

        # На странице восстановления пароля нажимаем «Войти»
        wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Войти']"))).click()

        # Вводим Email
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)

        # Вводим пароль
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)

        # Нажимаем «Войти»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.LOGIN_BUTTON)).click()

        # Ждём появления «Личного кабинета»
        wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_BUTTON))

        # Проверяем успешный вход
        assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()