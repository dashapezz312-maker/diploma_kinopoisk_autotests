from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Tuple


class SearchResultsPage:
    """Класс для страницы результатов поиска"""

    def __init__(self, driver) -> None:
        self.driver = driver
        self.movie_link_locator: Tuple[str, str] = (
            By.XPATH,
            "//a[contains(@href, '/film/')][.//span[contains(text(), 'Шрэк')]]",
        )

    def click_first_movie(self) -> None:
        """Кликнуть на первый найденный фильм из списка"""
        first_movie = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.movie_link_locator)
        )
        first_movie.click()
