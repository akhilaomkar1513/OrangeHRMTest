import pytest

from tests.authenticated_test import AuthenticatedTest


class TestSearchUser(AuthenticatedTest):

    @pytest.mark.smoke
    @pytest.mark.admin
    @pytest.mark.regression
    def test_search_existing_user(self):
        self.admin.open_admin()
        self.admin.search_user("Admin")
        assert self.admin.is_records_displayed()