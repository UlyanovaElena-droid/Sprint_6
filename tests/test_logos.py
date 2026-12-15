# test_logos.py
import pytest
import allure
from constants import BASE_URL, PATH_ORDER
from pages.logo_page import LogoPage

@allure.feature("Навигация")
@allure.story("Работа с логотипами сервиса")
class TestScooterLogo:

    @allure.title("Проверка перехода на главную страницу при клике на логотип Самоката")
    def test_click_scooter_logo_returns_to_main(self, driver):
        logo_page = LogoPage(driver)

        with allure.step("Переходим на страницу заказа"):
            driver.get(BASE_URL + PATH_ORDER)

        with allure.step("Кликаем по логотипу Самоката"):
            logo_page.click_scooter_logo()

        with allure.step("Проверяем, что перешли на главную страницу"):
            assert logo_page.is_on_main_page(), f"Ожидался {BASE_URL}, но получен {driver.current_url}"



@allure.feature("Навигация")
@allure.story("Работа с логотипами сервиса")
class TestYandexLogo:

    @allure.title("Проверка открытия Дзена в новой вкладке при клике на логотип Яндекса")
    def test_click_yandex_logo_opens_dzen_in_new_tab(self, driver):
        logo_page = LogoPage(driver)

        with allure.step("Переходим на страницу заказа"):
            driver.get(BASE_URL + PATH_ORDER)

        with allure.step("Кликаем по логотипу Яндекса и запоминаем исходную вкладку"):
            original_window = logo_page.click_yandex_logo()

        with allure.step("Проверяем, что в новой вкладке открылся Дзен или Яндекс"):
            assert logo_page.is_dzen_opened(), f"Открыт не Дзен/Яндекс: {driver.current_url}"

        with allure.step("Очищаем контекст: закрываем вкладку с Дзеном и возвращаемся на исходную"):
            driver.close()
            driver.switch_to.window(original_window) 
            