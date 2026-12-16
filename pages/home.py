from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.html = page.locator("html")
        self.main_navigation = page.get_by_role("navigation")
        self.main_content = page.get_by_role("main")
        self.decline_cookies_button = page.get_by_role("button", name="Decline Optional")

    def open(self, lang: str):
        # A language in the address counts as the visitor's choice. Without it
        # the shop redirects to the language of the visitor's country.
        self.response = self.page.goto(f"/{lang}")

    def decline_optional_cookies(self):
        self.decline_cookies_button.click()
        self.decline_cookies_button.wait_for(state="hidden")
