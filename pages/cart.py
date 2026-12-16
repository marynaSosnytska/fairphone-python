"""The shopping cart."""

from playwright.sync_api import Page


class CartPage:
    """Finds the products in the cart and the total. It has no actions, the tests only read it."""

    def __init__(self, page: Page):
        """Describes where each part of a product line and the total are."""
        self.items = page.locator(".f_product_card[data-line-id]")
        self.item_name = self.items.locator(".js_line_product_id_name")
        self.item_options = self.items.locator(".f_product_subtitle_attributes")
        self.item_quantity = self.items.locator("input.js_quantity")
        self.item_price = self.items.locator("[data-oe-expression=line_price]")
        self.total = page.locator(".js_cart_summary .f_total_price")
