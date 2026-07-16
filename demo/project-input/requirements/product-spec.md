# Subscription lifecycle — product specification

Version: 2.1  
Owner: Subscription Product Team

## Upgrade

1. A signed-in customer may upgrade only a subscription owned by that customer.
2. The upgrade becomes effective immediately.
3. The customer is charged only the prorated difference for the remainder of
   the current billing period.
4. Monetary calculations use integer minor units and must never create a
   negative charge.

## Refund

1. A customer may request a refund within **14 calendar days** of the upgrade.
2. Eligibility is evaluated in the customer's configured billing timezone.
3. A successful refund returns the upgrade charge, not the full historic value
   of the subscription.
4. A refund cannot be issued twice for the same upgrade.

## Payment callbacks

1. Payment providers may deliver the same callback more than once.
2. Reprocessing the same provider event must not create another charge, state
   transition, or customer notification.

## Notifications

1. Send one confirmation after a successful upgrade.
2. Send one confirmation after a successful refund.
3. Do not send success notifications when the financial operation fails.

