# conftest.py

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from constants import BASE_URL
from utils.cookie_utils import accept_cookies

@pytest.fixture
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.get(BASE_URL)
    accept_cookies(driver)

    yield driver
    driver.quit() 
