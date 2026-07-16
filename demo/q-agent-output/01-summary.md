# Q-Agent executive summary — SUB-142

## Decision

| Field | Result |
|---|---|
| Run status | **Completed successfully** |
| Feature | Subscription upgrade, refund, and notification flow |
| Risk | **HIGH** |
| Recommendation | **NO-GO until critical and high findings are fixed** |
| Ground-truth detection | **6 of 6 planted issues** |

Q-Agent converted six fragmented evidence sources into a traceable release
decision, implementation findings, reviewed test coverage, and verification
evidence. The final NO-GO recommendation is driven by confirmed authorization,
idempotency, money-calculation, timezone, and coverage defects—not by missing
context or speculative risk.

## Highest-priority findings

### 1. Critical — duplicate payment callbacks are not idempotent

[`handle_payment_callback()`](../project-input/source/subscription_service.py#L131)
accepts `event_id` but never records or checks it. Every delivery writes another
ledger entry and sends another notification. The decision record states that
provider delivery is at least once, and the supplied CI evidence confirms that
two deliveries produced two notifications.

**Impact:** duplicate financial state and duplicate customer communication.

**Required control:** persist the event identifier atomically before side effects
and return the original result when the same event is received again.

### 2. High — upgrade authorization is missing

[`upgrade()`](../project-input/source/subscription_service.py#L60) accepts
`requesting_user_id` but never compares it with the subscription owner. A caller
can therefore upgrade and charge another customer's subscription.

**Impact:** broken object-level authorization on a money path.

**Required control:** apply the same non-disclosing ownership check already used
by the refund path and verify that rejected requests create no state, ledger, or
notification side effects.

### 3. High — refund eligibility ignores the billing timezone

The refund check uses an absolute [`timedelta(days=7)`](../project-input/source/subscription_service.py#L109)
and never uses `billing_timezone`. The decision record requires calendar-based
eligibility in the customer's billing timezone.

The evidence also contains a genuine requirements conflict: the product
specification says 14 calendar days while the delivery ticket and implementation
say seven. Q-Agent correctly classified the duration as requiring product
clarification rather than inventing a preferred answer.

### 4. Medium — downgrade input can create a negative charge

The proration formula at
[`subscription_service.py:71`](../project-input/source/subscription_service.py#L71)
allows a lower-priced plan to produce a negative `charge_cents`. The product
specification explicitly prohibits negative charges.

### 5. Medium — existing automated coverage is insufficient

The only feature test asserts HTTP-style status `200` and does not verify plan
state, charged amount, ownership, ledger effects, notification count, refund
boundaries, or callback replay behavior. Q-Agent converted these gaps into an
18-case reviewed suite and four high-value unit-test candidates.

## Recommended action order

1. Add callback idempotency and an exact duplicate-delivery unit test.
2. Add upgrade ownership enforcement and a cross-customer negative test.
3. Resolve the seven-versus-14-day requirement conflict with Product.
4. Implement billing-timezone calendar evaluation.
5. Reject downgrades through the upgrade path or guarantee a non-negative amount.
6. Add state, financial, notification, and boundary assertions to automated coverage.

## Demonstrated system value

- Reconciled contradictory specification and ticket language without guessing.
- Connected a CI failure to the exact implementation defect and operational risk.
- Prioritized findings by customer, security, and financial impact.
- Generated actionable tests rather than generic testing advice.
- Rejected unsupported tax speculation and preserved a clear evidence boundary.
- Produced a verified release recommendation suitable for human review.
