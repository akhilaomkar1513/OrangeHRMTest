import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_page import AdminPage
class BaseTest:
 @pytest.fixture(autouse=True)
 def setup(self,driver):
  self.driver=driver
  self.login=LoginPage(driver)
  self.admin=AdminPage(driver)
  self.dashboard=DashboardPage(driver)
  yield