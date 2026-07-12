from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class LoginPage(BasePage):
  # ======================
  # Locators
  # ======================

  USERNAME = (By.NAME, "username")
  PASSWORD = (By.NAME, "password")
  LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")

  ERROR_MESSAGE = (
    By.XPATH,
    "//p[contains(@class,'oxd-alert-content-text')]"
  )

  REQUIRED_MESSAGES = (
    By.XPATH,
    "//span[text()='Required']"
  )

  FORGOT_PASSWORD = (
    By.XPATH,
    "//p[contains(.,'Forgot your password')]"
  )

  RESET_PASSWORD_TITLE = (
    By.XPATH,
    "//h6[text()='Reset Password']"
  )

  ORANGE_HRM_LOGO = (
    By.XPATH,
    "//img[@alt='company-branding']"
  )

  # ======================
  # Actions
  # ======================

  def enter_username(self, username):
    self.enter_text(self.USERNAME, username)

  def enter_password(self, password):
    self.enter_text(self.PASSWORD, password)

  def click_login(self):
    self.click(self.LOGIN_BUTTON)

  def login(self, username, password):
    self.enter_username(username)
    self.enter_password(password)
    self.click_login()

  # ======================
  # Getters
  # ======================

  def get_error_message(self):
    return self.get_text(self.ERROR_MESSAGE)

  def get_required_message(self):
    return self.get_text(self.REQUIRED_MESSAGES)

  def get_required_messages_count(self):
    return len(self.driver.find_elements(*self.REQUIRED_MESSAGES))

  # ======================
  # Forgot Password
  # ======================

  def click_forgot_password(self):
    self.click(self.FORGOT_PASSWORD)

  def is_reset_password_page_displayed(self):
    return self.is_displayed(self.RESET_PASSWORD_TITLE)

  # ======================
  # UI Verification
  # ======================

  def is_login_page_displayed(self):
    return self.is_displayed(self.LOGIN_BUTTON)

  def is_logo_displayed(self):
    return self.is_displayed(self.ORANGE_HRM_LOGO)