import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.main_page import MainPage
from pages.search_results_page import SearchResultsPage
from pages.movie_page import MoviePage


@pytest.mark.ui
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
        except TimeoutException:
            pass

    @allure.title("Тест 1: Проверка заголовка главной страницы")
    def test_main_page_title(self) -> None:
        main_page = MainPage(self.driver)
        
        with allure.step("Открыть главную страницу Кинопоиска"):
            main_page.open()
            self.close_ads()

        with allure.step("Проверить, что заголовок страницы содержит 'Кинопоиск'"):
            assert "Кинопоиск" in self.driver.title

    @allure.title("Тест 2: Поиск фильма через строку поиска")
    def test_search_movie(self) -> None:
        main_page = MainPage(self.driver)
        
        with allure.step("Открыть главную страницу и закрыть рекламу"):
            main_page.open()
            self.close_ads()

        with allure.step("Ввести 'Шрэк' в строку поиска и отправить запрос"):
            main_page.search_for("Шрэк")

        with allure.step("Проверить, что на странице появились результаты поиска"):
            assert "Шрэк" in self.driver.page_source

    @allure.title("Тест 3: Проверка перехода в раздел 'Фильмы'")
    def test_go_to_movies_section(self) -> None:
        main_page = MainPage(self.driver)
        
        with allure.step("Открыть главную страницу и закрыть рекламу"):
            main_page.open()
            self.close_ads()

        with allure.step("Кликнуть на ссылку раздела 'Фильмы'"):
            movies_link = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//a[contains(@href, '/lists/categories/movies/1/')]")
                )
            )
            movies_link.click()

        with allure.step("Проверить, что открылась страница 'Фильмы'"):
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "h1"))
            )
            assert "Фильмы" in self.driver.title

    @allure.title("Тест 4: Проверка открытия карточки фильма из поиска")
    def test_open_movie_card(self) -> None:
        main_page = MainPage(self.driver)
        search_page = SearchResultsPage(self.driver)
        movie_page = MoviePage(self.driver)

        with allure.step("Открыть главную страницу и найти фильм 'Шрэк'"):
            main_page.open()
            self.close_ads()
            main_page.search_for("Шрэк")

        with allure.step("Кликнуть на первый результат из выдачи"):
            search_page.click_first_movie()

        with allure.step("Проверить заголовок на странице фильма"):
            assert "Шрэк" in movie_page.get_movie_title()

    @allure.title("Тест 5: Проверка открытия формы авторизации")
    def test_login_button_opens_modal(self) -> None:
        main_page = MainPage(self.driver)
        
        with allure.step("Открыть главную страницу и закрыть рекламу"):
            main_page.open()
            self.close_ads()

        with allure.step("Нажать на кнопку 'Войти'"):
            main_page.click_login()

        with allure.step("Проверить, что появилось поле для ввода телефона"):
            assert main_page.is_phone_input_visible(), "Поле не отображается"
