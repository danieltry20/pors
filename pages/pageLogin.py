from selenium.webdriver.common.by import By
from pages.pageBase import PageBase

class PageLogin(PageBase):
    USERNAME = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    BTN_LOGIN = (By.CSS_SELECTOR, "button[type='submit']")

    SIGN_UP = (By.XPATH, "//span[normalize-space()='Sign up']")

    def open(self, base_url):
        self.driver.get(f"{base_url}/login")
        return self

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.BTN_LOGIN)

    def go_to_register(self):
        self.click(self.SIGN_UP)