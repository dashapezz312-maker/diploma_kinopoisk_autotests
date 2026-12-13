import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://api.poiskkino.dev")
API_TOKEN = os.getenv("API_TOKEN")

UI_URL = "https://www.kinopoisk.ru/"
