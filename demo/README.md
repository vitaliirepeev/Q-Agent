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

**Completed successfully.** Q-Agent processed the self-contained evidence,
produced a HIGH-risk / NO-GO recommendation, detected all six planted issues,
generated reviewed test coverage, and rejected unsupported tax speculation.

| Result | Value |
|---|---:|
| Known issues detected | **6 / 6** |
| Ground-truth recall | **100%** |
| Published risk-based tests | **18** |
| Unit-test candidates | **4** |
| Output-token cost (input and cached tokens not included) | **$1.82** |

- [Read the generated QA artifacts](q-agent-output/README.md)
- [Open the executive summary](q-agent-output/01-summary.md)
- [Review the independent evaluation](evaluation/results.md)

The public artifacts were sanitized for portfolio use: personal paths,
unrelated environment information, archive metadata, and experimental voice
styling were removed without changing the accepted evidence or conclusions.
