import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.kinopoisk.ru")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://api.kinopoisk.dev")
    API_TOKEN = os.getenv("API_TOKEN")

    # Для UI тестов — браузер по умолчанию
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
