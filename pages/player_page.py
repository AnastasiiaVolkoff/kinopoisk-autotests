import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class PlayerPage(BasePage):
    VIDEO_ELEMENT = (
        By.CSS_SELECTOR,
        "video, .player-container, [data-tid='Player']"
    )
    PLAY_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label='Play'], .play-button, [data-tid='PlayButton']"
    )

    def is_player_loaded(self) -> bool:
        try:
            self.wait.until(
                EC.presence_of_element_located(self.VIDEO_ELEMENT)
            )
            time.sleep(2)
            return True
        except Exception:
            try:
                self.driver.find_element(By.TAG_NAME, "iframe")
                return True
            except Exception:
                return False
