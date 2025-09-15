from selenium.webdriver.common.by import By


class Login_Page():

    email_xpath = "//input[@id='email']"
    password_xpath = "//input[@id='password']"
    login_btn_xpath = "//button[normalize-space()='Login']"


    def __init__(self, driver):
        self.driver = driver


    def enter_username(self, username):
        self.driver.find_element(By.XPATH, self.email_xpath).clear()
        self.driver.find_element(By.XPATH, self.email_xpath).send_keys()

    def enter_password(self, password):
        self.driver.find_element(By.XPATH, self.password_xpath).clear()
        self.driver.find_element(By.XPATH, self.password_xpath).send_keys()

    def click_login_button(self):
        self.driver.find_element(By.XPATH, self.login_btn_xpath).click()


