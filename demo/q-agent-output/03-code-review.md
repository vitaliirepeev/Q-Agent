# Code review — SUB-142

## Overall assessment

**REQUEST CHANGES.** The implementation contains two release-blocking defects:
missing callback idempotency and missing upgrade ownership enforcement. Money
calculation, refund-calendar, input-validation, notification, and test-coverage
gaps also require correction or explicit product decisions.

## Findings

### Critical — callback replay duplicates side effects

- **Location:** [`handle_payment_callback()`](../project-input/source/subscription_service.py#L131)
- **Evidence:** `event_id` is accepted but never checked; each call appends to the
  ledger and sends a notification.
- **Corroboration:** the decision log defines `event_id` as the idempotency key;
  [`latest-ci.log`](../project-input/ci/latest-ci.log) records two deliveries and
  two notifications where one was expected.
- **Fix:** atomically record processed event IDs before financial or notification
  side effects; replayed events must return the prior result without new effects.
- **Verification:** call the function twice with the same event and assert one
  ledger entry and one notification.

### High — upgrade lacks an ownership check

- **Location:** [`upgrade()`](../project-input/source/subscription_service.py#L60)
- **Evidence:** `requesting_user_id` is unused, while `request_refund()` explicitly
  compares it with `subscription.user_id`.
- **Impact:** one authenticated customer can change and charge another customer's
  subscription.
- **Fix:** return a non-disclosing not-found response on owner mismatch before any
  mutation or side effect.
- **Verification:** attempt a cross-customer upgrade and assert no plan change,
  charge, ledger row, or notification.

### High — refund eligibility uses the wrong time model

- **Location:** [`request_refund()`](../project-input/source/subscription_service.py#L97)
- **Evidence:** the implementation uses an absolute seven-day delta and never
  reads `billing_timezone`.
- **Impact:** customers near calendar boundaries can receive incorrect eligibility
  decisions.
- **Requirement status:** timezone behavior is unambiguous; refund duration is
  blocked by the seven-versus-14-day conflict.
- **Verification:** exercise calendar boundaries in multiple billing timezones
  after Product confirms the duration.

### Medium — lower-priced plans can produce negative charges

- **Location:** [`subscription_service.py:68-71`](../project-input/source/subscription_service.py#L68)
- **Evidence:** `new_price - current_price` can be negative and is not rejected or
  clamped.
- **Impact:** an operation called “upgrade” can create a negative financial entry.
- **Fix:** reject non-upgrade transitions or enforce a non-negative amount with a
  documented downgrade workflow.

### Medium — proration assumes every billing period has 30 days

- **Location:** [`subscription_service.py:71`](../project-input/source/subscription_service.py#L71)
- **Evidence:** the denominator is hard-coded to `30`.
- **Impact:** charges drift on 28-, 29-, and 31-day periods.
- **Fix:** calculate against the actual billing-period length or a documented
  billing convention.

### Medium — unknown identifiers and plans raise raw exceptions

- **Locations:** [`SubscriptionRepository.get()`](../project-input/source/subscription_service.py#L27)
  and [`PLAN_PRICES[new_plan]`](../project-input/source/subscription_service.py#L68)
- **Evidence:** both are unguarded dictionary lookups.
- **Impact:** invalid input becomes an unhandled error rather than a stable 404/400
  response.
- **Fix:** validate at the boundary and return explicit domain errors before state
  changes.

### Medium — callbacks notify without success/failure semantics

- **Location:** [`subscription_service.py:145`](../project-input/source/subscription_service.py#L145)
- **Evidence:** every `event_type` is converted directly into a notification
  template.
- **Impact:** failed financial events can generate success-style communication.
- **Fix:** allowlist provider event types and emit success notifications only after
  confirmed successful financial operations.

## Coverage assessment

The existing test at
[`test_subscription_service.py:35`](../project-input/tests/test_subscription_service.py#L35)
asserts only the returned status. It does not verify authorization, financial
amounts, persisted state, ledger contents, notification counts, refund boundaries,
or callback replay. These gaps are addressed by the published
[reviewed test suite](13-test-cases-reviewed.md).
