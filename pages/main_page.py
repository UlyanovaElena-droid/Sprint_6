# main_page.py
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.cookie_utils import accept_cookies


class MainPage(BasePage):  # наследуем от BasePage
    def __init__(self, driver):
        super().__init__(driver) 
        accept_cookies(driver)

    def _normalize_text(self, text):
        return ' '.join(text.lower().split())

    def open_question_and_get_answer(self, question_locator, answer_locator):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        question_element = self.find_element(question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", question_element)
        self.click(question_locator)  # клик через метод базового класса

        # Ждём появления ответа через метод find_element
        answer_element = self.find_element(answer_locator)
        return self._normalize_text(answer_element.text) 