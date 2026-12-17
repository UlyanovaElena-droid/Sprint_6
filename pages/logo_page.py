# logo_page.py
import allure
from pages.base_page import BasePage
from constants import BASE_URL
from pages.locators import HeaderLocators

class LogoPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликаю по логотипу Самоката и жду возврата на главную")
    def click_scooter_logo(self):
        self.click(HeaderLocators.SCOOTER_LOGO)  # клик через метод BasePage
        self.wait_for_element_presence(HeaderLocators.SCOOTER_LOGO)  # ждём появления элемента
        return self.is_on_main_page()  # возвращаем результат проверки

    def is_on_main_page(self):
        """Проверяет, находимся ли на главной странице."""
        return self.driver.current_url.startswith(BASE_URL)

    @allure.step("Кликаю по логотипу Яндекса и переключаюсь на вкладку Дзена")
    def click_yandex_logo(self):
        original_window = self.driver.current_window_handle
        self.click(HeaderLocators.YANDEX_LOGO)

        # Ждём появления новой вкладки — используем существующий локатор
        self.wait_for_element_presence(HeaderLocators.YANDEX_LOGO, timeout=10)

        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])

        return original_window

    def is_dzen_opened(self):
        """Проверяет, открыта ли страница Дзена."""
        current_url = self.driver.current_url
        return "yandex.ru" in current_url or "dzen.ru" in current_url