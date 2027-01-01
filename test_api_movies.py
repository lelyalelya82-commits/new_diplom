import allure
import requests

from config import TOKEN


@allure.feature("API ПоискКино")
@allure.story("Поиск фильмов по названию")
@allure.title("Поиск фильма по названию «Аватар»")
def test_search_movie_by_name(
    base_url: str,
    auth_headers: dict[str, str],
    timeout: int,
) -> None:
    """Позитивный тест: поиск фильма по названию."""
    response = requests.get(
        f"{base_url}/v1.5/movie/search",
        params={"query": "Аватар", "limit": 10, "page": 1},
        headers=auth_headers,
        timeout=timeout,
    )
    assert response.status_code == 200
    data = response.json()
    assert "docs" in data
    assert len(data["docs"]) > 0
    assert "id" in data["docs"][0]
    assert "name" in data["docs"][0]


@allure.feature("API ПоискКино")
@allure.story("Получение фильма по ID")
@allure.title("Получение фильма по существующему ID (666)")
def test_get_movie_by_id(
    base_url: str,
    auth_headers: dict[str, str],
    timeout: int,
) -> None:
    """Позитивный тест: получение фильма по ID."""
    response = requests.get(
        f"{base_url}/v1.5/movie/666",
        headers=auth_headers,
        timeout=timeout,
    )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 666
    assert "name" in data


@allure.feature("API ПоискКино")
@allure.story("Универсальный поиск с фильтрами")
@allure.title("Фильтрация фильмов по жанру «драма»")
def test_filter_movies_by_genre(
    base_url: str,
    auth_headers: dict[str, str],
    timeout: int,
) -> None:
    """Позитивный тест: поиск фильмов с фильтром по жанру."""
    response = requests.get(
        f"{base_url}/v1.5/movie",
        params={"genres.name": "драма", "limit": 10, "withCount": "false"},
        headers=auth_headers,
        timeout=timeout,
    )
    assert response.status_code == 200
    data = response.json()
    assert "docs" in data
    assert len(data["docs"]) > 0
    assert "hasNext" in data


@allure.feature("API ПоискКино")
@allure.story("Поиск персон")
@allure.title("Поиск персон: профессия «Актер», сортировка по имени")
def test_search_persons_by_profession(
    base_url: str,
    auth_headers: dict[str, str],
    timeout: int,
) -> None:
    """Позитивный тест: поиск персон по профессии с сортировкой."""
    response = requests.get(
        f"{base_url}/v1.5/person",
        params={
            "limit": 10,
            "withCount": "false",
            "profession.value": "Актер",
            "sortField": "name",
            "sortType": 1,
        },
        headers=auth_headers,
        timeout=timeout,
    )
    assert response.status_code == 200
    data = response.json()
    assert "docs" in data
    assert len(data["docs"]) > 0
    assert "id" in data["docs"][0]


@allure.feature("API ПоискКино")
@allure.story("Негативные проверки авторизации")
@allure.title("Запрос без токена авторизации возвращает 401")
def test_get_movie_without_token(
    base_url: str,
    timeout: int,
) -> None:
    """Негативный тест: запрос без заголовка X-API-KEY."""
    response = requests.get(
        f"{base_url}/v1.5/movie/666",
        headers={"Accept": "application/json"},
        timeout=timeout,
    )
    assert response.status_code == 401
    assert TOKEN not in response.text


@allure.feature("API ПоискКино")
@allure.story("Негативные проверки ID")
@allure.title("Запрос фильма с несуществующим/невалидным ID возвращает 400 или 404")
def test_get_movie_not_found(
    base_url: str,
    auth_headers: dict[str, str],
    timeout: int,
) -> None:
    """Негативный тест: некорректный/несуществующий ID фильма."""
    response = requests.get(
        f"{base_url}/v1.5/movie/999999999",
        headers=auth_headers,
        timeout=timeout,
    )
    assert response.status_code in (400, 404)


@allure.feature("API ПоискКино")
@allure.story("Негативные проверки query-параметров")
@allure.title("Невалидный параметр year возвращает 400")
def test_movie_invalid_year_param(
    base_url: str,
    auth_headers: dict[str, str],
    timeout: int,
) -> None:
    """Негативный тест: невалидный формат query-параметра year."""
    response = requests.get(
        f"{base_url}/v1.5/movie",
        params={"year": "abc"},
        headers=auth_headers,
        timeout=timeout,
    )
    assert response.status_code == 400
