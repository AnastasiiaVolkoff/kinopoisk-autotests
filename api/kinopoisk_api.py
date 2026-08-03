import requests
from config import Config


class KinopoiskAPI:
    BASE_URL = Config.API_BASE_URL
    HEADERS = {"X-API-KEY": Config.API_TOKEN}

    @classmethod
    def search_movies(cls, query: str, page: int = 1, limit: int = 10):
        url = f"{cls.BASE_URL}/v1.4/movie/search"
        params = {"query": query, "page": page, "limit": limit}
        return requests.get(url, headers=cls.HEADERS, params=params)

    @classmethod
    def get_movie_by_id(cls, movie_id):
        url = f"{cls.BASE_URL}/v1.4/movie/{movie_id}"
        return requests.get(url, headers=cls.HEADERS)

    @classmethod
    def get_seasons(cls, movie_id: int):
        url = f"{cls.BASE_URL}/v1.4/season"
        params = {"movieId": movie_id}
        return requests.get(url, headers=cls.HEADERS, params=params)
