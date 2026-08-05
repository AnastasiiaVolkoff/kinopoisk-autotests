from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from pages.search_page import SearchPage


class MainPage(BasePage):
    SEARCH_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder*='Фильмы'], input[data-tid='SearchInput']"
    )
    SEARCH_BUTTON = (
        By.CSS_SELECTOR,
        "button[type='submit'], button[data-tid='SearchButton']"
    )

    def search(self, query: str) -> SearchPage:
        self.input_text(self.SEARCH_INPUT, query)
        self.find_element(self.SEARCH_INPUT).send_keys(Keys.RETURN)

        # Ждём смены URL (признак начала поиска)
        self.wait.until(
            lambda d: "search" in d.current_url or "film" in d.current_url
        )

        # Ждём появления ссылки на фильм или сообщения "ничего не найдено"
        self.wait.until(
            lambda d: (
                len(d.find_elements(By.CSS_SELECTOR, "a[href*='/film/']"))
                > 0
                or len(
                    d.find_elements(
                        By.XPATH,
                        "//*[contains(text(), 'ничего не найдено')]"
                    )
                )
                > 0
            )
        )
        return SearchPage(self.driver)
