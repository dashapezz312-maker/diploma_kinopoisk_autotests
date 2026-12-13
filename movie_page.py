from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Tuple


class MoviePage:
    """Класс для страницы фильма"""

    def __init__(self, driver) -> None:
        self.driver = driver
        self.h1_title_locator: Tuple[str, str] = (By.TAG_NAME, "h1")

    def get_movie_title(self) -> str:
        """Получить заголовок фильма (h1)"""
        h1_title = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.h1_title_locator)
        )
        return h1_title.text
