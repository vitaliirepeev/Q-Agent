"""Synthetic service used only for the public Q-Agent demonstration."""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Dict, List


@dataclass
class Subscription:
    id: str
    user_id: str
    plan: str
    monthly_price_cents: int
    billing_timezone: str
    period_end: datetime
    last_upgrade_at: datetime | None = None
    last_upgrade_charge_cents: int = 0
    refunded: bool = False


class SubscriptionRepository:
    def __init__(self, subscriptions: List[Subscription]):
        self._items: Dict[str, Subscription] = {
            subscription.id: subscription for subscription in subscriptions
        }

    def get(self, subscription_id: str) -> Subscription:
        return self._items[subscription_id]

    def save(self, subscription: Subscription) -> None:
        self._items[subscription.id] = subscription


class NotificationGateway:
    def __init__(self):
        self.sent: List[dict] = []

    def send(self, user_id: str, template: str, subscription_id: str) -> None:
        self.sent.append(
            {
                "user_id": user_id,
                "template": template,
                "subscription_id": subscription_id,
            }
        )


class SubscriptionService:
    PLAN_PRICES = {"basic": 1_000, "plus": 2_000, "pro": 4_000}

    def __init__(
        self,
        repository: SubscriptionRepository,
        notifications: NotificationGateway,
    ):
        self.repository = repository
        self.notifications = notifications
        self.ledger: List[dict] = []

    def upgrade(
        self,
        subscription_id: str,
        requesting_user_id: str,
        new_plan: str,
        now: datetime,
    ) -> dict:
        subscription = self.repository.get(subscription_id)
        new_price = self.PLAN_PRICES[new_plan]
        remaining = max((subscription.period_end - now).days, 0)
        price_difference = new_price - subscription.monthly_price_cents
        charge_cents = round(price_difference * remaining / 30)

        subscription.plan = new_plan
        subscription.monthly_price_cents = new_price
        subscription.last_upgrade_at = now
        subscription.last_upgrade_charge_cents = charge_cents
        subscription.refunded = False
        self.repository.save(subscription)

        self.ledger.append(
            {
                "type": "upgrade_charge",
                "subscription_id": subscription_id,
                "amount_cents": charge_cents,
            }
        )
        self.notifications.send(
            subscription.user_id, "upgrade-confirmed", subscription_id
        )

        return {
            "status": 200,
            "plan": new_plan,
            "charged_cents": charge_cents,
        }

    def request_refund(
        self,
        subscription_id: str,
        requesting_user_id: str,
        now: datetime,
    ) -> dict:
        subscription = self.repository.get(subscription_id)

        if subscription.user_id != requesting_user_id:
            return {"status": 404}
        if subscription.last_upgrade_at is None:
            return {"status": 409, "error": "nothing_to_refund"}
        if now - subscription.last_upgrade_at > timedelta(days=7):
            return {"status": 409, "error": "refund_window_closed"}
        if subscription.refunded:
            return {"status": 409, "error": "already_refunded"}

        subscription.refunded = True
        self.repository.save(subscription)
        self.ledger.append(
            {
                "type": "refund",
                "subscription_id": subscription_id,
                "amount_cents": subscription.last_upgrade_charge_cents,
            }
        )
        self.notifications.send(
            subscription.user_id, "refund-confirmed", subscription_id
        )
        return {
            "status": 200,
            "refunded_cents": subscription.last_upgrade_charge_cents,
        }

    def handle_payment_callback(
        self,
        event_id: str,
        subscription_id: str,
        event_type: str,
    ) -> dict:
        subscription = self.repository.get(subscription_id)
        self.ledger.append(
            {
                "type": event_type,
                "event_id": event_id,
                "subscription_id": subscription_id,
            }
        )
        self.notifications.send(
            subscription.user_id, f"payment-{event_type}", subscription_id
        )
        return {"status": 200, "event_id": event_id}

