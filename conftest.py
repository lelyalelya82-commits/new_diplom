from collections.abc import Generator

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver

from config import BASE_URL, TIMEOUT, TOKEN
from pages.main_page import MainPage


@pytest.fixture(scope="session")
def base_url() -> str:
    """Базовый URL API."""
    return BASE_URL


@pytest.fixture(scope="session")
def auth_headers() -> dict[str, str]:
    """Заголовки с токеном для авторизованных запросов."""
    return {
        "X-API-KEY": TOKEN,
        "Accept": "application/json",
    }


@pytest.fixture(scope="session")
def timeout() -> int:
    """Таймаут для HTTP-запросов (секунды)."""
    return TIMEOUT


@pytest.fixture(scope="function")
def driver() -> Generator[WebDriver, None, None]:
    """Запуск Chrome для UI-тестов."""
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)
    yield browser
    browser.quit()


@pytest.fixture(scope="function")
def main_page(driver: WebDriver) -> MainPage:
    """Открытая главная страница как Page Object."""
    return MainPage(driver).open()
