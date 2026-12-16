"""Weekly check: public pages load without problems that customers would notice."""

from pathlib import Path

import pytest

from pages.page_problems import PageProblems

# At most 10 pages: the assignment's limit, to keep the load on the live shop low.
PAGES = [
    "/",
    "/smartphones",
    "/the-fairphone-gen-6",
    "/configure/the-fairphone-gen-6-1",
    "/fairbuds-2",
    "/accessories",
    "/spare-parts",
    "/about-us",
    "/stories",
    "/legal/return-policy",
]


@pytest.fixture(scope="module")
def summary():
    """Collects one line per finding and writes them to a file after the last page."""
    lines = []
    yield lines
    Path("report").mkdir(exist_ok=True)
    Path("report/summary.md").write_text("# Weekly page check\n\n" + "\n".join(lines) + "\n")


@pytest.mark.parametrize("path", PAGES)
def test_public_page(page, base_url, lang, cookie_choice, summary, path):
    """Opens one page and fails if it has a problem customers will notice.

    pytest runs this once for every address in PAGES. Smaller problems only go
    into the summary.
    """
    page.context.add_cookies(cookie_choice)
    # start listening before the page opens, so no early problem is missed
    problems = PageProblems(page, base_url)

    # open the page and wait until its scripts are running
    try:
        with page.expect_response("**/shopping-context/geoip"):
            page.goto(f"/{lang}{path}")
    except Exception:
        problems.must_fix.append("The page did not load completely")
        raise
    finally:
        # write the findings down even if the page didn't load
        summary.extend(f"- ❌ `{path}`: {problem}" for problem in problems.must_fix)
        summary.extend(f"- ⚠️ `{path}`: {problem}" for problem in problems.to_report)
        if not problems.must_fix and not problems.to_report:
            summary.append(f"- ✅ `{path}`")

    # only problems that customers notice fail the check
    assert not problems.must_fix, f"{path} has problems customers will notice"
