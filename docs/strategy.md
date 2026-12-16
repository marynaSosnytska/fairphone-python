# QA strategy: my first 90 days

## First three steps

1. **Analyze the product risks (weeks 1-2).** Learn the product, talk to the people who test today, and rank the flows by how likely they are to fail and what a failure costs.
2. **Automate the riskiest flow first (by week 4).** A first version of the pull request gate: a few automated smoke tests for the riskiest flow. It doesn't block anything for the first two weeks. After two weeks without false positives, it becomes a required check.
3. **Make the framework easy to use (by week 8).** Developers use the smoke tests from step 2 as a template, with short guidelines and shared AI instructions, to write tests for their own features, including end-to-end. Next, we automate the other high-risk flows, starting with the ones that have the most bugs.

Sprint work runs alongside from week 1.

**What I would not do**

- Cover everything with end-to-end tests. They are slow and expensive to maintain, so only high-risk flows get one.
- Replace manual testing with automation. People notice what a script doesn't.
- Take over the testing that developers and designers do today. I would become the bottleneck.

## Test levels and ownership

- **Developers:** unit and integration tests, and end-to-end tests when their feature touches a high-risk flow. If a change breaks a test, whoever made the change fixes it.
- **QA:** the test automation framework, exploratory testing of high-risk changes, severity rules and the go/no-go call. If a Product Owner disagrees with the call, we decide with the Lead Developer and record the risk.

How developers come to own their part: we start by pairing on one real test. In refinement, each story gets acceptance criteria and a short test approach: what we test, at which level, and who does it. I review their tests and they review mine. The tests live in the shop's repository, or close to it, so a feature and its tests change together.

## Test runs and quality gates

| When | What | If it fails |
|---|---|---|
| Every pull request (10 minutes, longer for shared code) | Unit and integration tests, including prices and VAT per country, plus end-to-end regression tests for the affected areas | Blocks the merge |
| After every deploy to acceptance, EU and US | Smoke test: one order with a test payment and its confirmation email | Needs a go/no-go decision |
| Every night on acceptance | Full end-to-end regression suite, in more countries, languages and browsers | Doesn't block, triaged the next morning |
| Weekly on the live site | Check of public pages, because editors change them outside releases. No orders or forms | Doesn't block, reported to the content editors |
| Manual | New features, real devices and visual checks. Per launch: a test plan that covers peak load | Each bug gets a severity, which decides the release |

## Bug severity

| Severity | Example | What it means for a release |
|---|---|---|
| S1 Critical | Customers are charged the wrong amount | Don't release, or roll back if it's already out. Fix it before anything else |
| S2 High | Choosing a color and quickly clicking "Add to cart" adds the previous color (real, seen on the live shop) | Hold if this release introduced it. Already live: assign an owner and fix it in the next sprint |
| S3 Medium | The confirmation email shows the wrong price, but the charge is right | Release, with an owner and a fix date |
| S4 Low | The gallery can't be swiped, but the arrows work | Release, goes to the backlog |
