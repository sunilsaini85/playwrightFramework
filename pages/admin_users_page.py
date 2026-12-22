import re
from collections.abc import Mapping
from typing import overload

from playwright.sync_api import Page, expect  # type: ignore[import-not-found]


class AdminUsersPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def field_label(self, name: str):
        return self.page.locator("label").filter(
            has_text=re.compile(rf"^{re.escape(name)}$")
        )
    # The field_label method returns a locator for a label element that matches the provided name. It uses a regular expression to ensure an exact match, ignoring case and whitespace.
    @overload
    def search_users(self, criteria: str, /) -> None: ...
    # The search_users method is overloaded to accept either a string or a mapping of search criteria. The overload decorator indicates that there are multiple ways to call this method, depending on the type of the criteria argument.
    @overload
    def search_users(self, criteria: Mapping[str, str], /) -> None: ...

    def search_users(self, criteria: str | Mapping[str, str], /) -> None:
        filters = (
            {"username": criteria}
            if isinstance(criteria, str)
            else dict(criteria)
        )
        field_names = {
            "username": "Username",
            "user_role": "User Role",
            "employee_name": "Employee Name",
            "status": "Status",
        }
        unknown_fields = filters.keys() - field_names.keys()
        if unknown_fields:
            raise ValueError(
                f"Unsupported System Users search fields: {unknown_fields}"
            )
        if not filters:
            raise ValueError("Provide at least one System Users search field")

        for field, value in filters.items():
            field_container = (
                self.field_label(field_names[field]).locator("..").locator("..")
            )
            if field in {"user_role", "status"}:
                field_container.locator(".oxd-select-text").click()
                self.page.get_by_role("option", name=value, exact=True).click()
            else:
                field_container.locator("input").fill(value)
                if field == "employee_name":
                    employee_option = self.page.get_by_role(
                        "option",
                        name=re.compile(re.escape(value), re.IGNORECASE),
                    ).first
                    expect(employee_option).to_be_visible()
                    employee_option.click()

        self.page.get_by_role("button", name="Search", exact=True).click()

    def open_add_user(self) -> None:
        self.page.get_by_role("button", name=re.compile(r"\bAdd$")).click()
        expect(self.page).to_have_url(re.compile(r"/admin/saveSystemUser"))
