from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.locators import OrderPageLocators
from selenium.webdriver.common.by import By 

class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def click_order_button(self, button_locator):
        button = self.wait.until(EC.element_to_be_clickable(button_locator))
        button.click()

    def fill_order_form(self, data):
        for field_name, value in data.items():
            if field_name == "metro":
                continue

            locator = OrderPageLocators.FORM_FIELDS[field_name]
            field = self.wait.until(EC.element_to_be_clickable(locator))
            field.clear()
            field.send_keys(value)

    def select_metro_station(self, station_name):

        metro_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.METRO_INPUT))
        metro_input.clear()
        metro_input.send_keys(station_name)

        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.METRO_LIST_CONTAINER))

        station_locator = OrderPageLocators.metro_option(station_name)

        station_element = self.wait.until(EC.element_to_be_clickable(station_locator))

        self.driver.execute_script("arguments[0].scrollIntoView(true);", station_element)
        station_element.click()

        final_value = metro_input.get_attribute("value")
        if not (station_name.lower() in str(final_value).lower()):
            raise Exception(f"Поле метро очистилось после клика! Текущее value: '{final_value}'")

    def click_next_button(self):
        next_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.NEXT_BUTTON))
        next_button.click()

    def is_second_step_displayed(self):
        header_locator = OrderPageLocators.SECOND_STEP_HEADER
        header = self.wait.until(EC.visibility_of_element_located(header_locator))
        return header.text == "Про аренду"


# ВТОРАЯ СТРАНИЦА

    def select_delivery_date(self, day):
        date_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.DATE_INPUT))
        date_input.click()

        day_xpath = OrderPageLocators.DATEPICKER_DAY_TEMPLATE.format(date=day)
        day_locator = (By.XPATH, day_xpath)

        day_element = self.wait.until(EC.element_to_be_clickable(day_locator))
        day_element.click()

    def select_rent_term(self, term):
        dropdown = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_TERM_DROPDOWN))
        dropdown.click()

        option_xpath = OrderPageLocators.RENT_TERM_OPTION_TEMPLATE.format(term=term)
        option_locator = (By.XPATH, option_xpath)

        option_element = self.wait.until(EC.element_to_be_clickable(option_locator))
        option_element.click()

    def select_scooter_color(self, color):
        if color.lower() == "grey":
            checkbox = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.GREY_CHECKBOX))
        elif color.lower() == "black":
            checkbox = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.BLACK_CHECKBOX))
        else:
            raise ValueError("Неизвестный цвет. Используйте 'grey' или 'black'.")

        if not checkbox.is_selected():
            checkbox.click()

    def fill_comment(self, comment):
        comment_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.COMMENT_INPUT))
        comment_input.clear()
        comment_input.send_keys(comment)

    def confirm_order(self):
        order_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_ORDER_BUTTON))
        order_button.click()

    def confirm_in_modal(self):
        confirm_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_BUTTON_IN_MODAL))
        confirm_button.click()

    def is_confirm_order_button_active(self):
        try:
            self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_ORDER_BUTTON))
            return True
        except:
            return False

    def is_confirmation_modal_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(OrderPageLocators.CONFIRMATION_MODAL_HEADER))
            return True
        except:
            return False


    def is_order_successful(self):
        try:
            self.wait.until(EC.element_to_be_clickable(OrderPageLocators.VIEW_STATUS_BUTTON))
            return True
        except:
            return False 
        