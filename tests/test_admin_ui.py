import re

from playwright.sync_api import expect

from config import ADD_USER_FIELDS, SIDEBAR_ITEMS
from pages.admin_users_page import AdminUsersPage
from pages.dashboard_page import DashboardPage


def test_admin_add_user_form_fields(admin_users: AdminUsersPage) -> None:
    admin_users.open_add_user()

    for field in ADD_USER_FIELDS:
        expect(admin_users.field_label(field)).to_be_visible()


def test_admin_users_search_accepts_single_or_multiple_criteria(
    admin_users: AdminUsersPage,
) -> None:
    result_rows = admin_users.page.get_by_role("row").filter(has_text="Admin")

    admin_users.search_users("Admin")
    expect(result_rows).to_have_count(1)

    admin_users.search_users({"username": "Admin", "user_role": "Admin"})
    expect(result_rows).to_have_count(1)


def test_branding_link_opens_new_tab(
    authenticated_dashboard: DashboardPage,
) -> None:
    expect(authenticated_dashboard.footer_link).to_be_visible()
    popup = authenticated_dashboard.open_branding_link()
    try:
        expect(popup).to_have_url(
            # The regular expression below matches URLs that start with "http://" or "https://", followed by any subdomain of "orangehrm.com", and optionally followed by a path, query string, or fragment. The re.IGNORECASE flag makes the match case-insensitive.
            re.compile(
                r"^https?://(?:[a-z0-9-]+\.)*orangehrm\.com(?:[/:?#]|$)",
                re.IGNORECASE,
            )
        )
    finally:
        popup.close()

# This test checks that the sidebar of the authenticated dashboard contains all the expected items defined in the SIDEBAR_ITEMS list. It iterates through each item and verifies that it is visible on the page.
def test_sidebar_has_expected_items(
    authenticated_dashboard: DashboardPage,
) -> None:
    for name in SIDEBAR_ITEMS:
        expect(authenticated_dashboard.menu_item(name)).to_be_visible()
