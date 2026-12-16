# The go/no-go call

## Decision: go with conditions

We release at 09:00 and send the launch email at 10:00, unless tonight's checks give us a reason to hold one of them.

| Finding | Check tonight | Go | No-go |
|---|---|---|---|
| Add accessory to cart sometimes fails in Safari (WebKit) | Recordings (traces) of the failed runs, then by hand on real iPhones and different connections. Same check on production, to see if the bug is already there. | Only the test is at fault, or it is an old, rare bug and a second tap works. Create a ticket. | This release introduced it, or it fails even once and we can't explain why: hold the release. Old bug, but it happens often or affects the new product: hold the email until it is fixed. |
| UK confirmation email shows prices without VAT | A recent UK order on production: the email against the amount charged. | Only the email is wrong (S3). Create a ticket with an owner and a fix date. | The amount charged is wrong. If this release introduced it, hold the release. If production already does it, tell the Product Owner and finance tonight and hold the launch email for UK customers until it is fixed. |
| Gallery can't be swiped on iOS Safari | None needed. | Customers can still use the arrows (S4). Create a ticket. | Not a reason to hold. |

An old bug is no reason to hold the release, because production has it either way. It can be a reason to hold the email, which sends many more people to it.

Between 09:00 and 10:00 I run the smoke tests on production and add the new product to the cart on an iPhone. If that fails, we roll back or hold the email. The launch date stays; the email may go out later.

Assumptions: we can roll back within the hour, and marketing can hold the email or leave out UK subscribers.

## Message to the team channel

> **Launch: go with conditions.** Release at 09:00, launch email at 10:00.
>
> Two checks tonight:
>
> 1. **Add to cart in Safari.** I'm testing on real iPhones and checking recordings of the failed tests. If this release broke it, or it fails and we can't explain why, we don't release.
> 2. **UK confirmation email without VAT.** Can a developer compare a recent live order's email with the amount charged? If only the email is wrong, we go, with an owner and a fix date. If the charge is wrong and this release caused it, we don't release. If it's an old bug, UK customers don't get the launch email yet.
>
> Not blocking: gallery swipe on iOS. The arrows work.
>
> After the release I'll repeat the smoke tests and the iPhone check on production. If that fails, we roll back or hold the email.
>
> Update here at 19:00, final call at 08:30.

## One thing I would change

A go/no-go check one week before every launch. We go through every open bug and every flaky test, and each one gets a severity, an owner and a decision.

For this to work, retries can't be hidden: a test that only passes after a retry gets a ticket. The Safari test had been failing for two weeks and the VAT bug had been known for months, but both became a problem at 16:00 the day before launch.
