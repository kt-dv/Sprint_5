from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import RegistrationLocators, MainPageLocators
from generators import generate_email, generate_password

URL = "https://stellarburgers.education-services.ru/"

def test_successful_registration(driver: WebDriver):
    driver.get(URL)

    # Переходим на страницу входа
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Переходим на страницу регистрации
    driver.find_element(*RegistrationLocators.REGISTRATION_LINK).click()

    # Заполняем форму регистрации
    driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys("Test User")
    driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(generate_email())
    driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(generate_password())

    # Нажимаем кнопку «Зарегистрироваться»
    driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

    # Ждём перехода на страницу входа
    WebDriverWait(driver, 5).until(
        EC.url_contains("/login")
    )

    # Проверяем успешную регистрацию
    assert "/login" in driver.current_url


def test_registration_without_name(driver: WebDriver):
    driver.get(URL)

    # Переходим на страницу входа
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Переходим на страницу регистрации
    driver.find_element(*RegistrationLocators.REGISTRATION_LINK).click()

    # Оставляем поле «Имя» пустым
    driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(generate_email())
    driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(generate_password())

    # Нажимаем кнопку «Зарегистрироваться»
    driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

    # Проверяем, что регистрация не выполнена
    assert "/login" not in driver.current_url


def test_registration_invalid_email(driver: WebDriver):
    driver.get(URL)

    # Переходим на страницу входа
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Переходим на страницу регистрации
    driver.find_element(*RegistrationLocators.REGISTRATION_LINK).click()

    # Вводим некорректный Email
    driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys("Test User")
    driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys("invalid-email")
    driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(generate_password())

    # Нажимаем кнопку «Зарегистрироваться»
    driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

    # Проверяем, что регистрация не выполнена
    assert "/login" not in driver.current_url
def test_registration_password_less_than_six_characters(driver: WebDriver):
    driver.get(URL)

    # Переходим на страницу входа
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Переходим на страницу регистрации
    driver.find_element(*RegistrationLocators.REGISTRATION_LINK).click()

    # Заполняем имя и Email
    driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys("Test User")
    driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(generate_email())

    # Вводим пароль из 5 символов
    driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys("12345")

    # Нажимаем «Зарегистрироваться»
    driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

    # Проверяем, что регистрация не выполнена
    assert "/login" not in driver.current_url

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import RegistrationLocators, MainPageLocators

URL = "https://stellarburgers.education-services.ru/"

EMAIL = "test_user_52_522@yandex.ru"
PASSWORD = "4U8Ts5"

def test_login_from_main_page(driver: WebDriver):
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