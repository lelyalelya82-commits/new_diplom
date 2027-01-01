# Дипломный проект: автотесты API ПоискКино (Кинопоиск)

Проект автоматизации тестирования REST API сервиса ПоискКино (`poiskkino.dev`).

## Технологии
- Python 3.x
- pytest
- requests
- allure-pytest

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Настройка токена

1. Получите бесплатный API-ключ в личном кабинете: https://dashboard.poiskkino.dev
2. Задайте токен через переменную окружения:

**Windows (cmd):**
```cmd
set POISKKINO_TOKEN=ваш_токен
```

**Linux / macOS:**
```bash
export POISKKINO_TOKEN=ваш_токен
```

## Запуск тестов

```bash
pytest test_api_movies.py -v
```

## Формирование отчёта Allure

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Структура проекта
- `config.py` — базовый URL, токен и таймаут
- `conftest.py` — общие фикстуры pytest
- `test_api_movies.py` — API-автотесты (4 позитивных и 3 негативных)
- `requirements.txt` — зависимости проекта![alt text](image.png)
![alt text](image-1.png)
