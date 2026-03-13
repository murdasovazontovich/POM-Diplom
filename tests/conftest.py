import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from curl import *
from pages.login_user import LoginUser
from pages.main_page import MainPage
from data import *


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )

    elif browser == "firefox":
        driver = webdriver.Firefox()

    else:
        raise ValueError("Browser not supported")

    driver.maximize_window()
    driver.get(main_site)

    yield driver
    driver.quit()


@pytest.fixture
def login(driver):
    login_page = LoginUser(driver)
    main_page = MainPage(driver)
    login_page.click_PA_button()
    login_page.fill_login_form(Data.USER_EMAIL, Data.USER_PASSWORD)
    login_page.click_submit_login()
    main_page.close_modal_if_present()

    yield driver