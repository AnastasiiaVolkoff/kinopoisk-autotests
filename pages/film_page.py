import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class FilmPage(BasePage):
    # Расширенный список селекторов для названия
    TITLE_SELECTORS = [
        (By.CSS_SELECTOR, "h1 span[itemprop='name']"),
        (By.CSS_SELECTOR, "h1[data-tid='Title']"),
        (By.CSS_SELECTOR, "h1"),
        (By.XPATH, "//h1[contains(@class, 'title')]"),
        (By.XPATH, "//div[contains(@class, 'film-title')]//h1"),
        (By.XPATH, "//span[contains(@itemprop, 'name')]"),
    ]

    # Селекторы для года
    YEAR_SELECTORS = [
        (By.CSS_SELECTOR, "[itemprop='datePublished']"),
        (By.CSS_SELECTOR, "[data-tid='Year']"),
        (By.CSS_SELECTOR, ".styles_year__"),
        (By.XPATH, "//span[contains(text(), '20') or contains(text(), '19')]"),
    ]

    RATING_KP = (By.CSS_SELECTOR, "span[class*='rating'], [data-tid='Rating']")
    WATCH_BUTTON = (By.CSS_SELECTOR, "a[href*='watch'], [data-tid='WatchButton']")
    TRAILER_BUTTON = (By.CSS_SELECTOR, "a[href*='video'], [data-tid='TrailerButton']")
    DESCRIPTION = (By.CSS_SELECTOR, "div[itemprop='description'], [data-tid='Description']")

    def get_title(self) -> str:
        """Пытается найти название фильма по нескольким селекторам"""
        for locator in self.TITLE_SELECTORS:
            try:
                element = self.wait.until(EC.presence_of_element_located(locator))
                text = element.text.strip()
                if text:
                    return text
            except:
                continue
        # Если ничего не найдено, возвращаем пустую строку
        return ""

    def get_year(self) -> str:
        """Пытается найти год фильма"""
        for locator in self.YEAR_SELECTORS:
            try:
                element = self.driver.find_element(*locator)
                text = element.text
                # Извлекаем 4 цифры (год)
                match = re.search(r'\b(19|20)\d{2}\b', text)
                if match:
                    return match.group(0)
            except:
                continue
        # Если не нашли, пробуем искать любой год в теле страницы
        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text[:1500]
            match = re.search(r'\b(19|20)\d{2}\b', body_text)
            if match:
                return match.group(0)
        except:
            pass
        return ""

    def get_rating(self) -> str:
        return self.get_text(self.RATING_KP)

    def open_trailer(self):
        self.click(self.TRAILER_BUTTON)

    def is_watch_button_visible(self) -> bool:
        return self.is_visible(self.WATCH_BUTTON)
