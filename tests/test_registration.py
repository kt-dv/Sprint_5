import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import locators
from config import Urls, TestData
from generators import generate_email, generate_password


class TestRegistration:
    """Тесты для проверки регистрации"""

    def test_successful_registration(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: успешная регистрация с корректными данными"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(locators.MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTRATION_LINK)).click()

        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.NAME_INPUT)).send_keys("Test User")
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.PASSWORD_INPUT)).send_keys(generate_password())

        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTER_BUTTON)).click()

        wait.until(EC.url_contains(Urls.LOGIN_ENDPOINT))
        assert Urls.LOGIN_ENDPOINT in driver.current_url

    def test_registration_without_name(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: регистрация без заполнения поля «Имя»"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(locators.MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTRATION_LINK)).click()

        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.PASSWORD_INPUT)).send_keys(generate_password())

        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTER_BUTTON)).click()

        assert Urls.LOGIN_ENDPOINT not in driver.current_url

    def test_registration_invalid_email(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: регистрация с некорректным Email"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(locators.MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTRATION_LINK)).click()

        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.NAME_INPUT)).send_keys("Test User")
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.EMAIL_INPUT)).send_keys("invalid-email")
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.PASSWORD_INPUT)).send_keys(generate_password())

        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTER_BUTTON)).click()

        assert Urls.LOGIN_ENDPOINT not in driver.current_url

    def test_registration_password_less_than_six_characters(self, driver: WebDriver, wait: WebDriverWait):
        """Тест: регистрация с паролем короче 6 символов"""
        driver.get(Urls.BASE_URL)

        wait.until(EC.element_to_be_clickable(locators.MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTRATION_LINK)).click()

        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.NAME_INPUT)).send_keys("Test User")
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(locators.RegistrationLocators.PASSWORD_INPUT)).send_keys("12345")

        wait.until(EC.element_to_be_clickable(locators.RegistrationLocators.REGISTER_BUTTON)).click()

        assert Urls.LOGIN_ENDPOINT not in driver.current_url