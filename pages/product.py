"""The pages between the shop menu and the cart: phone list, product page, configurator."""

import re

from playwright.sync_api import Page, expect


class SmartphonesPage:
    """The page that lists all phones."""

    def __init__(self, page: Page):
        """Describes where the list of phones is."""
        self.main_content = page.get_by_role("main")

    def open_phone(self, slug: str):
        """Opens a phone's product page. The slug is the last part of its address."""
        self.main_content.locator(f"a[href$='/{slug}']").first.click()


class ProductPage:
    """The page that presents one phone."""

    def __init__(self, page: Page):
        """Describes where the buy button is."""
        self.page = page
        self.buy_button = page.locator(".f_pdp_configurator_hero a[href*='/configure/']")

    def open_configurator(self):
        """Clicks the buy button and waits until the shop has answered which options are available."""
        with self.page.expect_response("**/availability"):
            self.buy_button.click()


class ConfiguratorPage:
    """The page where a customer chooses the phone's options, such as its color."""

    def __init__(self, page: Page):
        """Describes where the name, price, colors and "Add to cart" button are."""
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
        """Adds the phone with the chosen options to the cart."""
        self.add_to_cart_button.click()
