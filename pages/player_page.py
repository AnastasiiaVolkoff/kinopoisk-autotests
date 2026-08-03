from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time


class PlayerPage(BasePage):
    # Селекторы для проверки загрузки плеера
    VIDEO_ELEMENT = (By.CSS_SELECTOR, "video, .player-container, [data-tid='Player']")
    PLAY_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Play'], .play-button, [data-tid='PlayButton']")

    def is_player_loaded(self) -> bool:
        """Проверяет, загрузился ли плеер"""
        try:
            # Ждём появления видеоэлемента
            self.wait.until(EC.presence_of_element_located(self.VIDEO_ELEMENT))
            # Даём время на подгрузку
            time.sleep(2)
            return True
        except:
            # Если не нашли, пробуем проверить наличие iframe (например, YouTube)
            try:
                iframe = self.driver.find_element(By.TAG_NAME, "iframe")
                return True
            except:
                return False
