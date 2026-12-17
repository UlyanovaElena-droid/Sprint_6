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
        return self.wait.until(EC.presence_of_element_located(locator))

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
            if timeout is None:
                timeout = self.timeout
            temp_wait = WebDriverWait(self.driver, timeout)
            temp_wait.until(EC.presence_of_element_located(locator))
            return True
        except:
            return False 

    def scroll_to_top(self):
        """Скроллируем страницу вверх."""
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_to_bottom(self):
        """Скроллируем страницу вниз."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_into_view(self, element):
        """Прокручиваем элемент в зону видимости."""
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element) 

    def wait_for_element_presence(self, locator, timeout=None):
        """Ждет появления элемента. Инкапсулирует логику ожидания."""
        if timeout is None:
            timeout = self.timeout
        return WebDriverWait(self.driver, timeout).until(lambda d: self.is_element_present(locator)) 
    
    def find_station_by_name(self, container_locator, station_name):
        """Ищет станцию по имени в контейнере списка. Более надёжный поиск."""
        self.wait_for_element_presence(container_locator)  # ждём появления контейнера
        xpath = f"//*[contains(normalize-space(text()), '{station_name.strip()}')]"
        return self.find_element((By.XPATH, xpath)) 

