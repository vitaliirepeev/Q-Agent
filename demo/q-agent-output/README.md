# Successful Q-Agent demonstration

This directory contains the employer-ready result of a completed Q-Agent run
against the synthetic SUB-142 evidence package. The system received the project
files without access to the independent ground truth, analyzed the feature,
generated QA work, and verified its own conclusions.

## Result at a glance

| Measure | Result |
|---|---:|
| Planted issues detected | **6 / 6** |
| Ground-truth recall | **100%** |
| Final risk | **HIGH** |
| Release recommendation | **NO-GO** |
| Publishable risk-based test cases | **18** |
| High-value unit-test candidates | **4** |
| Unsupported tax defect rejected | **Yes** |
| Measured output tokens | **121,600** |
| Output-token cost (input and cached tokens not included) | **$1.82** |

## Published artifacts

1. [Executive summary](01-summary.md) — decision-ready outcome and prioritized findings.
2. [Code review](03-code-review.md) — evidence-linked implementation defects and coverage gaps.
3. [Requirements traceability](06-spec-diff.md) — specification, ticket, decisions, code, and CI reconciled.
4. [Reviewed test suite](13-test-cases-reviewed.md) — usable risk-based manual and automation scenarios.
5. [Verification report](14-verification.md) — ground-truth evaluation, precision review, and final quality gate.
6. [Run metrics](run-metrics.json) — deterministic public metrics for the completed run.

## Publication integrity

The original generated reports were normalized for public presentation. Personal
filesystem paths, unrelated environment details, Apple archive metadata, and the
experimental conversational voice were removed. An unsupported transport-layer
authentication hypothesis was excluded from the accepted findings because the
evidence package contains no HTTP webhook boundary. The substantive findings,
priorities, evidence links, and measured run values were preserved.

No employer systems, company repositories, proprietary prompts, credentials, or
real customer data are included.
