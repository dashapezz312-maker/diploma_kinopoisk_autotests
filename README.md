# Дипломный проект: Автотесты для Кинопоиска (API + UI)

Данный проект содержит автоматизированные тесты для проверки функциональности API (на базе открытого API ПоискКино) и UI (веб-сайт Кинопоиск)

## Стек технологий

- Python 3.15
- Pytest
- Requests (для API-тестов)
- Selenium (для UI-тестов)
- Allure (для отчетности)
- Python-dotenv (для работы с переменными окружения)

## Установка и запуск

1. Клонируйте репозиторий:

```bash
git clone <ССЫЛКА_НА_ВАШ_GITHUB>
```

cd diploma_kinopoisk_autotests
2. Создайте и активируйте виртуальное окружение:
python -m venv venv
3. Установите зависимости:
pip install -r requirements.txt
4. Создайте файл .env в корне проекта и добавьте туда ваш токен от API ПоискКино:
API_TOKEN=ваш_токен_из_телеграм_бота
BASE_URL=<https://api.poiskkino.dev>
5. Для работы UI-тестов убедитесь, что в корне проекта лежит файл chromedriver.exe

## Запуск тестов

- Запуск всех тестов:
python -m pytest -v
- Запуск только API-тестов:
python -m pytest tests/test_api.py -v
- Запуск только UI-тестов:
python -m pytest tests/test_ui.py -v

## Генерация Allure-отчета

python -m pytest --alluredir=allure-results
allure serve allure-results
