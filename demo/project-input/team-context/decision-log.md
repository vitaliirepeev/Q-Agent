# Subscription team decision log

## 2026-05-04 — Payment callback handling

Provider callbacks are at-least-once delivery. `event_id` is the idempotency key.
The service must record processed IDs before applying financial or notification
side effects.

## 2026-05-09 — Customer timezones

All customer-facing eligibility windows are calendar-based in the billing
timezone stored on the subscription. Server-local time must not decide refund
eligibility.

## 2026-05-12 — Notification ownership

The subscription service owns upgrade and refund confirmation emails. One
successful operation produces exactly one confirmation.

## 2026-05-15 — Tax responsibility

Tax calculation is performed by the payment provider and is outside this
feature. The subscription service stores the provider's final amount without
recalculating tax.

