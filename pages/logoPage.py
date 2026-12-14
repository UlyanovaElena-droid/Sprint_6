from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from constants import BASE_URL
from pages.locators import HeaderLocators

class LogoPage:
    """Page Object для работы с логотипами в шапке"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_scooter_logo(self):
  
        scooter_logo = self.wait.until(EC.element_to_be_clickable(HeaderLocators.SCOOTER_LOGO))
        scooter_logo.click()
        self.wait.until(lambda d: d.current_url == BASE_URL)

    def click_yandex_logo(self):

        yandex_logo = self.wait.until(EC.element_to_be_clickable(HeaderLocators.YANDEX_LOGO))

        original_window = self.driver.current_window_handle
        original_tabs_count = len(self.driver.window_handles)

        yandex_logo.click()

        self.wait.until(lambda d: len(d.window_handles) > original_tabs_count)

        self.driver.switch_to.window(self.driver.window_handles[-1])

        self.wait.until(lambda d: "yandex.ru" in d.current_url or "dzen.ru" in d.current_url)

        return original_window  # Возвращаем handle исходной вкладки для очистки

    def is_on_main_page(self):

        return self.driver.current_url == BASE_URL

    def is_dzen_opened(self):

        current_url = self.driver.current_url
        return "yandex.ru" in current_url or "dzen.ru" in current_url