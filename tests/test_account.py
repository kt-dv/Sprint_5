from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators
)

URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_user_52_522@yandex.ru"
PASSWORD = "4U8Ts5"

def test_account_page_opens(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Нажимаем «Личный кабинет»
    account_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    )
    account_button.click()

    # 3. Ждём появления поля Email
    email_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.EMAIL_INPUT
        )
    )

    # 4. Вводим Email
    email_input.clear()
    email_input.send_keys("test_testov_5_39459@yandex.ru")

    # 5. Ждём появления поля Пароль
    password_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.PASSWORD_INPUT
        )
    )

    # 6. Вводим пароль
    password_input.clear()
    password_input.send_keys("Test123456")

    # 7. Находим кнопку «Войти»
    login_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[normalize-space()='Войти']"
            )
        )
    )

    # 8. Нажимаем «Войти»
    login_button.click()

    # 9. Ждём успешного входа.
    # После входа должна появиться ссылка «Личный кабинет»
    account_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    )

    # 10. Проверяем, что кнопка «Личный кабинет» отображается
    assert account_button.is_displayed()

    # 11. Нажимаем «Личный кабинет»
    account_button.click()

    # 12. Проверяем, что открылась страница личного кабинета
    WebDriverWait(driver, 10).until(
        EC.url_contains("/account")
    )

    # 13. Ждём появления кнопки «Выход»
    logout_button = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            AccountLocators.LOGOUT_BUTTON
        )
    )

    # 14. Проверяем, что кнопка «Выход» отображается
    assert logout_button.is_displayed()

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators,
    ConstructorLocators
)


URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_testov_5_39459@yandex.ru"
PASSWORD = "Test123456"

def test_constructor_from_account(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Нажимаем «Личный кабинет»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    ).click()

    # 3. Вводим Email
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.EMAIL_INPUT
        )
    ).send_keys(EMAIL)

    # 4. Вводим пароль
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.PASSWORD_INPUT
        )
    ).send_keys(PASSWORD)

    # 5. Нажимаем «Войти»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[normalize-space()='Войти']"
            )
        )
    ).click()

    # 6. Ждём появления «Личный кабинет»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    ).click()

    # 7. Ждём открытия личного кабинета
    WebDriverWait(driver, 10).until(
        EC.url_contains("/account")
    )

    # 8. Нажимаем «Конструктор»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            ConstructorLocators.CONSTRUCTOR_LINK
        )
    ).click()

    # 9. Проверяем, что открылась главная страница конструктора
    WebDriverWait(driver, 10).until(
        EC.url_to_be(
            URL
        )
    )

    assert driver.current_url == URL

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    ConstructorLocators
)

URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_testov_5_39459@yandex.ru"
PASSWORD = "Test123456"

def test_constructor_from_account_by_logo(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Нажимаем «Личный кабинет»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    ).click()

    # 3. Вводим Email
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.EMAIL_INPUT
        )
    ).send_keys(EMAIL)

    # 4. Вводим пароль
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.PASSWORD_INPUT
        )
    ).send_keys(PASSWORD)

    # 5. Нажимаем «Войти»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[normalize-space()='Войти']"
            )
        )
    ).click()

    # 6. Ждём появления «Личный кабинет»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    ).click()

    # 7. Ждём открытия личного кабинета
    WebDriverWait(driver, 10).until(
        EC.url_contains("/account")
    )

    # 8. Нажимаем на логотип Stellar Burgers
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            ConstructorLocators.LOGO
        )
    ).click()

    # 9. Проверяем, что открылась главная страница
    WebDriverWait(driver, 10).until(
        EC.url_to_be(URL)
    )

    assert driver.current_url == URL

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators
)

URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_testov_5_39459@yandex.ru"
PASSWORD = "Test123456"

def test_logout_from_account(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Нажимаем «Личный кабинет»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    ).click()

    # 3. Вводим Email
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.EMAIL_INPUT
        )
    ).send_keys(EMAIL)

    # 4. Вводим пароль
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            RegistrationLocators.PASSWORD_INPUT
        )
    ).send_keys(PASSWORD)

    # 5. Нажимаем «Войти»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[normalize-space()='Войти']"
            )
        )
    ).click()

    # 6. Ждём появления «Личный кабинет»
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            MainPageLocators.ACCOUNT_BUTTON
        )
    ).click()

    # 7. Ждём открытия личного кабинета
    WebDriverWait(driver, 10).until(
        EC.url_contains("/account")
    )

    # 8. Находим кнопку «Выход»
    logout_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            AccountLocators.LOGOUT_BUTTON
        )
    )

    # 9. Нажимаем «Выход»
    logout_button.click()

    # 10. Проверяем, что открылась страница входа
    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators,
    ConstructorLocators
)

URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_testov_5_39459@yandex.ru"
PASSWORD = "Test123456"

def test_constructor_buns_tab(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Ждём появления раздела «Булки»
    buns_tab = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ConstructorLocators.BUNS_TAB
        )
    )

    # 3. Нажимаем «Булки»
    buns_tab.click()

    # 4. Проверяем, что раздел «Булки» выбран
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ConstructorLocators.BUNS_TAB
        )
    )

    assert buns_tab.is_displayed()

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators,
    ConstructorLocators
)

URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_testov_5_39459@yandex.ru"
PASSWORD = "Test123456"

def test_constructor_sauces_tab(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Ждём появления раздела «Соусы»
    sauces_tab = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ConstructorLocators.SAUCES_TAB
        )
    )

    # 3. Нажимаем «Соусы»
    sauces_tab.click()

    # 4. Проверяем, что раздел «Соусы» отображается
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ConstructorLocators.SAUCES_TAB
        )
    )

    assert sauces_tab.is_displayed()

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    MainPageLocators,
    RegistrationLocators,
    AccountLocators,
    ConstructorLocators
)

URL = "https://stellarburgers.education-services.ru/"
EMAIL = "test_testov_5_39459@yandex.ru"
PASSWORD = "Test123456"

def test_constructor_fillings_tab(driver):
    # 1. Открываем главную страницу
    driver.get(URL)

    # 2. Ждём появления раздела «Начинки»
    fillings_tab = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ConstructorLocators.FILLINGS_TAB
        )
    )

    # 3. Нажимаем «Начинки»
    fillings_tab.click()

    # 4. Проверяем, что раздел «Начинки» отображается
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            ConstructorLocators.FILLINGS_TAB
        )
    )

    assert fillings_tab.is_displayed()