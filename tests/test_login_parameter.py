import pytest

from config import LOGIN_URL
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.util import load_json_data

# This test uses parameterization to run multiple test cases defined in the login.json file.
LOGIN_DATA = load_json_data("login.json")

# The test function below will be executed for each test case defined in the LOGIN_DATA["test_cases"] list.
@pytest.mark.parametrize(
    "test_case",
    LOGIN_DATA["test_cases"],
    ids=[test_case["name"] for test_case in LOGIN_DATA["test_cases"]],
    #ids parameter is used to provide a unique identifier for each test case, which helps in identifying which test case failed in the test report.
)
def test_login_matches_expected_result_from_json(
    login_page: LoginPage,
    dashboard_page: DashboardPage,
    test_case: dict[str, str],
) -> None:
    login_page.open(LOGIN_URL)
    login_page.login(test_case["username"], test_case["password"])

    expected_result = test_case["expected_result"]
    if expected_result == "Dashboard":
        dashboard_page.expect_loaded()
    elif expected_result == "Invalid credentials":
        login_page.expect_invalid_credentials()
    elif expected_result == "Required":
        login_page.expect_required_field_error()
    else:
        raise ValueError(f"Unsupported expected_result: {expected_result}")

