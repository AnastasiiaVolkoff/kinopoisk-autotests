import re
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FilmPage(BasePage):
    TITLE = (
        By.CSS_SELECTOR,
        "h1 span[itemprop='name'], h1[data-tid='Title']"
    )
    YEAR = (
        By.XPATH,
        "//*[contains(text(), '20') or contains(text(), '19')]"
    )
    RATING_KP = (
        By.CSS_SELECTOR,
        "span[class*='rating'], [data-tid='Rating']"
    )
    WATCH_BUTTON = (
        By.CSS_SELECTOR,
        "a[href*='watch'], [data-tid='WatchButton']"
    )
    TRAILER_BUTTON = (
        By.CSS_SELECTOR,
        "a[href*='video'], [data-tid='TrailerButton']"
    )
    DESCRIPTION = (
        By.CSS_SELECTOR,
        "div[itemprop='description'], [data-tid='Description']"
    )

    def get_title(self) -> str:
        return self.get_text(self.TITLE)

    def get_year(self) -> str:
        try:
            year_elem = self.driver.find_element(
                By.CSS_SELECTOR, "[class*='year']"
            )
            text = year_elem.text
            match = re.search(r'\b(19|20)\d{2}\b', text)
            if match:
                return match.group(0)
        except Exception:
            pass

        try:
            year_elem = self.driver.find_element(
                By.CSS_SELECTOR, "[itemprop='datePublished']"
            )
            text = year_elem.text
            match = re.search(r'\b(19|20)\d{2}\b', text)
            if match:
                return match.group(0)
        except Exception:
            pass

        try:
            body = self.driver.find_element(By.TAG_NAME, "body")
            text = body.text[:1000]
            match = re.search(r'\b(19|20)\d{2}\b', text)
            if match:
                return match.group(0)
        except Exception:
            pass

        return ""

    def get_rating(self) -> str:
        return self.get_text(self.RATING_KP)

    def open_trailer(self):
        self.click(self.TRAILER_BUTTON)

    def is_watch_button_visible(self) -> bool:
        return self.is_visible(self.WATCH_BUTTON)
