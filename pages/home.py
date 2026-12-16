from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.html = page.locator("html")
        self.main_navigation = page.get_by_role("navigation")
        self.main_content = page.get_by_role("main")
        self.main_heading = page.get_by_role("heading", level=1).first
        self.shop_menu_button = self.main_navigation.locator("a.f_main_link[href$='/']")
        self.shop_menu = page.locator(".f_shop_slide_content")
        self.smartphones_link = self.shop_menu.locator("a[href$='/smartphones']")
        self.country_button = self.main_navigation.locator(".f_js_open_backdrop")
        self.country_form = page.locator("form.f_js_language_form")
        self.country_select = self.country_form.locator("#country_id")
        self.cookie_banner = page.get_by_role("dialog", name="Cookies Please!")
        # The button's text depends on the visitor's location: "Decline Optional"
        # in the Netherlands, "Accept Essentials Only" in the US.
        self.decline_cookies_button = self.cookie_banner.locator("button.reject_all")

    def open(self, lang: str):
        # A language in the address counts as the visitor's choice. Without it
        # the shop redirects to the language of the visitor's country.
        with self.page.expect_response("**/shopping-context/geoip"):
            self.response = self.page.goto(f"/{lang}")

    def decline_optional_cookies(self):
        self.decline_cookies_button.click()
        self.cookie_banner.wait_for(state="hidden")

    def open_shop_menu(self):
        self.shop_menu_button.hover()

    def open_smartphones(self):
        self.smartphones_link.click()

    def open_main_link(self, path: str):
        self.main_navigation.locator(f"a[href$='{path}']").click()

    def choose_country(self, country: str):
        self.country_button.click()
        self.country_form.wait_for()
        self.country_select.select_option(country)
        with self.page.expect_response("**/shopping-context/geoip"):
            self.country_form.locator("button[type=submit]").click()
