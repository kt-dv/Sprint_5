import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, RegistrationLocators
from config import URL, EMAIL, PASSWORD


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)


@pytest.fixture
def login(driver, wait):
    # Нажимаем «Личный кабинет»
    wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON)).click()

    # Вводим Email
    wait.until(EC.visibility_of_element_located(RegistrationLocators.EMAIL_INPUT)).send_keys(EMAIL)

    # Вводим пароль
    wait.until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_INPUT)).send_keys(PASSWORD)

    # Нажимаем «Войти»
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Войти']"))).click()

    # Ждём появления «Личный кабинет»
    wait.until(EC.element_to_be_clickable(MainPageLocators.ACCOUNT_BUTTON))