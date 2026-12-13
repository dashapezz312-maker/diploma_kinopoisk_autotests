import allure
import pytest
import requests
from requests import Session


@pytest.mark.api
@allure.feature("API ПоискКино")
@allure.story("Позитивные проверки")
class TestPositiveAPI:

    @allure.title("Поиск фильма по названию")
    def test_search_movie(self, api_session: Session) -> None:
        with allure.step("Отправить GET-запрос на поиск фильма 'Шрэк'"):
            response = api_session.get(
                f"{api_session.base_url}/v1.5/movie/search",
                params={"query": "Шрэк"}
            )

        with allure.step("Проверить статус-код ответа (200)"):
            assert response.status_code == 200, "Статус код должен быть 200"

        with allure.step("Проверить, что в ответе есть найденный фильм"):
            data = response.json()
            docs = data.get("docs", [])
            assert len(docs) > 0, "Список фильмов не должен быть пустым"
            assert "Шрэк" in docs[0]["name"]

    @allure.title("Получение фильма по ID")
    def test_get_movie_by_id(self, api_session: Session) -> None:
        with allure.step("Отправить GET-запрос на получение фильма по ID (430)"):
            movie_id = 430
            url = f"{api_session.base_url}/v1.5/movie/{movie_id}"
            response = api_session.get(url)

        with allure.step("Проверить статус-код ответа (200)"):
            assert response.status_code == 200

        with allure.step("Проверить структуру и данные ответа"):
            data = response.json()
            assert data["id"] == movie_id
            assert "name" in data
            assert "year" in data

    @allure.title("Фильтрация фильмов по жанру и рейтингу")
    def test_filter_movies(self, api_session: Session) -> None:
        with allure.step("Отправить GET-запрос с фильтрацией"):
            params = {"genres.name": "комедия", "rating.imdb": "8-10"}
            response = api_session.get(
                f"{api_session.base_url}/v1.5/movie",
                params=params
            )

        with allure.step("Проверить статус-код ответа (200)"):
            assert response.status_code == 200

        with allure.step("Проверить, что рейтинг в диапазоне"):
            data = response.json()
            assert len(data["docs"]) > 0, "Список фильмов не должен быть пустым"

            rating = data["docs"][0]["rating"].get("imdb")
            assert rating is not None, "У фильма нет рейтинга IMDb"
            assert 8 <= rating <= 10


@pytest.mark.api
@allure.feature("API ПоискКино")
@allure.story("Негативные проверки")
class TestNegativeAPI:

    @allure.title("Поиск с пустым параметром query")
    @pytest.mark.parametrize("query_value", [""])
    def test_search_empty_query(
        self, api_session: Session, query_value: str
    ) -> None:
        with allure.step("Отправить GET-запрос с пустым query"):
            response = api_session.get(
                f"{api_session.base_url}/v1.5/movie/search",
                params={"query": query_value}
            )

        with allure.step("Проверить обработку пустого запроса"):
            assert response.status_code == 200, "API обрабатывает пустой запрос"
            data = response.json()
            assert "docs" in data

    @allure.title("Запрос без токена авторизации")
    def test_request_without_token(self) -> None:
        with allure.step("Отправить запрос без заголовка авторизации"):
            url = "https://api.poiskkino.dev/v1.5/movie/430"
            response = requests.get(url)

        with allure.step("Проверить ошибку 401"):
            assert response.status_code == 401, "Ожидается статус 401"
