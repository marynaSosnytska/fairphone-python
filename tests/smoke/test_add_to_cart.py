"""Smoke test: a customer can put a phone in the cart. It stops there and never orders."""

import re

from playwright.sync_api import expect

from pages.cart import CartPage
from pages.prices import to_number
from pages.product import ConfiguratorPage, ProductPage, SmartphonesPage

PHONE = "the-fairphone-gen-6"


def test_add_phone_to_cart(home_page, page, country):
    """A phone in another color arrives in the cart with the right name, color, quantity and price."""
    # choose a country
    home_page.choose_country(country)
    expect(home_page.country_select, "the shop should use the chosen country").to_have_value(country)

    # open the phone from the shop menu
    home_page.open_shop_menu()
    home_page.open_smartphones()
    SmartphonesPage(page).open_phone(PHONE)
    expect(page, "the chosen phone's page should open").to_have_url(re.compile(f"/{PHONE}$"))
    ProductPage(page).open_configurator()
    configurator = ConfiguratorPage(page)

    # choose a color that isn't selected yet
    color = configurator.choose_another_color()

    # remember what the customer sees now, to compare it with the cart
    name = configurator.name.inner_text()
    price = to_number(configurator.price.inner_text())
    assert price > 0, "the phone should have a price"
    print(f"{name}, {color}: {price}")  # shown in the test report

    # add it to the cart
    configurator.add_to_cart()
    expect(page, "the cart should open").to_have_url(re.compile("/shop/cart"))
    cart = CartPage(page)

    # verify the product in the cart
    expect(cart.items, "the cart should contain one product").to_have_count(1)
    expect(cart.item_name, "the cart should show the chosen phone").to_have_text(name)
    expect(cart.item_options, "the cart should show the chosen color").to_contain_text(color)
    expect(cart.item_quantity, "the quantity should be 1").to_have_value("1")

    # verify the price: one phone, so the line price and the total are the same
    assert to_number(cart.item_price.inner_text()) == price, (
        "the price in the cart should match the price in the configurator"
    )
    assert to_number(cart.total.inner_text()) == price, (
        "the total for one phone should match the price in the configurator"
    )
