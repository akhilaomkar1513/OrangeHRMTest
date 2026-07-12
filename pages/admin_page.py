from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminPage(BasePage):

    # Menu
    ADMIN_MENU = (By.XPATH, "//span[text()='Admin']")

    # Search
    USERNAME = (By.XPATH, "(//input[contains(@class,'oxd-input')])[2]")
    USER_ROLE = (By.XPATH, "//label[text()='User Role']/../following-sibling::div")
    STATUS = (By.XPATH, "//label[text()='Status']/../following-sibling::div")
    EMPLOYEE_NAME = (By.XPATH, "//input[@placeholder='Type for hints...']")
    SEARCH = (By.XPATH, "//button[normalize-space()='Search']")
    RESET = (By.XPATH, "//button[normalize-space()='Reset']")

    # Add User
    ADD = (By.XPATH, "//button[normalize-space()='Add']")
    SAVE = (By.XPATH, "//button[normalize-space()='Save']")
    CANCEL = (By.XPATH, "//button[normalize-space()='Cancel']")

    # Table
    RECORDS = (By.XPATH, "//div[@class='oxd-table-body']")
    def open_admin(self):
        self.click(self.ADMIN_MENU)

    def enter_username(self, username):
        self.enter_text(self.USERNAME, username)

    def click_search(self):
        self.click(self.SEARCH)

    def click_reset(self):
        self.click(self.RESET)

    def click_add(self):
        self.click(self.ADD)

    def click_save(self):
        self.click(self.SAVE)

    def click_cancel(self):
        self.click(self.CANCEL)

    def search_user(self, username):
        self.enter_username(username)
        self.click_search()

    def is_records_displayed(self):
        return self.is_displayed(self.RECORDS)