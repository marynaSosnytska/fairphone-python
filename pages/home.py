from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.html = page.locator("html")
        self.main_navigation = page.get_by_role("navigation")
        self.main_content = page.get_by_role("main")
        self.cookie_banner = page.get_by_role("dialog", name="Cookies Please!")
        # The button's text depends on the visitor's location: "Decline Optional"
        # in the Netherlands, "Accept Essentials Only" in the US.
        self.decline_cookies_button = self.cookie_banner.locator("button.reject_all")

    def open(self, lang: str):
        # A language in the address counts as the visitor's choice. Without it
        # the shop redirects to the language of the visitor's country.
        self.response = self.page.goto(f"/{lang}")

    def decline_optional_cookies(self):
        self.decline_cookies_button.click()
        self.cookie_banner.wait_for(state="hidden")
