import re

from playwright.sync_api import Page, expect


class SmartphonesPage:
    def __init__(self, page: Page):
        self.main_content = page.get_by_role("main")

    def open_phone(self, slug: str):
        self.main_content.locator(f"a[href$='/{slug}']").first.click()


class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.buy_button = page.locator(".f_pdp_configurator_hero a[href*='/configure/']")

    def open_configurator(self):
        with self.page.expect_response("**/availability"):
            self.buy_button.click()


class ConfiguratorPage:
    def __init__(self, page: Page):
        self.name = page.locator(".f_product_title_name").filter(visible=True).first
        self.price = page.locator("#cfg_price")
        self.other_available_colors = page.locator(
            "[role=radio][data-code=colour][aria-checked=false]:not(.f_end_of_sale)"
        ).filter(visible=True)
        self.options_to_add = page.locator("#cfg_option_ids")
        self.add_to_cart_button = page.locator("#cfg_add")

    def choose_another_color(self) -> str:
        """Chooses the first color that isn't selected yet and returns its name."""
        color = self.other_available_colors.first
        color_id = color.get_attribute("data-id")
        color_name = color.get_attribute("data-color-name")
        color.click()
        # The color looks selected at once, but for a moment "Add to cart" would
        # still add the previous one. This hidden field shows what will be added.
        expect(self.options_to_add).to_have_value(re.compile(rf"\b{color_id}\b"))
        return color_name

    def add_to_cart(self):
        self.add_to_cart_button.click()
