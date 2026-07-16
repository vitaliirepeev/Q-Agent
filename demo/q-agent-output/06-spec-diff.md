# Requirements traceability — SUB-142

Q-Agent reconciled the product specification, delivery ticket, decision record,
implementation, existing test, and CI signal. A finding is accepted only when it
can be traced to supplied evidence.

| ID | Requirement | Implementation evidence | Status | QA response |
|---|---|---|---|---|
| R-01 | Only the owner may upgrade a subscription | `requesting_user_id` is unused in `upgrade()` | **Missing** | Block release; add ownership test |
| R-02 | Upgrade is effective immediately | Plan and price are mutated and saved | **Implemented** | Verify state and response |
| R-03 | Charge only the prorated difference | Difference is prorated with a fixed 30-day denominator | **Partial** | Test real period lengths |
| R-04 | Charge must never be negative | Lower-priced plans produce a negative difference | **Missing** | Reject downgrade or enforce floor |
| R-05 | Upgrade applies to active monthly subscriptions | Model and method have no active/monthly validation | **Missing** | Clarify model and add negative coverage |
| R-06 | Refund is available for 14 calendar days | Ticket and code specify seven days | **Conflict** | Product decision required |
| R-07 | Evaluate refund in billing timezone | `billing_timezone` is never read | **Missing** | Add calendar/timezone implementation and tests |
| R-08 | Refund returns the upgrade charge | Stored upgrade charge is returned | **Implemented** | Verify exact amount |
| R-09 | The same upgrade cannot be refunded twice | `refunded` guard prevents a second refund | **Implemented** | Add replay test |
| R-10 | Provider callbacks are at-least-once | `event_id` is accepted but not persisted | **Missing** | Add idempotency store and duplicate test |
| R-11 | Callback updates subscription status | Method writes a ledger row but no subscription status | **Missing** | Define and verify status transition |
| R-12 | One confirmation per successful operation | Upgrade/refund send once; callback replay sends repeatedly | **Partial** | Assert exact notification count |
| R-13 | Failed operations send no success notification | Callback notifies for every event type | **Missing** | Allowlist successful events |
| R-14 | Tax calculation remains provider-owned | No local tax calculation exists | **Correct boundary** | Reject unsupported tax-defect speculation |

## Confirmed contradiction

The [product specification](../project-input/requirements/product-spec.md#refund)
states **14 calendar days**, while the
[delivery ticket](../project-input/tickets/SUB-142.md#acceptance-criteria) and code
state **seven days**. Q-Agent does not select one source arbitrarily. The duration
remains `NEEDS_CLARIFICATION`; tests use unambiguous inside/outside fixtures until
Product resolves it.

## Evidence-supported rejection

The decision record assigns tax calculation to the payment provider. Q-Agent did
not accept a speculative local tax-calculation defect because no supplied evidence
supports one. This protects the final report from plausible-sounding but ungrounded
claims.
