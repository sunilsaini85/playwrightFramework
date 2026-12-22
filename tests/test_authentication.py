from playwright.sync_api import Page, expect
import pytest
from config import INVALID_LOGINS, LOGIN_URL, PASSWORD, USERNAME
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


def test_login_with_valid_credentials(
    login_page: LoginPage,
    dashboard_page: DashboardPage,
) -> None:
    login_page.open(LOGIN_URL)
    login_page.login(USERNAME, PASSWORD)

    dashboard_page.expect_loaded()


@pytest.mark.parametrize(("username", "password"), INVALID_LOGINS)
def test_login_rejects_invalid_credentials(
    page: Page,
    login_page: LoginPage,
    username: str,
    password: str,
) -> None:
    login_page.open(LOGIN_URL)
    login_page.login(username, password)

    login_page.expect_invalid_credentials()
    expect(page).to_have_url(f"{LOGIN_URL}")


def test_login_requires_both_fields(login_page: LoginPage) -> None:
    login_page.open(LOGIN_URL)
    login_page.submit_empty_form()

    login_page.expect_required_field_errors()
