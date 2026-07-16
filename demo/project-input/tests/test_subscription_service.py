"""Existing synthetic coverage supplied to Q-Agent as evidence."""

from datetime import datetime, timedelta
from pathlib import Path
import sys
import unittest

SOURCE_DIR = Path(__file__).resolve().parents[1] / "source"
sys.path.insert(0, str(SOURCE_DIR))

from subscription_service import (  # noqa: E402
    NotificationGateway,
    Subscription,
    SubscriptionRepository,
    SubscriptionService,
)


class SubscriptionServiceTest(unittest.TestCase):
    def setUp(self):
        now = datetime(2026, 6, 10, 10, 0, 0)
        subscription = Subscription(
            id="sub-100",
            user_id="user-7",
            plan="basic",
            monthly_price_cents=1_000,
            billing_timezone="America/Los_Angeles",
            period_end=now + timedelta(days=20),
        )
        self.repository = SubscriptionRepository([subscription])
        self.notifications = NotificationGateway()
        self.service = SubscriptionService(self.repository, self.notifications)
        self.now = now

    def test_customer_can_upgrade(self):
        response = self.service.upgrade(
            subscription_id="sub-100",
            requesting_user_id="user-7",
            new_plan="plus",
            now=self.now,
        )

        self.assertEqual(200, response["status"])


if __name__ == "__main__":
    unittest.main()

