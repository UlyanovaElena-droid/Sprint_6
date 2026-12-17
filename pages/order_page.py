import allure
from pages.locators import OrderPageLocators
from pages.base_page import BasePage
from selenium.webdriver.common.by import By 

class OrderPage(BasePage): 
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликаю по кнопке заказа")
    def click_order_button(self, button_locator):
        self.click(button_locator)

    @allure.step("Заполняю первую форму заказа")
    def fill_order_form(self, data):
        for field_name, value in data.items():
            if field_name == "metro":
                continue

            locator = OrderPageLocators.FORM_FIELDS[field_name]
            field = self.find_element(locator) 
            field.clear()
            field.send_keys(value)

    @allure.step("Выбираю станцию метро '{station_name}'")
    def select_metro_station(self, station_name):
        metro_input = self.find_element(OrderPageLocators.METRO_INPUT)
        metro_input.clear()
        metro_input.send_keys(station_name)
        self.wait_for_element_presence(OrderPageLocators.METRO_LIST_CONTAINER)
        station_locator = OrderPageLocators.metro_option(station_name)
        station_element = self.find_element(station_locator)
        self.scroll_into_view(station_element)
        station_element.click()
        final_value = metro_input.get_attribute("value")
        if not (station_name.lower() in str(final_value).lower()):
            raise Exception(f"Поле метро очистилось после клика! Текущее value: '{final_value}'") 
        
               
    @allure.step("Нажимаю 'Далее'")
    def click_next_button(self):
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Проверяю, что перешёл на второй шаг ('Про аренду')")
    def is_second_step_displayed(self):
        header_locator = OrderPageLocators.SECOND_STEP_HEADER
        header = self.find_element(header_locator)
        return header.text == "Про аренду"


# ВТОРАЯ СТРАНИЦА

    @allure.step("Выбираю дату доставки: {day}")
    def select_delivery_date(self, day):
        date_input = self.find_element(OrderPageLocators.DATE_INPUT)
        date_input.click()
        day_xpath = OrderPageLocators.DATEPICKER_DAY_TEMPLATE.format(date=day)
        day_locator = (By.XPATH, day_xpath)
        day_element = self.find_element(day_locator)
        day_element.click()

    @allure.step("Выбираю срок аренды: {term}")
    def select_rent_term(self, term):
        dropdown = self.find_element(OrderPageLocators.RENT_TERM_DROPDOWN)
        dropdown.click()
        option_xpath = OrderPageLocators.RENT_TERM_OPTION_TEMPLATE.format(term=term)
        option_locator = (By.XPATH, option_xpath)
        option_element = self.find_element(option_locator)
        option_element.click()


    @allure.step("Выбираю цвет самоката: {color}")
    def select_scooter_color(self, color):
        if color.lower() == "grey":
            checkbox = self.find_element(OrderPageLocators.GREY_CHECKBOX)
        elif color.lower() == "black":
            checkbox = self.find_element(OrderPageLocators.BLACK_CHECKBOX)
        else:
            raise ValueError("Неизвестный цвет. Используйте 'grey' или 'black'.")
        if not checkbox.is_selected():
            checkbox.click()

    @allure.step("Заполняю комментарий: {comment}")
    def fill_comment(self, comment):
        comment_input = self.find_element(OrderPageLocators.COMMENT_INPUT)
        comment_input.clear()
        comment_input.send_keys(comment)

    @allure.step("Подтверждаю заказ")
    def confirm_order(self):
        self.click(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Подтверждаю в модальном окне")
    def confirm_in_modal(self):
        self.click(OrderPageLocators.CONFIRM_BUTTON_IN_MODAL)

    @allure.step("Проверяю, активна ли кнопка 'Заказать'")
    def is_confirm_order_button_active(self):
        try:
            self.find_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)
            return True
        except:
            return False


    @allure.step("Проверяю, появилось ли модальное окно подтверждения")
    def is_confirmation_modal_displayed(self):
        try:
            self.find_element(OrderPageLocators.CONFIRMATION_MODAL_HEADER)
            return True
        except:
            return False

    @allure.step("Проверяю, успешно ли оформлен заказ")
    def is_order_successful(self):
        try:
            self.find_element(OrderPageLocators.VIEW_STATUS_BUTTON)
            return True
        except:
            return False 
        