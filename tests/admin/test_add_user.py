import pytest

from tests.authenticated_test import AuthenticatedTest


class TestAddUser(AuthenticatedTest):

    @pytest.mark.admin
    @pytest.mark.regression
    def test_click_add_user(self):

        self.admin.open_admin()

        self.admin.click_add()

        assert self.admin.get_title() == "OrangeHRM"