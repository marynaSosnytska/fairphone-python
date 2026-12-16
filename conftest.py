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
def cookie_choice(browser, browser_context_args, base_url, lang):
    """Answers the cookie banner once per browser, like a visitor, and keeps the choice.

    The banner depends on the visitor's location: some US states get another
    version, some get none. GitHub's machines can be anywhere, so we ask the
    cookie tool for the Dutch banner with its own preview setting.
    """
    context = browser.new_context(**browser_context_args)
    # The plugin only traces the tests' own pages, so this page needs its own trace.
    context.tracing.start(screenshots=True, snapshots=True)
    context.add_cookies([{"name": "dg_preview_location", "value": "NL", "url": base_url}])
    home = HomePage(context.new_page())
    try:
        home.open(lang)
        home.decline_optional_cookies()
    except Exception:
        trace = f"test-results/cookie-banner-{browser.browser_type.name}/trace.zip"
        context.tracing.stop(path=trace)
        raise
    # Only the cookie choice: the session cookie would make tests share a cart.
    cookies = [
        c for c in context.cookies() if c["name"].startswith(("datagrail_consent", "dg_preview"))
    ]
    context.close()
    return cookies


@pytest.fixture
def home_page(page, lang, cookie_choice):
    """The home page, ready to use, for a visitor who declined optional cookies."""
    page.context.add_cookies(cookie_choice)
    home = HomePage(page)
    home.open(lang)
    return home
