import os
from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from utilities.readConfigurations import ReadConfiguration
from utilities.customLogger import LogGenerator
from utilities.randomeString import random_string_generator
import pytest

class Test_001_Account_Registration:

    url = ReadConfiguration.get_url()
    log = LogGenerator.loggen()

    def test_account_reg(self,setup):
        self.log.info(" ----- Test_001_AccountRegistration started ----- ")
        self.driver = setup
        self.driver.get(self.url)
        self.log.info("Launching application")
        self.driver.maximize_window()

        self.hp = HomePage(self.driver)
        self.log.info("clicking register")
        self.hp.click_on_register_btn()

        self.log.info("customer details for registration")
        self.regp = AccountRegistrationPage(self.driver)
        self.regp.enter_full_name(" maddy john ")
        self.email = random_string_generator() + '@gmail.com'
        self.regp.enter_email(self.email)
        self.regp.enter_phoneNumber("6565656565")
        self.regp.enter_password("abcxyz")
        self.regp.enter_confirm_password("abcxyz")
        self.regp.enter_referral_code("abc123")
        self.regp.select_free_access()
        self.regp.click_register_button()

        self.targetpage = self.regp.registration_failed()
        if self.targetpage == True:
            self.driver.save_screenshot(os.path.abspath(os.curdir) + "\\screenshots\\" + "registration_failed.png")
            self.driver.close()
            assert False
        else:
            self.driver.close()
            assert True

        self.log.info(" ----- Test_001_AccountRegistration finished ----- ")


