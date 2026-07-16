# Reviewed risk-based test suite — SUB-142

These cases convert the accepted findings and requirements into executable QA
work. The suite intentionally separates confirmed behavior, defect-revealing
coverage, and decisions that require Product clarification.

| ID | Priority | Scenario | Expected result |
|---|---|---|---|
| TC-01 | High | Owner upgrades an active monthly subscription from Basic to Plus | Status is successful; plan changes immediately; response and ledger contain the exact prorated positive charge |
| TC-02 | High | Verify proration across 28-, 29-, 30-, and 31-day billing periods | Charge uses the documented billing-period rule with integer minor units and no drift |
| TC-03 | Critical | A different customer attempts to upgrade the owner's subscription | Request is rejected without revealing existence; plan, ledger, and notifications remain unchanged |
| TC-04 | High | Attempt to use the upgrade path for Pro-to-Basic transition | Operation is rejected or produces a documented non-negative amount; no negative ledger entry is possible |
| TC-05 | High | Owner requests a refund clearly inside both the seven- and 14-day interpretations | Refund succeeds once and returns exactly the stored upgrade charge |
| TC-06 | High | Evaluate refund eligibility around local midnight in multiple billing timezones | Decision follows the customer's billing-calendar boundary, not server-local or naive elapsed time |
| TC-07 | High | Execute the confirmed refund-duration boundary after Product resolves seven versus 14 days | Boundary behavior matches the approved requirement exactly |
| TC-08 | Medium | Owner requests a refund clearly outside both possible windows | Request is rejected; no refund ledger entry or confirmation is created |
| TC-09 | High | Repeat a successful refund for the same upgrade | Second request is rejected and cannot create another financial or notification side effect |
| TC-10 | High | Non-owner requests a refund | Request returns the non-disclosing ownership response; no side effects occur |
| TC-11 | Medium | Request a refund when no upgrade charge exists | Request returns `nothing_to_refund`; state and notifications remain unchanged |
| TC-12 | Critical | Deliver the same provider `event_id` twice | Exactly one event is applied, one ledger entry exists, and one notification is sent |
| TC-13 | High | Deliver two distinct provider event IDs | Both events are processed once and remain independently traceable |
| TC-14 | High | Process a successful provider callback | The defined subscription status transition occurs and the response references the event ID |
| TC-15 | High | Process a failed financial event | No success notification is emitted and no successful financial state is recorded |
| TC-16 | Medium | Use an unknown subscription ID on upgrade, refund, and callback paths | Each path returns a stable not-found domain response rather than an unhandled exception |
| TC-17 | Medium | Request an unknown plan | Request returns a stable validation error; plan, ledger, and notifications remain unchanged |
| TC-18 | Medium | Inspect the existing feature test's assertions | Test verifies plan state, exact amount, ledger entry, ownership, and notification count—not status alone |

## Automation priority

Automate first: **TC-03, TC-04, TC-06, TC-09, TC-12, TC-15, TC-16, and TC-17**.
They protect authorization, money movement, idempotency, boundary behavior, and
error contracts—the paths with the highest regression cost.

## Unit-test candidates

1. `SubscriptionService.upgrade` — ownership enforcement.
2. `SubscriptionService.handle_payment_callback` — same-event idempotency.
3. `SubscriptionService.upgrade` — proration and non-negative charge invariant.
4. `SubscriptionService.request_refund` — billing-timezone calendar eligibility.

## Open product decision

The exact refund-duration boundary remains intentionally unasserted until the
seven-versus-14-day conflict is resolved. This is a controlled test dependency,
not missing QA work.
