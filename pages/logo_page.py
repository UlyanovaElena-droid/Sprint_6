# logo_page.py
from pages.base_page import BasePage
from constants import BASE_URL
from pages.locators import HeaderLocators


class LogoPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_scooter_logo(self):
        self.click(HeaderLocators.SCOOTER_LOGO) # используем метод из BasePage 
        self.wait.until(lambda d: d.current_url.startswith(BASE_URL))

    def is_on_main_page(self):
        return self.driver.current_url.startswith(BASE_URL)

    def click_yandex_logo(self):
        original_window = self.driver.current_window_handle
        
        # 1. Клик (уже ждёт появления кнопки внутри BasePage)
        self.click(HeaderLocators.YANDEX_LOGO)
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])
            
        return original_window

    def is_dzen_opened(self):
        current_url = self.driver.current_url
        return "yandex.ru" in current_url or "dzen.ru" in current_url 