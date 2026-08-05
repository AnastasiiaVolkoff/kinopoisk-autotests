from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Базовый класс для всех Page Object'ов."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10, poll_frequency=0.5)

    def find_element(self, locator):
        """Находит один элемент с ожиданием его появления."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        """Находит все элементы по локатору без ожидания."""
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """Кликает по элементу с ожиданием его кликабельности."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def input_text(self, locator, text):
        """Вводит текст в поле ввода с предварительной очисткой."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Возвращает текстовое содержимое элемента."""
        return self.find_element(locator).text

    def is_visible(self, locator):
        """Проверяет, видим ли элемент на странице."""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return element.is_displayed()
        except TimeoutException:
            return False
