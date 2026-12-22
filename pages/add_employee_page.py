import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]
from pages.pim_page import PimPage


class AddEmployeePage(PimPage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.first_name = page.locator('input[name="firstName"]')
        self.last_name = page.locator('input[name="lastName"]')
        self.first_name_error = self.first_name.locator(
            "xpath=ancestor::div[contains(@class,'oxd-input-group')][1]"
        ).locator(".oxd-input-field-error-message")

    def fill_name(self, first: str, last: str) -> None:
        self.first_name.fill(first)
        self.last_name.fill(last)

    def fill_employee_id(self, employee_id: str) -> None:
        employee_id_label = self.page.get_by_text("Employee Id", exact=True)
        employee_id_group = self.page.locator(".oxd-input-group").filter(
            has=employee_id_label
        )
        employee_id_group.get_by_role("textbox").fill(employee_id)

    def save(self) -> None:
        self.page.get_by_role("button", name="Save", exact=True).click()

    def expect_personal_details(self) -> None:
        expect(self.page).to_have_url(
            re.compile(r"/pim/viewPersonalDetails"), timeout=15_000
        )
        expect(
            self.page.get_by_role("heading", name="Personal Details", exact=True)
        ).to_be_visible()
