import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from config import Config


@pytest.fixture(scope="function")
def driver():
    options = Options()
    if Config.HEADLESS:
        options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-notifications")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.get(Config.BASE_URL)
    driver.maximize_window()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    try:
        close_btn = WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "[data-tid='CloseButton']")
            )
        )
        close_btn.click()
        WebDriverWait(driver, 1).until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, "[data-tid='CloseButton']")
            )
        )
        print("Баннер закрыт")
    except Exception:
        print("Баннер не найден или уже закрыт")

    yield driver
    driver.quit()
    