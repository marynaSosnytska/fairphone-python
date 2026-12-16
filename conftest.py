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


@pytest.fixture(scope="session")
def lang(pytestconfig):
    return pytestconfig.getoption("--lang")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    # The cookie banner follows the browser's language, not the shop's,
    # and we find it by its English title. So the browser stays in English.
    return {
        **browser_context_args,
        "locale": "en-GB",
        "timezone_id": "Europe/Amsterdam",
    }


@pytest.fixture
def home_page(page, lang):
    """The home page as a new visitor sees it after answering the cookie banner."""
    home = HomePage(page)
    home.open(lang)
    home.decline_optional_cookies()
    return home
