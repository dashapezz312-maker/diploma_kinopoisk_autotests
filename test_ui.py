import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException


@allure.feature("UI Кинопоиск")
class TestUIKinopoisk:

    @pytest.fixture(autouse=True)
    def setup(self) -> None:
        """Фикстура для запуска и закрытия браузера."""
        options = webdriver.ChromeOptions()
        options.add_argument("--disable-notifications")

        service = Service(executable_path="./chromedriver.exe")
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()
        yield
        self.driver.quit()

    def close_ads(self) -> None:
        """Вспомогательный метод для закрытия рекламных баннеров."""
        try:
            close_btn = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[@aria-label='Закрыть коммуникацию']")
                )
            )
            close_btn.click()
            print("Реклама успешно закрыта!")
        except TimeoutException:
            print("Реклама не найдена, продолжаем.")
        except Exception as e:
            print(f"Ошибка при закрытии рекламы: {e}")

    @allure.title("Тест 1: Проверка заголовка главной страницы")
    def test_main_page_title(self) -> None:
        self.driver.get("https://www.kinopoisk.ru/")
        self.close_ads()

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.NAME, "text"))
        )
        assert "Кинопоиск" in self.driver.title

    @allure.title("Тест 2: Поиск фильма через строку поиска")
    def test_search_movie(self) -> None:
        self.driver.get("https://www.kinopoisk.ru/")
        self.close_ads()

        try:
            search_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.NAME, "text"))
            )
            search_input.click()
            search_input.send_keys("Шрэк")
            search_input.submit()

            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, "//*[contains(text(), 'Шрэк')]")
                )
            )
            assert "Шрэк" in self.driver.page_source
        except TimeoutException:
            self.driver.save_screenshot("kinopoisk_search_failed.png")
            raise

    @allure.title("Тест 3: Проверка перехода в раздел 'Фильмы'")
    def test_go_to_movies_section(self) -> None:
        self.driver.get("https://www.kinopoisk.ru/")
        self.close_ads()

        movies_link = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (
                    (By.XPATH,
                        "//a[contains(@href, '/lists/categories/movies/1/')]")
                )
            )
        )
        movies_link.click()

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        assert "Фильмы" in self.driver.title

    @allure.title("Тест 4: Проверка открытия карточки фильма из поиска")
    def test_open_movie_card(self) -> None:
        self.driver.get("https://www.kinopoisk.ru/")
        self.close_ads()

        search_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.NAME, "text"))
        )
        search_input.click()
        search_input.send_keys("Шрэк")
        search_input.submit()

        first_movie_link = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href, '/film/')]"
                    "[.//span[contains(text(), 'Шрэк')]]",
                )
            )
        )
        first_movie_link.click()

        h1_title = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        assert "Шрэк" in h1_title.text

    @allure.title("Тест 5: Проверка открытия формы авторизации")
    def test_login_button_opens_modal(self) -> None:
        self.driver.get("https://www.kinopoisk.ru/")
        self.close_ads()

        login_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(text(), 'Войти')] | "
                    "//a[contains(text(), 'Войти')]",
                )
            )
        )
        login_btn.click()

        phone_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='tel']"))
        )
        assert phone_input.is_displayed(), "Поле для телефона не отображается"
