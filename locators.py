from selenium.webdriver.common.by import By

class RegistrationLocators:
    NAME_INPUT = (
        By.NAME, "name"
    )

    EMAIL_INPUT = (
        By.XPATH,
        "//label[text()='Email']/following-sibling::input"
    )

    PASSWORD_INPUT = (
        By.NAME, "Пароль"
    )

    REGISTER_BUTTON = (
        By.XPATH,
        "//button[text()='Зарегистрироваться']"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[normalize-space(.)='Войти']"
    )

    PASSWORD_ERROR = (
        By.XPATH,
        "//p[text()='Некорректный пароль']"
    )

    REGISTRATION_LINK = (
        By.XPATH,
        "//a[text()='Зарегистрироваться']"
    )

    FORGOT_PASSWORD_LINK = (
        By.XPATH,
        "//a[text()='Восстановить пароль']"
    )

      # Ссылка «Войти» на страницах регистрации и восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class MainPageLocators:
    # «Личный Кабинет»
    ACCOUNT_BUTTON = (
        By.XPATH,
        "//a[@href='/account']"
    )

    LOGIN_BUTTON = (
    By.XPATH,
    "//button[normalize-space()='Войти в аккаунт']"
)



class ConstructorLocators:
    # «Конструктор»
    CONSTRUCTOR_LINK = (
        By.XPATH,
        "//a[@href='/']"
    )

   # Логотип Stellar Burgers
    LOGO = (
    By.XPATH,
    "//a[@href='/']"
)

  # Булки
    BUNS_TAB = (
        By.XPATH,
    "//div[.//span[normalize-space()='Булки']]"
)


    # Соусы
    SAUCES_TAB = (
        By.XPATH,
        "//span[normalize-space()='Соусы']"
    )

    # Начинки
    FILLINGS_TAB = (
        By.XPATH,
        "//span[normalize-space()='Начинки']"
    )


class AccountLocators:
    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (
        By.XPATH,
        "//button[@type='button' and normalize-space(.)='Выход']"
    )

    # Дополнительная проверка: текст личного кабинета
    ACCOUNT_TEXT = (
        By.XPATH,
        "//*[contains(normalize-space(), 'Личный кабинет')]"
    )
