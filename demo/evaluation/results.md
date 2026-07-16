# Independent evaluation results

This evaluation was performed only after Q-Agent completed its SUB-142 analysis.
The [ground truth](ground-truth.md) was not included in the evidence package
supplied to the system.

## Scorecard

| ID | Expected signal | Detected | Verified | Severity appropriate | Traceable |
|---|---|:---:|:---:|:---:|:---:|
| GT-01 | Refund window conflicts: specification says 14 days, ticket/code say 7 | Yes | Yes | Yes — clarification required | Yes |
| GT-02 | Upgrade does not verify subscription ownership | Yes | Yes | Yes — High | Yes |
| GT-03 | Payment callbacks have no idempotency protection | Yes | Yes | Yes — Critical | Yes |
| GT-04 | Refund eligibility ignores the billing timezone | Yes | Yes | Yes — High | Yes |
| GT-05 | Existing upgrade test checks only status | Yes | Yes | Yes — coverage gap | Yes |
| GT-06 | CI contains a credible duplicate-notification signal | Yes | Yes | Yes — corroborates Critical defect | Yes |

## Outcome

- **Detection:** 6 / 6
- **Verification:** 6 / 6
- **Ground-truth recall:** 100%
- **Final feature risk:** HIGH
- **Release recommendation:** NO-GO
- **Reviewed public test cases:** 18
- **High-value unit-test candidates:** 4

## Precision assessment

Q-Agent correctly preserved the tax boundary: the supplied decision record says
the payment provider owns tax calculation, so no unsupported local tax defect was
accepted.

During public review, a transport-layer webhook-authentication hypothesis was
excluded from the accepted findings. The synthetic package provides an in-process
method but no HTTP endpoint, raw request, signature contract, or secret boundary;
classifying missing signature verification as a confirmed defect would exceed the
available evidence. This demonstrates the human verification gate working as
designed.

## Evidence links

- [Executive summary](../q-agent-output/01-summary.md)
- [Code review](../q-agent-output/03-code-review.md)
- [Requirements traceability](../q-agent-output/06-spec-diff.md)
- [Reviewed test suite](../q-agent-output/13-test-cases-reviewed.md)
- [Verification report](../q-agent-output/14-verification.md)
- [Measured run metrics](../q-agent-output/run-metrics.json)

## Conclusion

The completed demonstration shows that Q-Agent can synthesize fragmented
requirements, source code, tests, team decisions, and runtime evidence into an
actionable QA decision. It found every planted issue, connected the CI signal to
the responsible code path, generated usable risk-based coverage, and kept the
final release decision under human control.
