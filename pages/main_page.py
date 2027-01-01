from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage:
    """Page Object главной страницы Кинопоиска."""

    URL: str = "https://www.kinopoisk.ru/"

    def __init__(self, driver: WebDriver, timeout: int = 20) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, timeout)

    def open(self) -> "MainPage":
        self.driver.get(self.URL)
        return self

    def get_title(self) -> str:
        return self.driver.title

    def get_url(self) -> str:
        return self.driver.current_url

    def is_logo_displayed(self) -> bool:
        logo = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a[href='/']"))
        )
        return logo.is_displayed()

    def is_search_visible(self) -> bool:
        search = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input[name='text'], input[placeholder*='Поиск'], input[type='search']",
                )
            )
        )
        return search.is_displayed()

    def is_navigation_menu_visible(self) -> bool:
        nav = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "nav, header"))
        )
        return nav.is_displayed()

    def is_footer_visible(self) -> bool:
        footer = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "footer"))
        )
        return footer.is_displayed()
