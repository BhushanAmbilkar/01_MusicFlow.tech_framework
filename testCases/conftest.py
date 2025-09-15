
from selenium import webdriver
import pytest


def pytest_addoption(parser):
    parser.addoption("--browser")


@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture()
def setup(browser):
    if browser == "chrome":
        driver = webdriver.Chrome()
        print("Launching the Chrome browser")
    elif browser == "firefox":
        driver = webdriver.Firefox()
        print("Launching the Firefox browser")
    elif browser == "edge":
        driver = webdriver.Edge()
        print("Launching the Edge browser")
    else:
        print(" -- Headless mode -- ")
        option = webdriver.ChromeOptions()
        option.add_argument("headless")
        driver = webdriver.Chrome(options=option)

    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver
