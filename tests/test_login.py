import pytest

from tests.base_test import BaseTest
from config.config_reader import ConfigReader


class TestLogin(BaseTest):

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.login
    @pytest.mark.login
    def test_valid_login(self):
        self.login.login(
            ConfigReader.get("username"),
            ConfigReader.get("password")
        )

        assert self.dashboard.is_dashboard_displayed()

    @pytest.mark.sanity
    @pytest.mark.regression
    @pytest.mark.login
    def test_invalid_login(self):
        self.login.login(
            ConfigReader.get("username"),
            "wrongpassword"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_invalid_username(self):
        self.login.login(
            "WrongUser",
            ConfigReader.get("password")
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_invalid_username_and_password(self):
        self.login.login(
            "WrongUser",
            "WrongPassword"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_blank_username(self):
        self.login.login(
            "",
            ConfigReader.get("password")
        )

        assert self.login.get_required_message() == "Required"

    @pytest.mark.regression
    @pytest.mark.login
    def test_blank_password(self):
        self.login.login(
            ConfigReader.get("username"),
            ""
        )

        assert self.login.get_required_message() == "Required"

    @pytest.mark.regression
    @pytest.mark.login
    def test_blank_username_and_password(self):
        self.login.login(
            "",
            ""
        )

        assert self.login.get_required_messages_count() == 2

    @pytest.mark.regression
    @pytest.mark.login
    def test_username_with_leading_spaces(self):
        self.login.login(
            "   Admin",
            ConfigReader.get("password")
        )

        assert self.login.get_error_message() == "Invalid credentials"
#invalid testcase
    # def test_username_with_trailing_spaces(self):
    #     self.login.login(
    #         "Admin   ",
    #         ConfigReader.get("password")
    #     )
    #
    #     assert self.login.get_error_message() == "Invalid credentials"
    @pytest.mark.regression
    @pytest.mark.login
    def test_password_with_leading_spaces(self):
        self.login.login(
            ConfigReader.get("username"),
            "   admin123"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_password_with_trailing_spaces(self):
        self.login.login(
            ConfigReader.get("username"),
            "admin123   "
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_sql_injection(self):
        self.login.login(
            "' OR 1=1 --",
            "' OR 1=1 --"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_xss_attack(self):
        self.login.login(
            "<script>alert('x')</script>",
            "<script>alert('x')</script>"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_long_username(self):
        self.login.login(
            "A" * 256,
            ConfigReader.get("password")
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_long_password(self):
        self.login.login(
            ConfigReader.get("username"),
            "A" * 256
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_special_characters(self):
        self.login.login(
            "@#$%^&*",
            "!@#$%^&*"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_numeric_username(self):
        self.login.login(
            "123456",
            "123456"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_unicode_username(self):
        self.login.login(
            "测试用户",
            "密码"
        )

        assert self.login.get_error_message() == "Invalid credentials"

    @pytest.mark.regression
    @pytest.mark.login
    def test_forgot_password_link(self):
        self.login.click_forgot_password()

        assert self.login.is_reset_password_page_displayed()