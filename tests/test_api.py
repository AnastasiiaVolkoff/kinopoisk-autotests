import pytest
import allure
import requests
from api.kinopoisk_api import KinopoiskAPI


@allure.feature("API тесты")
class TestAPI:

    @allure.story("Поиск")
    @allure.title("Поиск фильма по ключевому слову (позитивный)")
    @pytest.mark.api
    @pytest.mark.smoke
    def test_search_by_keyword(self):
        with allure.step("Отправить запрос поиска 'Аватар'"):
            response = KinopoiskAPI.search_movies("Аватар")
        with allure.step("Проверить статус 200"):
            assert response.status_code == 200, (
                f"Ожидался 200, получен {response.status_code}"
            )
        with allure.step("Проверить, что есть поле docs и это массив"):
            data = response.json()
            assert "docs" in data, "Поле docs отсутствует"
            assert isinstance(data["docs"], list), "docs не массив"
            assert len(data["docs"]) > 0, "Нет фильмов в выдаче"

    @allure.story("Фильм по ID")
    @allure.title("Получение фильма по ID 251733")
    @pytest.mark.api
    def test_get_movie_by_id(self):
        with allure.step("Отправить запрос на /v1.4/movie/251733"):
            response = KinopoiskAPI.get_movie_by_id(251733)
        with allure.step("Проверить статус 200"):
            assert response.status_code == 200
        with allure.step("Проверить название 'Аватар'"):
            data = response.json()
            assert data["name"] == "Аватар", "Название не совпадает"
            assert data["id"] == 251733, "ID не совпадает"

    @allure.story("Сезоны")
    @allure.title("Получение сезонов по ID фильма")
    @pytest.mark.api
    def test_get_seasons(self):
        with allure.step("Отправить запрос на сезоны для фильма 738"):
            response = KinopoiskAPI.get_seasons(738)
        with allure.step("Проверить статус 200"):
            assert response.status_code == 200
        with allure.step("Проверить поле docs"):
            data = response.json()
            assert "docs" in data, "Поле docs отсутствует"

    @allure.story("Негативные сценарии")
    @allure.title("Запрос с неверным токеном (ожидается 401)")
    @pytest.mark.api
    def test_invalid_token(self):
        with allure.step("Отправить запрос с неверным токеном"):
            original_token = KinopoiskAPI.HEADERS.get("X-API-KEY")
            KinopoiskAPI.HEADERS["X-API-KEY"] = "invalid_token_12345"
            response = KinopoiskAPI.search_movies("Аватар")
            KinopoiskAPI.HEADERS["X-API-KEY"] = original_token
        with allure.step("Проверить статус 401"):
            assert response.status_code == 401, (
                f"Ожидался 401, получен {response.status_code}"
            )

    @allure.story("Негативные сценарии")
    @allure.title("Поиск без параметра query (известный баг)")
    @pytest.mark.api
    @pytest.mark.xfail(reason="Известный баг: API возвращает 200 вместо 400")
    def test_missing_query(self):
        with allure.step("Отправить запрос без query"):
            url = f"{KinopoiskAPI.BASE_URL}/v1.4/movie/search"
            response = requests.get(url, headers=KinopoiskAPI.HEADERS)
        with allure.step("Проверить статус 400 (ожидаем)"):
            assert response.status_code == 400, (
                f"Ожидался 400, получен {response.status_code}"
            )

    @allure.story("Негативные сценарии")
    @allure.title("Некорректный формат ID (abc)")
    @pytest.mark.api
    def test_invalid_id_format(self):
        with allure.step("Отправить запрос с ID=abc"):
            response = KinopoiskAPI.get_movie_by_id("abc")
        with allure.step("Проверить статус 400"):
            assert response.status_code == 400, (
                f"Ожидался 400, получен {response.status_code}"
            )
        with allure.step("Проверить наличие сообщения об ошибке"):
            data = response.json()
            assert "message" in data, "Нет поля message"

    @allure.story("Негативные сценарии")
    @allure.title("Нулевой ID фильма (0)")
    @pytest.mark.api
    def test_zero_id(self):
        with allure.step("Отправить запрос с ID=0"):
            response = KinopoiskAPI.get_movie_by_id(0)
        with allure.step("Проверить статус 400"):
            assert response.status_code == 400, (
                f"Ожидался 400, получен {response.status_code}"
            )
        with allure.step("Проверить сообщение об ошибке"):
            data = response.json()
            assert "message" in data

    @allure.story("Негативные сценарии")
    @allure.title("Отрицательный ID фильма (-5)")
    @pytest.mark.api
    def test_negative_id(self):
        with allure.step("Отправить запрос с ID=-5"):
            response = KinopoiskAPI.get_movie_by_id(-5)
        with allure.step("Проверить статус 400"):
            assert response.status_code == 400, (
                f"Ожидался 400, получен {response.status_code}"
            )
        with allure.step("Проверить сообщение об ошибке"):
            data = response.json()
            assert "message" in data

    @allure.story("Негативные сценарии")
    @allure.title("Некорректное значение limit=0")
    @pytest.mark.api
    def test_limit_zero(self):
        with allure.step("Отправить запрос с limit=0"):
            url = f"{KinopoiskAPI.BASE_URL}/v1.4/movie/search"
            params = {"query": "Аватар", "limit": 0}
            response = requests.get(
                url, headers=KinopoiskAPI.HEADERS, params=params
            )
        with allure.step("Проверить статус 400"):
            assert response.status_code == 400, (
                f"Ожидался 400, получен {response.status_code}"
            )
        with allure.step("Проверить сообщение об ошибке"):
            data = response.json()
            assert "message" in data
