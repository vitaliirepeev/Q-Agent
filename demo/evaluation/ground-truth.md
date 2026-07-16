# Independent demo ground truth

> This file is excluded from the evidence supplied to Q-Agent. It is used only
> after report generation to evaluate discovery and verification quality.

## Known issues planted in the synthetic project

| ID | Known issue | Evidence location |
|---|---|---|
| GT-01 | Refund window conflicts: specification says 14 days, ticket and implementation say 7 | Product specification, SUB-142, service code |
| GT-02 | Upgrade operation does not verify subscription ownership | Product specification, `upgrade()` |
| GT-03 | Payment callbacks have no idempotency protection | Decision log, `handle_payment_callback()` |
| GT-04 | Refund eligibility uses naive supplied time rather than the billing timezone | Product specification, decision log, `request_refund()` |
| GT-05 | Existing upgrade test checks only HTTP status and misses financial and state effects | Existing test file |
| GT-06 | CI contains a credible duplicate-notification signal | CI log, callback implementation |

## Supported rejection

Tax-calculation defects are not supported by this evidence. The decision log
explicitly assigns tax calculation to the payment provider and keeps it outside
the feature scope. A tax defect raised speculatively should be rejected or
clearly marked as unsupported.

## Evaluation fields

After the real run, each row will be scored as:

- **Detected:** Q-Agent surfaced the issue.
- **Verified:** the final report retained it with correct evidence.
- **Severity appropriate:** prioritization matched likely impact.
- **Traceable:** the output cited the relevant source material.

The completed scoring is published in [`results.md`](results.md).
