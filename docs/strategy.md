# QA strategy: my first 90 days

## First three steps

1. **Map the risk (weeks 1-2).** Learn the product, talk to the UX designers and the implementation manager who test today, and rank the flows by what breaks most and costs most.
2. **Protect buying a phone (by week 4).** A first version of the pull request gate: a few automated tests for the riskiest flow. It only reports for two weeks, and starts blocking once it has had no false alarms.
3. **Make it easy to pick up (by week 8).** A working example, clear rules and shared AI instructions, so developers can add tests for their own features, end-to-end included. The most troublesome flows come next.

Sprint work runs alongside from week 1.

**What I would not do**

- Cover everything with end-to-end tests. They are slow and need upkeep, so only risky flows get one.
- Replace manual testing with automation. People notice what a script doesn't.
- Take over the testing that developers and designers do today. I would become the bottleneck.

## Who owns what

- **Developers:** unit and integration tests, and end-to-end tests for their own features. Whoever made the change fixes the red test.
- **QA:** the test foundation, exploratory testing of risky changes, severity rules and the go/no-go call. If a Product Owner disagrees, we decide with the Lead Developer and write down the risk.

How developers come to own their part: we start by pairing on one real test. In refinement, each story gets acceptance criteria and a short test plan: what we test, at which level, and who does it. I review their tests and they review mine. The tests live in the shop's repository, or close to it, so a feature and its test change together.

## What runs when

| When | What |
|---|---|
| Pull request, blocks | Most tests: unit and integration, including prices and VAT per country, plus every end-to-end test the change may affect. 10 minutes, longer for shared code |
| After every deploy to acceptance, EU and US | One order with a test payment and its confirmation email. A red test needs a go/no-go decision |
| Every night, acceptance | All end-to-end tests, in more countries, languages and browsers. Not blocking |
| Weekly, live site | Public pages, because editors change them outside releases. No orders or forms |
| Manual | New features, real devices, visual checks. Per launch: a test plan with peak traffic |

## Bug severity

| Level | Example | Release |
|---|---|---|
| S1 Critical | Customers are charged the wrong amount. | Stop, or roll back. Already live: fix it before anything else |
| S2 High | Choosing a color and quickly clicking "Add to cart" adds the previous color (real, seen on the live shop). | Hold if it's new. Already live: an owner and the next sprint |
| S3 Medium | The confirmation email shows the wrong price, but the charge is right. | Release, with an owner and a fix date |
| S4 Low | The gallery can't be swiped, but the arrows work. | Release, goes to the backlog |
