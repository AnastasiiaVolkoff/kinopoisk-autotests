from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.film_page import FilmPage


class SearchPage(BasePage):
    """Страница результатов поиска."""

    FIRST_FILM = (By.CSS_SELECTOR, "a[href*='/film/']")
    NO_RESULTS_MESSAGE = (
        By.XPATH,
        "//*[contains(text(), 'ничего не найдено')]"
    )

    def has_results(self) -> bool:
        """Проверяет, есть ли результаты поиска."""
        if self.is_no_results_message_displayed():
            return False
        try:
            self.wait.until(EC.presence_of_element_located(self.FIRST_FILM))
            return True
        except Exception:
            return False

    def is_no_results_message_displayed(self) -> bool:
        """Проверяет, отображается ли сообщение об отсутствии результатов."""
        try:
            return self.is_visible(self.NO_RESULTS_MESSAGE)
        except Exception:
            return False

    def open_first_film(self) -> FilmPage:
        """Открывает страницу первого найденного фильма."""
        assert self.has_results(), "Нет результатов поиска"
        first_link = self.driver.find_elements(*self.FIRST_FILM)[0]
        first_link.click()
        return FilmPage(self.driver)
