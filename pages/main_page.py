import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from pages.search_page import SearchPage


class MainPage(BasePage):
    # Универсальные селекторы для поля поиска и кнопки
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Фильмы'], input[data-tid='SearchInput']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], button[data-tid='SearchButton']")

    def search(self, query: str) -> SearchPage:
        # Вводим текст
        self.input_text(self.SEARCH_INPUT, query)
        # Нажимаем Enter — это надёжнее, чем клик по кнопке
        self.find_element(self.SEARCH_INPUT).send_keys(Keys.RETURN)

        # Ждём, пока URL изменится (поиск произошёл)
        self.wait.until(lambda d: "search" in d.current_url or "film" in d.current_url)
        # Даём ещё немного времени для подгрузки контента
        time.sleep(2)

        return SearchPage(self.driver)
