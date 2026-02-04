from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "email")       # ✅ Correct locator
        self.password_input = (By.ID, "password")    # ✅ Correct locator
        self.login_button = (By.XPATH, "//button[@type='submit']")

    def enter_username(self, username):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.username_input)
            ).send_keys(username)
        except TimeoutException:
            raise Exception("Username input box not found!")


    def enter_password(self, password):
        try:
            self.driver.find_element(*self.password_input).send_keys(password)
        except NoSuchElementException:
            raise Exception("Password input box not found!")

    def click_login(self):
        try:
            self.driver.find_element(*self.login_button).click()
        except NoSuchElementException:
            raise Exception("Login button not found!")

    def is_login_successful(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.dashboard_header)
            )
            return True
        except TimeoutException:
            return False

    def is_login_failed(self):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(self.error_message)
            )
            return True
        except TimeoutException:
            return False

    def logout(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.logout_button)
            ).click()
        except TimeoutException:
            raise Exception("Logout button not working!")
