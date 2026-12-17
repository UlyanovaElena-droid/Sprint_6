# main_page.py
from pages.base_page import BasePage
import allure
from utils.cookie_utils import accept_cookies


class MainPage(BasePage):  # наследуем от BasePage
    def __init__(self, driver):
        super().__init__(driver) 
        accept_cookies(driver)

    def _normalize_text(self, text):
        return ' '.join(text.lower().split())

    @allure.step("Открываю вопрос и получаю ответ")
    def open_question_and_get_answer(self, question_locator, answer_locator):
        self.scroll_to_bottom()
        question_element = self.find_element(question_locator)
        self.scroll_into_view(question_element)
        self.click(question_locator)  # клик через метод базового класса

        answer_element = self.find_element(answer_locator)
        return self._normalize_text(answer_element.text) 