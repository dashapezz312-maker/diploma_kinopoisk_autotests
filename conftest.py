import pytest
import requests
from config import BASE_URL, API_TOKEN


@pytest.fixture(scope="session")
def api_session():
    """Фикстура для создания сессии requests с авторизацией."""
    session = requests.Session()
    session.headers.update({
        "X-API-KEY": API_TOKEN,
        "Content-Type": "application/json"
    })
    session.base_url = BASE_URL
    yield session
    session.close()
