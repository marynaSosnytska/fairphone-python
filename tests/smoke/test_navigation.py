"""Smoke tests: the home page loads and the main navigation works."""

import re

from playwright.sync_api import expect


def test_home_page_loads(home_page, lang):
    """The home page opens without an error, in the chosen language, with its main parts visible."""
    assert home_page.response.ok, "the home page should answer without an error"
    expect(home_page.html, "the shop should open in the chosen language").to_have_attribute(
        "lang", re.compile(f"^{lang}")
    )
    expect(home_page.main_navigation, "main navigation should be visible").to_be_visible()
    expect(home_page.main_content, "main content should be visible").to_be_visible()


def test_shop_menu_leads_to_smartphones(home_page, page):
    """A visitor can open the shop menu and go to the smartphones page."""
    home_page.open_shop_menu()
    expect(home_page.shop_menu, "the shop menu should slide open").to_be_in_viewport(ratio=0.9)

    home_page.open_smartphones()
    assert home_page.response.ok, "the smartphones page should answer without an error"
    expect(page, "the smartphones page should open").to_have_url(re.compile("/smartphones$"))
    expect(home_page.main_heading, "the smartphones page should have a heading").to_be_visible()


def test_main_links_open_their_pages(home_page, page):
    """Each main navigation link opens the right page, without an error and with a heading."""
    for path in ["/about-us", "/stories", "/keep-club-fairphone", "/business"]:
        home_page.open_main_link(path)
        assert home_page.response.ok, f"{path} should answer without an error"
        expect(page, f"{path} should open").to_have_url(re.compile(f"{path}$"))
        expect(home_page.main_heading, f"{path} should have a heading").to_be_visible()
