import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]

class DashboardPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = page.locator("h6.oxd-topbar-header-breadcrumb-module")
        self.sidebar = page.locator("ul.oxd-main-menu")
        self.footer_link = page.get_by_role(
            "link", name="OrangeHRM, Inc", exact=True
        )

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/dashboard/index"))
        expect(self.header).to_have_text("Dashboard")

    def menu_item(self, name: str):
        return self.sidebar.get_by_role("link", name=name, exact=True)

    def open_menu(self, name: str) -> None:
        self.menu_item(name).click()

    def open_branding_link(self) -> Page:
        with self.page.expect_popup() as popup_info:
            self.footer_link.click()
        return popup_info.value
