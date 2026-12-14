# utils/cookie_utils.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.locators import CookieLocators


def accept_cookies(driver, timeout=15):
    wait = WebDriverWait(driver, timeout)
    try:
        btn = wait.until(EC.element_to_be_clickable(CookieLocators.ACCEPT_BUTTON))
        btn.click()

        wait.until(EC.invisibility_of_element_located(CookieLocators.ACCEPT_BUTTON))
    except Exception:
        pass