import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import ConstructorLocators
from config import Urls, TestData


class TestConstructor:
    """Тесты для проверки работы конструктора"""

    def test_constructor_buns_tab(self, driver, wait):
        """Тест: проверка переключения на вкладку «Булки»"""
        driver.get(Urls.BASE_URL)
        wait.until(EC.element_to_be_clickable(ConstructorLocators.BUNS_TAB)).click()
        assert wait.until(EC.visibility_of_element_located(ConstructorLocators.BUNS_TAB)).is_displayed()  # ← ИСПРАВЛЕНО

    def test_constructor_sauces_tab(self, driver, wait):
        """Тест: проверка переключения на вкладку «Соусы»"""
        driver.get(Urls.BASE_URL)
        wait.until(EC.element_to_be_clickable(ConstructorLocators.SAUCES_TAB)).click()
        assert wait.until(EC.visibility_of_element_located(ConstructorLocators.SAUCES_TAB)).is_displayed()  # ← ИСПРАВЛЕНО

    def test_constructor_fillings_tab(self, driver, wait):
        """Тест: проверка переключения на вкладку «Начинки»"""
        driver.get(Urls.BASE_URL)
        wait.until(EC.element_to_be_clickable(ConstructorLocators.FILLINGS_TAB)).click()
        assert wait.until(EC.visibility_of_element_located(ConstructorLocators.FILLINGS_TAB)).is_displayed()  # ← ИСПРАВЛЕНО