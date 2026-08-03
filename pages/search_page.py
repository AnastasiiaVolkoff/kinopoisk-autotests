from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.film_page import FilmPage


class SearchPage(BasePage):
    FIRST_FILM = (
        By.CSS_SELECTOR,
        ".search_results .element:first-child a, "
        ".search_results .film-item:first-child a, "
        "[data-tid='SearchResult']:first-child a, "
        "div[class*='search'] a[href*='/film/']"
    )
    NO_RESULTS_MESSAGE = (
        By.XPATH,
        "//*[contains(text(), 'ничего не найдено') or "
        "contains(text(), 'Ничего не найдено') or "
        "contains(text(), 'по вашему запросу ничего не найдено')]"
    )

    def has_results(self) -> bool:
        if self.is_no_results_message_displayed():
            return False
        try:
            self.wait.until(EC.presence_of_element_located(self.FIRST_FILM))
            return True
        except Exception:
            return False

    def is_no_results_message_displayed(self) -> bool:
        try:
            return self.is_visible(self.NO_RESULTS_MESSAGE)
        except Exception:
            return False

    def open_first_film(self) -> FilmPage:
        assert self.has_results(), "Нет результатов поиска"
        self.click(self.FIRST_FILM)
        return FilmPage(self.driver)
