"""Smoke tests: the home page loads and the main navigation works."""

import re

import pytest
from playwright.sync_api import expect

MAIN_LINKS = ["/about-us", "/stories", "/keep-club-fairphone", "/business"]


def test_home_page_loads(home_page, lang):
    """The home page opens without an error, in the chosen language, with its main parts visible."""
    # the home_page fixture has already opened the page
    assert home_page.response.ok, "the home page should answer without an error"
    expect(home_page.html, "the shop should open in the chosen language").to_have_attribute(
        "lang", re.compile(f"^{lang}")
    )
    expect(home_page.main_navigation, "main navigation should be visible").to_be_visible()
    expect(home_page.main_content, "main content should be visible").to_be_visible()


def test_shop_menu_leads_to_smartphones(home_page, page):
    """A visitor can open the shop menu and go to the smartphones page."""
    # open the menu
    home_page.open_shop_menu()
    expect(home_page.shop_menu, "the shop menu should slide open").to_be_in_viewport(ratio=0.9)

    # follow the link in the menu
    home_page.open_smartphones()
    assert home_page.response.ok, "the smartphones page should answer without an error"
    expect(page, "the smartphones page should open").to_have_url(re.compile("/smartphones$"))
    expect(home_page.main_heading, "the smartphones page should have a heading").to_be_visible()


@pytest.mark.parametrize("path", MAIN_LINKS)
def test_main_link_opens_its_page(home_page, page, path):
    """A main navigation link opens the right page, without an error and with a heading.

    pytest runs this once for every link, so one broken link doesn't hide the others.
    """
    home_page.open_main_link(path)
    assert home_page.response.ok, f"{path} should answer without an error"
    expect(page, f"{path} should open").to_have_url(re.compile(f"{path}$"))
    expect(home_page.main_heading, f"{path} should have a heading").to_be_visible()
