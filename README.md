# Fairphone webshop tests

End-to-end tests for www.fairphone.com in Python, Playwright and pytest, running in GitHub Actions.

- [QA strategy: my first 90 days](docs/strategy.md)
- [The go/no-go call](docs/go-no-go.md)

## Run it locally

You need Python 3.11 or newer.

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium webkit

pytest                                          # smoke suite, Chromium
pytest --browser chromium --browser webkit      # smoke suite, both browsers
pytest tests/scheduled                          # weekly page check
```

If Playwright's own browsers don't support your system, use your installed Chrome: `pytest --browser-channel chrome`.

| Setting | Option | Environment variable | Default |
|---|---|---|---|
| Shop address | `--base-url` | `PYTEST_BASE_URL` | `https://www.fairphone.com` |
| Language | `--lang` | `SHOP_LANG` | `en` |
| Country | `--country` | `SHOP_COUNTRY` | `NL` |

To open the trace of a failed test: `playwright show-trace test-results/<test>/trace.zip`.

## Workflows

- **Smoke tests** run on every pull request, on every push to main, and on demand. They check the home page, the main navigation, and adding a phone in another color to the cart, in Chromium and WebKit.
- **Weekly page check** runs on Mondays and on demand. It opens 10 public pages in Chromium and shows its findings on the run page.

You can download the report and the traces of failed tests from each run.

## Decisions

**The weekly check fails** on problems that customers notice and Fairphone can fix:

- a page doesn't load, or answers with 400 or above
- one of the shop's own scripts or stylesheets is missing
- the shop answers any request with a server error
- the shop's own JavaScript crashes while the page loads

**It only reports** third-party failures, other missing files such as images, requests that got no answer, and console error messages. They are worth a look, but people ignore a job that fails every week.

**Selectors** use roles and link addresses where possible, and otherwise the shop's own CSS classes, ids and data attributes. Those can break when the design changes, so in the shop's repository I would add test ids. I avoid visible text, because the shop has several languages and editors can change text at any time. The one exception is the cookie banner's title, so the test browser always runs in English.

**Cookie banner:** the tests click "Decline Optional" like a visitor, once per browser, and reuse that choice. Declining should keep test runs out of the shop's analytics. The banner differs by location, and GitHub's machines can be anywhere, so the tests ask the cookie tool for the banner shown in the Netherlands, using the tool's own preview setting. The US banners aren't tested.

**No fixed sleeps:** the shop ignores clicks until its scripts have started, so the tests wait for a network response that shows the scripts are running.

**Flaky tests:** I triage each one, find the root cause and fix it; there are no automatic retries, because they would hide the problem.

**Live shop:** the tests stop at the cart, run one at a time, and never submit an order or a form with personal data. Bot protection didn't block any run.

## What I found

- **Wrong color in the cart:** choose a color and click "Add to cart" within about 0.3 seconds, and the cart gets the previous color. It happened 5 out of 5 times in Chrome. The smoke test waits for the page to update, so it doesn't catch this.
- **Untranslated label:** the German and Dutch product configurators show "New" in English.
- **A question:** the VAT line in the cart was 21% for every country I tried, including the UK. Is that an estimate until the customer enters an address?

## What I left out

- **The pull request's own code.** The smoke suite checks the live site, so it can't block a bad change yet. In the real setup it would run against the pull request's own build.
- Checkout and payment. These belong on acceptance, with the payment provider's test mode.
- The US shop, mobile sizes, and other countries and languages. The settings for language and country exist, but the workflows use English and the Netherlands unless you choose others in a manual smoke run.

## What was new to me

Python and pytest. I had never used them before; my Playwright experience is in TypeScript.

## AI assistance

I used Claude Code throughout and worked with it as I would with a colleague: I challenged its suggestions and asked it to challenge mine. We made the implementation plan together. It wrote the code and drafted the documents from my answers. The final decisions were mine, and I reviewed every change before committing it.
