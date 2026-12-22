import re

import pytest
from playwright.sync_api import Page, expect

from config import LOGIN_URL, PASSWORD, USERNAME
from pages.add_employee_page import AddEmployeePage
from pages.admin_users_page import AdminUsersPage
from pages.dashboard_page import DashboardPage
from pages.employee_list_page import EmployeeListPage
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)
import re

import pytest
from playwright.sync_api import Page, expect

from config import LOGIN_URL, PASSWORD, USERNAME
from pages.add_employee_page import AddEmployeePage
from pages.admin_users_page import AdminUsersPage
from pages.dashboard_page import DashboardPage
from pages.employee_list_page import EmployeeListPage
from pages.login_page import LoginPage


@pytest.fixture
# This fixture is used to create a LoginPage object for the tests. It takes a Page object as an argument and returns a LoginPage object initialized with that Page.
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
# This fixture is used to create a DashboardPage object for the tests. It takes a Page object as an argument and returns a DashboardPage object initialized with that Page.
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
# This fixture is used to create an authenticated DashboardPage object for the tests. It takes a LoginPage and a DashboardPage object as arguments, logs in with valid credentials, and returns the authenticated DashboardPage object.
def authenticated_dashboard(
    login_page: LoginPage,
    dashboard_page: DashboardPage,
) -> DashboardPage:
    login_page.open(LOGIN_URL)
    login_page.login(USERNAME, PASSWORD)
    dashboard_page.expect_loaded()
    return dashboard_page


@pytest.fixture
# This fixture is used to create an EmployeeListPage object for the tests. It takes a Page object and an authenticated DashboardPage object as arguments, navigates to the Employee List page, and returns an EmployeeListPage object initialized with that Page.
def employee_list(
    page: Page,
    authenticated_dashboard: DashboardPage,
) -> EmployeeListPage:
    authenticated_dashboard.open_menu("PIM")
    expect(page).to_have_url(re.compile(r"/pim/viewEmployeeList"))
    return EmployeeListPage(page)


@pytest.fixture
# This fixture is used to create an AddEmployeePage object for the tests. It takes an EmployeeListPage object as an argument, navigates to the Add Employee page, and returns an AddEmployeePage object initialized with that Page.
def add_employee(employee_list: EmployeeListPage) -> AddEmployeePage:
    employee_list.open_add_employee()
    return AddEmployeePage(employee_list.page)


@pytest.fixture
# This fixture is used to create an AdminUsersPage object for the tests. It takes a Page object and an authenticated DashboardPage object as arguments, navigates to the Admin Users page, and returns an AdminUsersPage object initialized with that Page.
def admin_users(
    page: Page,
    authenticated_dashboard: DashboardPage,
) -> AdminUsersPage:
    authenticated_dashboard.open_menu("Admin")
    expect(page).to_have_url(re.compile(r"/admin/viewSystemUsers"))
    return AdminUsersPage(page)


@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
def authenticated_dashboard(
    login_page: LoginPage,
    dashboard_page: DashboardPage,
) -> DashboardPage:
    login_page.open(LOGIN_URL)
    login_page.login(USERNAME, PASSWORD)
    dashboard_page.expect_loaded()
    return dashboard_page


@pytest.fixture
def employee_list(
    page: Page,
    authenticated_dashboard: DashboardPage,
) -> EmployeeListPage:
    authenticated_dashboard.open_menu("PIM")
    expect(page).to_have_url(re.compile(r"/pim/viewEmployeeList"))
    return EmployeeListPage(page)


@pytest.fixture
def add_employee(employee_list: EmployeeListPage) -> AddEmployeePage:
    employee_list.open_add_employee()
    return AddEmployeePage(employee_list.page)


@pytest.fixture
def admin_users(
    page: Page,
    authenticated_dashboard: DashboardPage,
) -> AdminUsersPage:
    authenticated_dashboard.open_menu("Admin")
    expect(page).to_have_url(re.compile(r"/admin/viewSystemUsers"))
    return AdminUsersPage(page)
