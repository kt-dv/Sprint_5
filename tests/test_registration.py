import pytest
from selenium.webdriver.support import expected_conditions as EC

from locators import RegistrationLocators, MainPageLocators
from config import Urls, TestData
from generators import generate_email, generate_password


class TestRegistration:
    """Тесты для проверки регистрации"""

    def test_successful_registration(self, driver, wait):
        """Тест: успешная регистрация с корректными данными"""
        driver.get(URL)

        # Переходим на страницу входа
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Переходим на страницу регистрации
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()

        # Заполняем форму регистрации
        wait.until(EC.visibility_of_element_located(RegistrationLocators.NAME_INPUT)).send_keys("Test User")
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(generate_password())

        # Нажимаем кнопку «Зарегистрироваться»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTER_BUTTON)).click()

        # Ждём перехода на страницу входа
        wait.until(EC.url_contains("/login"))

        # Проверяем успешную регистрацию
        assert "/login" in driver.current_url

    def test_registration_without_name(self, driver, wait):
        """Тест: регистрация без заполнения поля «Имя»"""
        driver.get(URL)

        # Переходим на страницу входа
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Переходим на страницу регистрации
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()

        # Оставляем поле «Имя» пустым
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(generate_password())

        # Нажимаем кнопку «Зарегистрироваться»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTER_BUTTON)).click()

        # Проверяем, что регистрация не выполнена (страница не изменилась)
        assert "/login" not in driver.current_url

    def test_registration_invalid_email(self, driver, wait):
        """Тест: регистрация с некорректным Email"""
        driver.get(URL)

        # Переходим на страницу входа
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Переходим на страницу регистрации
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()

        # Вводим некорректный Email
        wait.until(EC.visibility_of_element_located(RegistrationLocators.NAME_INPUT)).send_keys("Test User")
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys("invalid-email")
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(generate_password())

        # Нажимаем кнопку «Зарегистрироваться»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTER_BUTTON)).click()

        # Проверяем, что регистрация не выполнена
        assert "/login" not in driver.current_url

    def test_registration_password_less_than_six_characters(self, driver, wait):
        """Тест: регистрация с паролем короче 6 символов"""
        driver.get(URL)

        # Переходим на страницу входа
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()

        # Переходим на страницу регистрации
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTRATION_LINK)).click()

        # Заполняем имя и Email
        wait.until(EC.visibility_of_element_located(RegistrationLocators.NAME_INPUT)).send_keys("Test User")
        wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(generate_email())

        # Вводим пароль из 5 символов
        wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys("12345")

        # Нажимаем «Зарегистрироваться»
        wait.until(EC.element_to_be_clickable(RegistrationLocators.REGISTER_BUTTON)).click()

        # Проверяем, что регистрация не выполнена
        assert "/login" not in driver.current_url