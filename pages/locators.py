# locators.py
from selenium.webdriver.common.by import By

class CookieLocators:
    ACCEPT_BUTTON = (By.ID, "rcc-confirm-button")

class FaqLocators:
    # Вопрос 1
    Q1 = (By.ID, "accordion__heading-0")
    A1 = (By.ID, "accordion__panel-0")
    # Вопрос 2
    Q2 = (By.ID, "accordion__heading-1")
    A2 = (By.ID, "accordion__panel-1")
    # Вопрос 3
    Q3 = (By.ID, "accordion__heading-2")
    A3 = (By.ID, "accordion__panel-2")
    # Вопрос 4
    Q4 = (By.ID, "accordion__heading-3")
    A4 = (By.ID, "accordion__panel-3")
    # Вопрос 5
    Q5 = (By.ID, "accordion__heading-4")
    A5 = (By.ID, "accordion__panel-4")
    # Вопрос 6
    Q6 = (By.ID, "accordion__heading-5")
    A6 = (By.ID, "accordion__panel-5")
    # Вопрос 7
    Q7 = (By.ID, "accordion__heading-6")
    A7 = (By.ID, "accordion__panel-6")
    # Вопрос 8
    Q8 = (By.ID, "accordion__heading-7")
    A8 = (By.ID, "accordion__panel-7") 

class OrderPageLocators:
    ORDER_BUTTON_TOP = (By.XPATH, "//button[contains(text(), 'Заказать') and not(contains(@class, 'Middle'))]") # верхняя кнопка «Заказать»
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//button[contains(text(), 'Заказать') and contains(@class, 'Middle')]")  # нижняя кнопка «Заказать»
    FORM_FIELDS = {
        "name": (By.CSS_SELECTOR, "input[placeholder='* Имя']"),
        "surname": (By.CSS_SELECTOR, "input[placeholder='* Фамилия']"),
        "address": (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']"),
        "phone": (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']")
    }
    
    # Локатор поля ввода станции метро
    METRO_INPUT = (By.CSS_SELECTOR, "input.select-search__input")
    METRO_LIST_CONTAINER = (By.CSS_SELECTOR, "div.select-search__select")

    @staticmethod
    def metro_option(station_name):
        return (By.XPATH, f"//div[contains(@class, 'select-search__select')]//div[normalize-space(text()) = '{station_name}']")

    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")   # кнопка Далее после заполнения формы заказа

    SECOND_STEP_HEADER = (By.CSS_SELECTOR, "div.Order_Header__BZXOb")
    DATE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
    DATEPICKER_DAY_TEMPLATE = "//div[contains(@class, 'react-datepicker__day') and text()='{date}']"
    RENT_TERM_DROPDOWN = (By.XPATH, "//div[@aria-haspopup='listbox']")
    RENT_TERM_OPTION_TEMPLATE = "//div[contains(@class, 'Dropdown-option') and @role='option' and contains(normalize-space(text()), '{term}')]"
    GREY_CHECKBOX = (By.XPATH, "//label[contains(text(), 'серая безысходность')]/input[@type='checkbox']")
    BLACK_CHECKBOX = (By.XPATH, "//label[contains(text(), 'чёрный жемчуг')]/input[@type='checkbox']")
    COMMENT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
    CONFIRM_ORDER_BUTTON = ( By.XPATH, "//button[contains(text(), 'Заказать') and contains(@class, 'Button_Middle')]" )
    CONFIRMATION_MODAL_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Хотите оформить заказ?')]")
    CONFIRM_BUTTON_IN_MODAL = (By.XPATH, "//button[contains(text(), 'Да')]")
    SUCCESS_ORDER_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")

    VIEW_STATUS_BUTTON = (By.XPATH, "//button[contains(text(), 'Посмотреть статус') and contains(@class, 'Button_Middle')]")

class HeaderLocators:
    """Локаторы для элементов шапки (логотипы) без использования суффиксов"""

    # Логотип Самоката: ищем по href="/" и классу, содержащему "LogoScooter"
    SCOOTER_LOGO = (By.CSS_SELECTOR, "a[href='/'][class*='LogoScooter']")

    # Логотип Яндекса: ищем по target="_blank", href и классу с "LogoYandex"
    YANDEX_LOGO = (By.CSS_SELECTOR, "a[target='_blank'][href='//yandex.ru'][class*='LogoYandex']") 