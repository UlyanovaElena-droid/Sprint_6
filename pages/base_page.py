from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def find_element(self, locator, timeout=None):
        """Найти элемент по локатору."""
        if timeout is None:
            timeout = self.timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def click(self, locator):
        """Кликнуть по элементу."""
        element = self.find_element(locator)
        element.click()

    def get_text(self, locator):
        """Получить текст элемента."""
        return self.find_element(locator).text

    def is_element_present(self, locator, timeout=None):
        """Проверить, есть ли элемент на странице."""
        try:
            self.find_element(locator, timeout)
            return True
        except:
            return False 