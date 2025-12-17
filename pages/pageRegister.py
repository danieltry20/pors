from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.pageBase import PageBase

class PageRegister(PageBase):
    # wrapper register yang unik (ada class register-form)
    WRAPPER = (By.CSS_SELECTOR, "div.register-form")

    # field berdasarkan attribute name (stabil)
    SALES_TYPE = (By.NAME, "salesType")
    FULL_NAME = (By.NAME, "fullName")
    EMAIL = (By.NAME, "email")
    PHONE = (By.NAME, "phone")
    PASSWORD = (By.NAME, "password")
    CONFIRM_PASSWORD = (By.NAME, "confirmPassword")

    BTN_REGISTER = (By.CSS_SELECTOR, "button[type='submit']")
    BTN_BACK_TO_LOGIN = (By.XPATH, "//button[normalize-space()='Back to Login']")

    def is_loaded(self) -> bool:
        # indikator halaman register siap
        return self.is_visible(self.WRAPPER) and self.is_visible(self.BTN_REGISTER)

    def fill_form(self, sales_type: str, full_name: str, email: str, phone: str, password: str):
        Select(self.wait.until(lambda d: d.find_element(*self.SALES_TYPE))).select_by_visible_text(sales_type)
        self.type(self.FULL_NAME, full_name)
        self.type(self.EMAIL, email)
        self.type(self.PHONE, phone)
        self.type(self.PASSWORD, password)
        self.type(self.CONFIRM_PASSWORD, password)

    def submit(self):
        self.click(self.BTN_REGISTER)
