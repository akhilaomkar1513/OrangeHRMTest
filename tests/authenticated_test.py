import pytest

from tests.base_test import BaseTest
from config.config_reader import ConfigReader


class AuthenticatedTest(BaseTest):

    @pytest.fixture(autouse=True)
    def login_before_test(self, setup):

        self.login.login(
            ConfigReader.get("username"),
            ConfigReader.get("password")
        )

        yield