# main_page.py

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.cookie_utils import accept_cookies


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        accept_cookies(driver)

    def _normalize_text(self, text):
        return ' '.join(text.lower().split())

    def open_question_and_get_answer(self, question_locator, answer_locator):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        question_element = self.wait.until(EC.element_to_be_clickable(question_locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", question_element)

        question_element.click()

        answer_element = self.wait.until(EC.visibility_of_element_located(answer_locator))

        return self._normalize_text(answer_element.text) 