import time

from pageObjects.HomePage import HomePage
from utilities.readConfigurations import ReadConfiguration
from utilities.customLogger import LogGenerator
from pageObjects.LoginPage_objects import Login_Page
import pytest



class Test_002_Login_page:

    baseURL = ReadConfiguration.get_url()
    log = LogGenerator.loggen()
    user = ReadConfiguration.get_username()
    password = ReadConfiguration.get_password()


    def test_login(self, setup):
        self.log.info(" ----- Test_002_login Started ----- ")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp = HomePage(self.driver)
        self.hp.click_Login_btn()

        self.lp = Login_Page(self.driver)
        self.lp.enter_username(self.user)
        self.lp.enter_password(self.password)
        self.lp.click_login_button()
        time.sleep(5)
        self.driver.close()
        self.log.info(" ----- Test_002_login End ------ ")

