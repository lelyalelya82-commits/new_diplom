import allure
from pages.main_page import MainPage


@allure.feature("UI Кинопоиск")
@allure.story("Главная страница")
@allure.title("Открытие главной страницы и проверка заголовка")
def test_main_page_opens(main_page: MainPage) -> None:
    assert "Кинопоиск" in main_page.get_title()


@allure.feature("UI Кинопоиск")
@allure.story("Главная страница")
@allure.title("Логотип отображается на главной странице")
def test_logo_is_displayed(main_page: MainPage) -> None:
    assert main_page.is_logo_displayed()


@allure.feature("UI Кинопоиск")
@allure.story("Поиск")
@allure.title("Поисковая строка отображается на главной странице")
def test_search_input_visible(main_page: MainPage) -> None:
    assert main_page.is_search_visible()


@allure.feature("UI Кинопоиск")
@allure.story("Навигация")
@allure.title("Навигационное меню отображается")
def test_navigation_menu_visible(main_page: MainPage) -> None:
    assert main_page.is_navigation_menu_visible()


@allure.feature("UI Кинопоиск")
@allure.story("Главная страница")
@allure.title("Футер страницы присутствует")
def test_footer_visible(main_page: MainPage) -> None:
    assert main_page.is_footer_visible()
