import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]

class PimPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open_employee_list(self) -> None:
        self.page.get_by_role("link", name="Employee List", exact=True).click()
        expect(self.page).to_have_url(re.compile(r"/pim/viewEmployeeList"))

    def open_add_employee(self) -> None:
        self.page.get_by_role("link", name="Add Employee", exact=True).click()
        expect(self.page).to_have_url(re.compile(r"/pim/addEmployee"))
