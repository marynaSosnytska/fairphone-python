import re

from playwright.sync_api import expect


def test_home_page_loads(home_page, lang):
    assert home_page.response.ok, "the home page should answer without an error"
    expect(home_page.html, "the shop should open in the chosen language").to_have_attribute(
        "lang", re.compile(f"^{lang}")
    )
    expect(home_page.main_navigation, "main navigation should be visible").to_be_visible()
    expect(home_page.main_content, "main content should be visible").to_be_visible()
