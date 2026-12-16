"""Records errors while a page loads, for the weekly page check."""

import re
from urllib.parse import urlparse

from playwright.sync_api import ConsoleMessage, Error, Page, Response


class PageProblems:
    """Collects what goes wrong while a page loads, in two lists.

    must_fix: a customer is affected and Fairphone can fix it. Fails the check.
    to_report: worth knowing, but often caused by someone else. Only reported.
    """

    def __init__(self, page: Page, base_url: str):
        """Starts listening. Create this before opening the page, or early problems are missed."""
        self.page = page
        self.shop_host = urlparse(base_url).hostname
        self.must_fix: list[str] = []
        self.to_report: list[str] = []
        page.on("response", self._check_response)
        page.on("pageerror", self._check_uncaught_error)
        page.on("console", self._check_console_message)

    def _is_from_shop(self, url: str) -> bool:
        """Tells whether an address belongs to the shop itself and not to a third party."""
        return urlparse(url).hostname == self.shop_host

    def _check_response(self, response: Response):
        """Sorts every answer with an error status (400 or above) into one of the two lists."""
        if response.status < 400:
            return
        is_the_page_itself = (
            response.request.is_navigation_request()
            and response.frame == self.page.main_frame
        )
        # One missing script or stylesheet can break the whole page, a missing image can't.
        breaks_the_page = response.request.resource_type in ("script", "stylesheet")
        from_shop = self._is_from_shop(response.url)
        must_fix = is_the_page_itself or (from_shop and (breaks_the_page or response.status >= 500))

        problems = self.must_fix if must_fix else self.to_report
        problems.append(f"HTTP {response.status}: {response.url}")

    def _check_uncaught_error(self, error: Error):
        """Sorts a JavaScript crash by whose script caused it: the shop's or someone else's."""
        # The first address in the stack is the script that broke.
        script = re.search(r"https?://[^\s):]+", error.stack or "")
        from_shop = script is not None and self._is_from_shop(script[0])
        problems = self.must_fix if from_shop else self.to_report
        problems.append(f"JavaScript error: {error.message} ({script[0] if script else 'unknown script'})")

    def _check_console_message(self, message: ConsoleMessage):
        """Reports error messages from the browser console that aren't listed yet."""
        # The browser also logs every 4xx and 5xx response; we already have those.
        # A request that got no answer at all is only logged here, so we keep it.
        already_listed = message.text.startswith("Failed to load resource: the server responded")
        if message.type == "error" and not already_listed:
            source = message.location["url"] or "unknown source"
            self.to_report.append(f"Console error: {message.text} ({source})")
