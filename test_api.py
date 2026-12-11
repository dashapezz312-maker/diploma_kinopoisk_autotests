import allure
import pytest
import requests
from requests import Session


@allure.feature("API ПоискКино")
@allure.story("Позитивные проверки")
class TestPositiveAPI:

    @allure.title("Поиск фильма по названию")
    def test_search_movie(self, api_session: Session) -> None:
        response = api_session.get(
            f"{api_session.base_url}/v1.5/movie/search",
            params={"query": "Шрэк"}
        )

        assert response.status_code == 200, "Статус код должен быть 200"
        data = response.json()
        docs = data.get("docs", [])
        assert len(docs) > 0, "Список фильмов не должен быть пустым"
        assert "Шрэк" in docs[0]["name"]

    @allure.title("Получение фильма по ID")
    def test_get_movie_by_id(self, api_session: Session) -> None:
        movie_id = 430
        url = f"{api_session.base_url}/v1.5/movie/{movie_id}"
        response = api_session.get(url)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == movie_id
        assert "name" in data
        assert "year" in data

    @allure.title("Фильтрация фильмов по жанру и рейтингу")
    def test_filter_movies(self, api_session: Session) -> None:
        params = {"genres.name": "комедия", "rating.imdb": "8-10"}
        response = api_session.get(
            f"{api_session.base_url}/v1.5/movie",
            params=params
        )

        assert response.status_code == 200
        data = response.json()
        assert len(data["docs"]) > 0, "Список фильмов не должен быть пустым"

        rating = data["docs"][0]["rating"].get("imdb")
        assert rating is not None, "У фильма нет рейтинга IMDb"
        assert 8 <= rating <= 10


@allure.feature("API ПоискКино")
@allure.story("Негативные проверки")
class TestNegativeAPI:

    @allure.title("Поиск с пустым параметром query")
    @pytest.mark.parametrize("query_value", [""])
    def test_search_empty_query(
        self, api_session: Session, query_value: str
    ) -> None:
        response = api_session.get(
            f"{api_session.base_url}/v1.5/movie/search",
            params={"query": query_value}
        )

        assert response.status_code == 200, "API обрабатывает пустой запрос"
        data = response.json()
        assert "docs" in data

    @allure.title("Запрос без токена авторизации")
    def test_request_without_token(self) -> None:
        url = "https://api.poiskkino.dev/v1.5/movie/430"
        response = requests.get(url)

        assert response.status_code == 401, "Ожидается статус 401 Unauthorized"
