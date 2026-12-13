from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import UI_URL
from typing import Tuple


class MainPage:
    """Класс для главной страницы Кинопоиска."""

    def __init__(self, driver) -> None:
        self.driver = driver
        # Локаторы
        self.search_input_locator: Tuple[str, str] = (By.NAME, "text")
        self.login_btn_locator: Tuple[str, str] = (
            By.XPATH,
            "//button[contains(text(), 'Войти')] | "
            "//a[contains(text(), 'Войти')]",
        )
        self.phone_input_locator: Tuple[str, str] = (
            By.XPATH,
            "//input[@type='tel']",
        )

    def open(self) -> None:
        """Открыть главную страницу."""
        self.driver.get(UI_URL)

    def search_for(self, query: str) -> None:
        """Ввести поисковый запрос и нажать Enter."""
        search_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.search_input_locator)
        )
        search_input.click()
        search_input.send_keys(query)
        search_input.submit()

    def click_login(self) -> None:
        """Нажать на кнопку 'Войти'."""
        login_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_btn_locator)
        )
        login_btn.click()

    def is_phone_input_visible(self) -> bool:
        """Проверить, отображается ли поле ввода телефона."""
        try:
            phone_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.phone_input_locator)
            )
            return phone_input.is_displayed()
        except Exception:
            return False
