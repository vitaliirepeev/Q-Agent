# Q-Agent synthetic demonstration

This demonstration lets a reviewer see Q-Agent analyze a realistic but entirely
fictional feature without exposing employer data or proprietary integrations.

## Scenario

**Subscription Upgrade, Refund and Notification Flow**

A customer can upgrade a paid subscription, receive a prorated charge, request
a refund, and receive a notification. The apparently simple feature crosses
authorization, money movement, time calculations, asynchronous callbacks, and
customer communication.

## Evidence supplied to Q-Agent

| Source | File |
|---|---|
| Product specification | [`project-input/requirements/product-spec.md`](project-input/requirements/product-spec.md) |
| Delivery ticket | [`project-input/tickets/SUB-142.md`](project-input/tickets/SUB-142.md) |
| Team decision record | [`project-input/team-context/decision-log.md`](project-input/team-context/decision-log.md) |
| Implementation | [`project-input/source/subscription_service.py`](project-input/source/subscription_service.py) |
| Existing test | [`project-input/tests/test_subscription_service.py`](project-input/tests/test_subscription_service.py) |
| CI signal | [`project-input/ci/latest-ci.log`](project-input/ci/latest-ci.log) |

The files intentionally contain contradictions, missing safeguards, incomplete
coverage, and a production-like runtime signal. They do **not** contain a list
of expected findings.

## Evaluation boundary

During the run, Q-Agent is restricted to `project-input/`. Only after report
generation are its findings compared with
[`evaluation/ground-truth.md`](evaluation/ground-truth.md).

This separation makes it possible to distinguish genuine discovery from a
staged prompt that tells the system what to find.

## Publication status

The synthetic evidence package is ready. Generated output and measured results
will be committed after it is processed by the real Q-Agent pipeline.

