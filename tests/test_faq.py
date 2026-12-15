# test_faq.py
import pytest
import allure
from pages.main_page import MainPage
from pages.locators import FaqLocators

FAQ_DATA = [
    ("Q1", "A1", ["400 рублей", "оплата курьеру"]),
    ("Q2", "A2", ["один заказ — один самокат", "несколько заказов"]),
    ("Q3", "A3", ["аренда закончится", "оплатите заказ курьеру"]),
    ("Q4", "A4", ["начиная с завтрашнего дня"]),
    ("Q5", "A5", ["пока что нет", "позвонить в поддержку"]),
    ("Q6", "A6", ["полной зарядкой", "восемь суток", "зарядка не понадобится"]),
    ("Q7", "A7", ["штрафа не будет", "все же свои"]),
    ("Q8", "A8", ["обязательно", "всем самокатов"]),
]

@allure.feature("Работа с FAQ")
@allure.story("Проверка содержимого вопросов и ответов")
@pytest.mark.parametrize("q_attr, a_attr, keywords", FAQ_DATA)
def test_faq_expansion(driver, q_attr, a_attr, keywords):
    with allure.step("Открываем главную страницу"):
        main_page = MainPage(driver)

    with allure.step(f"Ищем вопрос {q_attr} и раскрываем его"):
        question_locator = getattr(FaqLocators, q_attr)
        answer_locator = getattr(FaqLocators, a_attr)
        actual_text = main_page.open_question_and_get_answer(question_locator, answer_locator)

    with allure.step(f"Проверяем, что в ответе на вопрос {q_attr} есть все ключевые фразы"):
        missing_keywords = []
        for keyword in keywords:
            if keyword.lower() not in actual_text.lower():
                missing_keywords.append(keyword)

        assert not missing_keywords, (
            f"Ошибка в вопросе {q_attr}:\n"
            f"Не найдены ключевые фразы: {missing_keywords}\n"
            f"Полученный текст: '{actual_text}'"
        ) 
        