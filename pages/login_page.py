import re
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]

class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_field = page.locator('input[name="username"]')
        self.password_field = page.locator('input[name="password"]')
        self.login_button = page.get_by_role("button", name="Login", exact=True)
        self.error_message = page.locator(".oxd-alert-content-text")
        self.required_messages = page.locator(".oxd-input-field-error-message")
        self.forgot_password_link = page.get_by_role(
            "link", name="Forgot your password?", exact=True
        )
    def open(self, url: str) -> None:
        self.page.goto(url)

    def login(self, username: str, password: str) -> None:
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_button.click()

    def expect_invalid_credentials(self) -> None:
        expect(self.error_message).to_have_text("Invalid credentials")

    def submit_empty_form(self) -> None:
        self.login_button.click()

    def expect_required_field_errors(self) -> None:
        expect(self.required_messages).to_have_text(["Required", "Required"])

    def expect_required_field_error(self) -> None:
        expect(self.required_messages).to_have_text("Required")

    def open_forgot_password(self) -> None:
        self.forgot_password_link.click()
        expect(self.page).to_have_url(re.compile(r"/auth/requestPasswordResetCode"))