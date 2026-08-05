import re
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FilmPage(BasePage):
    """Страница фильма."""

    TITLE = (By.CSS_SELECTOR, "h1, [data-tid='Title'], [itemprop='name']")
    YEAR = (By.XPATH, "//*[contains(text(), '20') or contains(text(), '19')]")
    RATING_KP = (By.CSS_SELECTOR, "[class*='rating'], [data-tid='Rating']")
    TRAILER_BUTTON = (
        By.CSS_SELECTOR,
        "a[href*='video'], [data-tid='TrailerButton']"
    )

    def get_title(self) -> str:
        """Возвращает название фильма."""
        try:
            return self.get_text(self.TITLE)
        except Exception:
            try:
                return self.driver.find_element(By.TAG_NAME, "h1").text
            except Exception:
                return ""

    def get_year(self) -> str:
        """Находит год выпуска фильма (ищет 4 цифры в тексте страницы)."""
        try:
            body = self.driver.find_element(By.TAG_NAME, "body")
            text = body.text[:1000]
            match = re.search(r'\b(19|20)\d{2}\b', text)
            if match:
                return match.group(0)
        except Exception:
            pass
        return ""

    def open_trailer(self):
        """Открывает страницу с трейлером."""
        self.click(self.TRAILER_BUTTON)
