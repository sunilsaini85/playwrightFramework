import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]
from pages.login_page import LoginPage

class ForgotPassword(LoginPage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.message_heading = page.get_by_role("heading", name="Reset Password")
        self.username_field = page.get_by_role("textbox", name="Username")
        self.reset_password = page.get_by_role("button", name="Reset Password")
        self.cancel = page.get_by_role("button", name="Cancel")
        self.required_messages = page.locator(":text-is(\"Required\")")
        
        
    def reset_password_heading(self) -> None:
        expect(self.message_heading).to_be_visible()

    def reset_password_button(self, username: str) -> None:
        self.username_field.fill("Admin")
        self.reset_password.click()

    def cancel_button(self) -> None:
        self.cancel.click()

    def expect_required_message(self) -> None:
        expect(self.required_messages).to_be_visible()

    
    