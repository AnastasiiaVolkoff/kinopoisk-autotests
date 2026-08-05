from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class PlayerPage(BasePage):
    """Страница плеера."""

    VIDEO_ELEMENT = (
        By.CSS_SELECTOR,
        "video, .player-container, [data-tid='Player']"
    )
    PLAY_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label='Play'], .play-button, [data-tid='PlayButton']"
    )

    def is_player_loaded(self) -> bool:
        """Проверяет, загрузился ли плеер (видео или iframe)."""
        try:
            self.wait.until(
                EC.presence_of_element_located(self.VIDEO_ELEMENT)
            )
            self.wait.until(EC.element_to_be_clickable(self.PLAY_BUTTON))
            return True
        except Exception:
            try:
                self.driver.find_element(By.TAG_NAME, "iframe")
                return True
            except Exception:
                return False
