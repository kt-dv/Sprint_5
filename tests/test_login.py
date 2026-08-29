from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from locators import RegistrationLocators, MainPageLocators

URL = "https://stellarburgers.education-services.ru/"

EMAIL = "test_user_52_522@yandex.ru"
PASSWORD = "4U8Ts5"

def test_login_from_main_page(driver):
    driver.get(URL)

# Нажимаем «Войти в аккаунт» на главной странице
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

# Вводим Email
    driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(EMAIL)

# Вводим пароль
    driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(PASSWORD)

# Нажимаем «Войти»
    driver.find_element(*RegistrationLocators.LOGIN_BUTTON).click()

# Ждём появления «Личного кабинета»
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(MainPageLocators.ACCOUNT_BUTTON)
)

# Проверяем, что «Личный кабинет» отображается
    assert driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).is_displayed()
def test_account_redirects_to_login(driver):
    driver.get(URL)

# Нажимаем «Личный кабинет»
    driver.find_element(*MainPageLocators.ACCOUNT_BUTTON).click()

# Проверяем, что открылась страница входа
    WebDriverWait(driver, 10).until(
       EC.url_contains("/login")
)

    assert "/login" in driver.current_url


def test_login_from_registration_page(driver):
    driver.get(URL)

    # Нажимаем «Войти в аккаунт» на главной странице
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Переходим на форму регистрации
    driver.find_element(
        *RegistrationLocators.REGISTRATION_LINK
    ).click()

    # Нажимаем «Войти» в форме регистрации
    driver.find_element(
        By.XPATH,
        "//a[text()='Войти']"
    ).click()

    # Вводим Email
    driver.find_element(
        *RegistrationLocators.EMAIL_INPUT
    ).send_keys(EMAIL)

    # Вводим пароль
    driver.find_element(
        *RegistrationLocators.PASSWORD_INPUT
    ).send_keys(PASSWORD)

    # Нажимаем «Войти»
    driver.find_element(
        *RegistrationLocators.LOGIN_BUTTON
    ).click()

    # Ждём появления «Личного кабинета»
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(MainPageLocators.ACCOUNT_BUTTON)
    )

    # Проверяем успешный вход
    assert driver.find_element(
        *MainPageLocators.ACCOUNT_BUTTON
    ).is_displayed()

def test_login_from_password_recovery_page(driver):
    driver.get(URL)

    # Нажимаем «Войти в аккаунт» на главной странице
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Переходим на страницу восстановления пароля
    driver.find_element(
        *RegistrationLocators.FORGOT_PASSWORD_LINK
    ).click()

    # На странице восстановления пароля нажимаем «Войти»
    driver.find_element(
        By.XPATH,
        "//a[text()='Войти']"
    ).click()

    # Вводим Email
    driver.find_element(
        *RegistrationLocators.EMAIL_INPUT
    ).send_keys(EMAIL)

    # Вводим пароль
    driver.find_element(
        *RegistrationLocators.PASSWORD_INPUT
    ).send_keys(PASSWORD)

    # Нажимаем «Войти»
    driver.find_element(
        *RegistrationLocators.LOGIN_BUTTON
    ).click()

    # Ждём появления «Личного кабинета»
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(MainPageLocators.ACCOUNT_BUTTON)
    )

    # Проверяем успешный вход
    assert driver.find_element(
        *MainPageLocators.ACCOUNT_BUTTON
    ).is_displayed()
