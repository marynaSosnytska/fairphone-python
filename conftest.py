import os

import pytest

from pages.home import HomePage


def pytest_addoption(parser):
    parser.addoption(
        "--lang",
        default=os.getenv("SHOP_LANG") or "en",
        choices=["en", "nl", "de", "fr"],
        help="Shop language (default: en)",
    )
    parser.addoption(
        "--country",
        default=os.getenv("SHOP_COUNTRY") or "NL",
        help="Country to ship to, as a two-letter code (default: NL)",
    )


@pytest.fixture(scope="session")
def lang(pytestconfig):
    return pytestconfig.getoption("--lang")


@pytest.fixture(scope="session")
def country(pytestconfig):
    return pytestconfig.getoption("--country")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    # The cookie banner follows the browser's language, not the shop's,
    # and we find it by its English title. So the browser stays in English.
    return {
        **browser_context_args,
        "locale": "en-GB",
        "timezone_id": "Europe/Amsterdam",
    }


@pytest.fixture(scope="session")
def cookie_choice(browser, browser_context_args, lang):
    """Answers the cookie banner once per browser, like a visitor, and keeps the choice.

    In the US the shop reloads the page after the answer. Doing this before
    the tests means no test is interrupted by that reload.
    """
    context = browser.new_context(**browser_context_args)
    home = HomePage(context.new_page())
    home.open(lang)
    home.decline_optional_cookies()
    # Only the cookie choice: the session cookie would make tests share a cart.
    cookies = [c for c in context.cookies() if c["name"].startswith("datagrail_consent")]
    context.close()
    return cookies


@pytest.fixture
def home_page(page, lang, cookie_choice):
    """The home page, ready to use, for a visitor who declined optional cookies."""
    page.context.add_cookies(cookie_choice)
    home = HomePage(page)
    home.open(lang)
    return home
