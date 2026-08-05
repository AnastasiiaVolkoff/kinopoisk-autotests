import requests
from config import Config


class KinopoiskAPI:
    """Клиент для работы с API Кинопоиска."""

    BASE_URL = Config.API_BASE_URL
    HEADERS = {"X-API-KEY": Config.API_TOKEN}

    @classmethod
    def search_movies(cls, query: str, page: int = 1, limit: int = 10) -> requests.Response:
        """
        Выполняет поиск фильмов по ключевому слову.

        Args:
            query: поисковый запрос
            page: номер страницы
            limit: количество результатов на странице

        Returns:
            requests.Response: объект ответа
        """
        url = f"{cls.BASE_URL}/v1.4/movie/search"
        params = {"query": query, "page": page, "limit": limit}
        return requests.get(url, headers=cls.HEADERS, params=params)

    @classmethod
    def get_movie_by_id(cls, movie_id) -> requests.Response:
        """
        Получает информацию о фильме по его ID.

        Args:
            movie_id: числовой идентификатор фильма

        Returns:
            requests.Response
        """
        url = f"{cls.BASE_URL}/v1.4/movie/{movie_id}"
        return requests.get(url, headers=cls.HEADERS)

    @classmethod
    def get_seasons(cls, movie_id: int) -> requests.Response:
        """
        Получает список сезонов для фильма (сериала).

        Args:
            movie_id: числовой идентификатор фильма

        Returns:
            requests.Response
        """
        url = f"{cls.BASE_URL}/v1.4/season"
        params = {"movieId": movie_id}
        return requests.get(url, headers=cls.HEADERS, params=params)
