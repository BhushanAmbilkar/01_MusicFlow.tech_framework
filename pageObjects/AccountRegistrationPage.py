from selenium.webdriver.common.by import By

class AccountRegistrationPage():

    full_name_xpath = "//input[@placeholder='Full Name']"
    email_xpath = "//input[@placeholder='Email']"
    phoneNumber_xpath = "//input[@placeholder='Mobile Number']"
    password_xpath = "//input[@placeholder='Password']"
    confirm_password_xpath = "//input[@placeholder='Confirm Password']"
    referral_code_xpath = "//input[@placeholder='Referral Code (Optional)']"

    free_access_xpath = "//span[normalize-space()='Free']"
    paid_access_xpath = "//span[normalize-space()='Paid']"
    register_btn_xpath = "//button[normalize-space()='Register']"

    failed_to_register_xpath = "//p[@class='text-red-500 text-center mb-4']"


    def __init__(self, driver):
        self.driver = driver


    def enter_full_name(self, name):
        self.driver.find_element(By.XPATH, self.full_name_xpath).send_keys(name)

    def enter_email (self, email):
        self.driver.find_element(By.XPATH, self.email_xpath).send_keys(email)

    def enter_phoneNumber(self, number):
        self.driver.find_element(By.XPATH, self.phoneNumber_xpath).send_keys(number)

    def enter_password(self, password):
        self.driver.find_element(By.XPATH, self.password_xpath).send_keys(password)

    def enter_confirm_password(self, password):
        self.driver.find_element(By.XPATH, self.confirm_password_xpath).send_keys(password)

    def enter_referral_code(self, code):
        self.driver.find_element(By.XPATH, self.referral_code_xpath).send_keys(code)

    def select_free_access(self):
        self.driver.find_element(By.XPATH, self.free_access_xpath).click()

    def select_paid_access(self):
        self.driver.find_element(By.XPATH, self.paid_access_xpath).click()

    def click_register_button(self):
        self.driver.find_element(By.XPATH, self.register_btn_xpath).click()

    def registration_failed(self):
        try:
            return self.driver.find_element(By.XPATH, self.failed_to_register_xpath).is_displayed()
        except:
            return False


