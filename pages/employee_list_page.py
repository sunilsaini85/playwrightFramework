import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]
from pages.pim_page import PimPage

# Represents the employee-list page in the PIM module of the application.
# This class provides methods to interact with the employee list, including searching for employees and verifying search results.
# PimPage is the base class that provides shared functionality for all PIM-related pages, such as navigation and common element locators.
class EmployeeListPage(PimPage):
    # Initializes the employee-list page by creating all required Playwright locators.
    def __init__(self, page: Page) -> None:
        # Pass the browser page to PimPage so shared PIM methods can use it.
        super().__init__(page)
        # Locate the Employee Name label by matching its exact visible text.
        # re.compile is used to ensure the text matches exactly, ignoring any leading or trailing whitespace.
        # The filter method is used to narrow down the locator to only those labels that match the regex pattern.
        # This approach ensures that we are targeting the correct label even if there are other labels on the page with similar text.
        # The locator is stored in the employee_name_label variable for later use in locating the associated input field.
        # $ and ^ are used in the regex pattern to match the start and end of the string, ensuring an exact match.
        employee_name_label = page.locator("label").filter(
            has_text=re.compile(r"^Employee Name$")
        )
        # Find the input inside the input group associated with the Employee Name label.
        self.name_input = page.locator(".oxd-input-group").filter(
            has=employee_name_label
        ).locator("input")
        # Store the locator for the employee table body.
        self.results = page.locator(".oxd-table-body")
        # Store the locator for individual employee table rows.
        self.rows = self.results.locator(".oxd-table-card")
        # Store the locator for autocomplete option suggestions.
        self.options = page.locator(".oxd-autocomplete-option")

    # Reads the employee ID and full name from the first visible employee row.
    def first_employee(self) -> tuple[str, str]:
        # Wait until the first employee row is visible before reading it.
        expect(self.rows.first).to_be_visible()
        # Locate all cells in the first employee row.
        cells = self.rows.first.locator(".oxd-table-cell")
        # Read the employee ID from the second table cell and remove extra spaces.
        employee_id = cells.nth(1).inner_text().strip()
        # Read the first and middle-name value from the third table cell.
        first_and_middle_name = cells.nth(2).inner_text().strip()
        # Read the last-name value from the fourth table cell.
        last_name = cells.nth(3).inner_text().strip()
        # Return the employee ID and a combined full-name string.
        return employee_id, f"{first_and_middle_name} {last_name}"

    # Searches for an employee and handles either an existing or missing record.
    def search_by_name(self, name: str, existing: bool) -> None:
        # Enter the employee name into the search input.
        self.name_input.fill(name)
        if existing:
            # Find the matching autocomplete option for an existing employee.
            option = self.options.filter(has_text=name).first
            # Wait until the matching option is visible.
            expect(option).to_be_visible()
            # Select the matching employee from the autocomplete list.
            option.click()
        else:
            # Verify that the no-records autocomplete message is displayed.
            expect(
                self.options.filter(has_text="No Records Found")
            ).to_be_visible()

        # Click the exact Search button to submit the employee search.
        self.page.get_by_role("button", name="Search", exact=True).click()
        # Wait until the autocomplete suggestions close after the search.
        expect(self.options).to_have_count(0)

    # Verifies that the search returns exactly one row with the expected employee ID.
    def expect_employee_id(self, employee_id: str) -> None:
        # Assert that exactly one employee row is present.
        expect(self.rows).to_have_count(1)
        # Assert that the second cell in the row contains the expected employee ID.
        expect(
            self.rows.first.locator(".oxd-table-cell").nth(1)
        ).to_have_text(employee_id)

    # Verifies that the search produces no matching employee records.
    def expect_no_records(self) -> None:
        # Assert that the exact No Records Found message is visible.
        expect(
            self.page.get_by_text("No Records Found", exact=True).first
        ).to_be_visible()
        # Assert that the employee table contains no result rows.
        expect(self.rows).to_have_count(0)
