import pytest
import allure
from pages.order_page import OrderPage
from pages.locators import OrderPageLocators
from constants import BASE_URL

@allure.feature("Оформление заказа")
@allure.story("Полный флоу заказа самоката (позитивный сценарий)")
@pytest.mark.parametrize("test_data, use_top_button", [
    (
        {
            "name": "Васятко",
            "surname": "Петров",
            "address": "ул. Ленина, 1",
            "phone": "+79991234567",
            "metro": "Сокольники", 
            "delivery_date": "3",
            "rent_term": "трое суток",
            "color": "grey",
            "comment": "Оставьте у двери, пожалуйста"
        },
        True
    ),
    (
        {
            "name": "Лукерья",
            "surname": "Смирнова",
            "address": "пр. Мира, 10",
            "phone": "+79999876543",
            "metro": "ВДНХ",
            "delivery_date": "5",
            "rent_term": "пятеро суток",
            "color": "black",
            "comment": "Звоните перед приездом"
        }, 
        False
    )
])
def test_order_first_step(driver, test_data, use_top_button):
    """
    Тест проверяет заказ самоката через верхнюю и нижнюю кнопки.
    """
    with allure.step("1. Переход на главную страницу и инициализация страницы заказа"):
        driver.get(BASE_URL)
        page = OrderPage(driver)

    with allure.step("2. Выбор точки входа в заказ (кнопка вверху или внизу)"):
        if use_top_button:
            button_locator = OrderPageLocators.ORDER_BUTTON_TOP
            entry_point = "Верхняя кнопка"
        else:
            button_locator = OrderPageLocators.ORDER_BUTTON_BOTTOM
            entry_point = "Нижняя кнопка"
        
        allure.attach(entry_point, name="Точка входа", attachment_type=allure.attachment_type.TEXT)
        page.click_order_button(button_locator)

    with allure.step("3. Заполнение первой формы заказа (данные клиента и метро)"):
        first_step_data = {
            "name": test_data["name"],
            "surname": test_data["surname"],
            "address": test_data["address"],
            "phone": test_data["phone"],
            "metro": test_data["metro"]
        }
        page.fill_order_form(first_step_data)
        page.select_metro_station(test_data["metro"])
        page.click_next_button()

    with allure.step("4. Проверка перехода на второй шаг ('Про аренду')"):
        assert page.is_second_step_displayed(), "Не перешли на второй шаг заказа — заголовок 'Про аренду' не найден" 

    with allure.step("5. Заполнение второй формы (дата, срок, цвет, комментарий)"):
        page.select_delivery_date(test_data["delivery_date"])
        page.select_rent_term(test_data["rent_term"])
        page.select_scooter_color(test_data["color"])
        page.fill_comment(test_data["comment"])

    with allure.step("6. Подтверждение заказа и обработка модальных окон"):
        page.confirm_order()
        assert page.is_confirm_order_button_active(), "Кнопка 'Заказать' на втором шаге была неактивна"
        page.confirm_in_modal()

    with allure.step("7. Финальная проверка: заказ успешно оформлен"):
        assert page.is_order_successful(), "Заказ не оформлен успешно: кнопка 'Посмотреть статус' не появилась" 