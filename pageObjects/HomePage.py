from selenium.webdriver.common.by import By


class HomePage():

    register_xpath = "//a[normalize-space()='Register']"
    login_btn_xpath = "//a[normalize-space()='Login']"

    def __init__(self, driver):
        self.driver = driver

    def click_on_register_btn(self):
        self.driver.find_element(By.XPATH, self.register_xpath).click()

    def click_Login_btn(self):
        self.driver.find_element(By.XPATH, self.login_btn_xpath).click()

