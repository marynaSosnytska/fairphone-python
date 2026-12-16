"""Smoke test: a customer can put a phone in the cart. It stops there and never orders."""

import re

from playwright.sync_api import expect

from pages.cart import CartPage
from pages.prices import to_number
from pages.product import ConfiguratorPage, ProductPage, SmartphonesPage

PHONE = "the-fairphone-gen-6"


def test_add_phone_to_cart(home_page, page, country):
    """A phone in another color arrives in the cart with the right name, color, quantity and price.
    """
    # choose a country
    home_page.choose_country(country)
    expect(home_page.country_select, "the shop should use the chosen country").to_have_value(country)

    # open the phone from the shop menu
    home_page.open_shop_menu()
    home_page.open_smartphones()
    SmartphonesPage(page).open_phone(PHONE)
    ProductPage(page).open_configurator()

    # choose a color
    configurator = ConfiguratorPage(page)
    color = configurator.choose_another_color()
    name = configurator.name.inner_text()
    price = to_number(configurator.price.inner_text())
    print(f"{name}, {color}: {configurator.price.inner_text()}")
    assert price > 0, "the phone should have a price"

    # add it to the cart
    configurator.add_to_cart()

    # verify the product in the cart
    cart = CartPage(page)
    expect(page, "the cart should open").to_have_url(re.compile("/shop/cart"))
    expect(cart.items, "the cart should contain one product").to_have_count(1)
    expect(cart.item_name, "the cart should show the chosen phone").to_have_text(name)
    expect(cart.item_options, "the cart should show the chosen color").to_contain_text(color)
    expect(cart.item_quantity, "the quantity should be 1").to_have_value("1")
    assert to_number(cart.item_price.inner_text()) == price, (
        "the price in the cart should match the product page"
    )
    assert to_number(cart.total.inner_text()) == price, (
        "the total for one phone should match the product page"
    )
