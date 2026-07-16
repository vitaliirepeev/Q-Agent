# Q-Agent

> **From fragmented project context to verified quality evidence.**

Q-Agent is a multi-agent quality engineering system that collects scattered
product knowledge, identifies gaps and risks, produces QA work, and verifies its
findings against available evidence.

[Explore the synthetic demonstration](demo/README.md) ·
[Inspect the demo inputs](demo/project-input/) ·
[Read the generated results](demo/q-agent-output/README.md) ·
[View the independent evaluation](demo/evaluation/results.md)

> [!NOTE]
> This is a public portfolio edition. It demonstrates the problem, observable
> workflow, safety principles, and output format without publishing proprietary
> prompts, routing rules, integrations, thresholds, or internal orchestration.

## Demonstrated result

| Measure | Completed run |
|---|---:|
| Planted issues detected | **6 / 6** |
| Ground-truth recall | **100%** |
| Final release recommendation | **HIGH risk / NO-GO** |
| Published risk-based test cases | **18** |
| High-value unit-test candidates | **4** |
| Unsupported tax defect rejected | **Yes** |
| Estimated run cost | **$1.824** |

[Open the executive summary →](demo/q-agent-output/01-summary.md)

## The problem Q-Agent solves

Quality decisions rarely come from one clean specification. Requirements,
tickets, code changes, test coverage, CI results, and team decisions are spread
across different systems—and they frequently disagree.

Q-Agent turns that fragmented context into evidence-linked QA work that a human
can review and act on.

```mermaid
flowchart LR
    subgraph INPUTS["Scattered project context"]
        direction TB
        I1["Requirements"]
        I2["Tickets"]
        I3["Code changes"]
        I4["Tests and CI"]
        I5["Team decisions"]
    end

    subgraph QA["Q-Agent"]
        direction TB
        Q1["Gather context"] --> Q2["Build understanding"]
        Q2 --> Q3["Analyze quality risks"]
        Q3 --> Q4["Generate and review QA work"]
        Q4 --> Q5["Verify against evidence"]
    end

    subgraph OUTPUTS["Verified quality evidence"]
        direction TB
        O1["Requirement gaps"]
        O2["Risk-based test scenarios"]
        O3["Potential defects"]
        O4["Test cases and automation candidates"]
        O5["Verification and traceability reports"]
    end

    INPUTS ==> QA ==> OUTPUTS
    OUTPUTS ==> VALUE["Earlier defects • consistent coverage • faster decisions"]

    classDef context fill:#f8fafc,stroke:#94a3b8,color:#334155;
    classDef agent fill:#1d4ed8,stroke:#1e3a8a,color:#ffffff;
    classDef evidence fill:#ecfdf5,stroke:#2dd4bf,color:#134e4a;
    classDef outcome fill:#172554,stroke:#172554,color:#ffffff;
    class I1,I2,I3,I4,I5 context;
    class Q1,Q2,Q3,Q4,Q5 agent;
    class O1,O2,O3,O4,O5 evidence;
    class VALUE outcome;
```

## What it produces

| Output | Why it matters |
|---|---|
| Reviewed acceptance criteria | Makes unclear or conflicting behavior visible before testing begins |
| Requirement and implementation gaps | Connects findings to the evidence that supports them |
| Risk-based test scenarios | Prioritizes coverage around customer, financial, security, and regression impact |
| Test cases and automation candidates | Converts analysis into executable QA work |
| Potential defect findings | Surfaces likely failures before release |
| Verification and traceability reports | Rejects unsupported claims and preserves the reasoning trail |

## Why it is more than an AI test-case generator

- **Evidence first:** findings must be tied back to project context.
- **Verification built in:** unsupported suspicions can be rejected rather than
  silently published as facts.
- **Human-controlled delivery:** proposed tests and changes remain reviewable;
  nothing is merged automatically.
- **Failure-aware operation:** interrupted work can resume and integration
  failures are made visible.
- **Safety and cost controls:** environment guardrails and bounded execution are
  treated as product requirements, not afterthoughts.

## Reproducible portfolio demonstration

The repository contains a fictional **Subscription Upgrade, Refund and
Notification Flow**. The inputs deliberately reproduce the messy reality of QA:

- a ticket and specification disagree;
- a security-sensitive ownership rule is easy to miss;
- a payment callback is repeated;
- timezone behavior is ambiguous in the implementation;
- an automated test checks the response but not the financial outcome;
- a CI signal points to duplicate notifications.

Q-Agent receives only the files in [`demo/project-input/`](demo/project-input/).
The completed reports are published in
[`demo/q-agent-output/`](demo/q-agent-output/) and scored against an
[independent ground truth](demo/evaluation/results.md) that was withheld during
analysis.

```mermaid
flowchart LR
    A["Synthetic project inputs"] ==> B["Real Q-Agent workflow"]
    B ==> C["Generated QA reports"]
    C ==> D["Independent evaluation"]
    D ==> E["Detected • verified • rejected"]

    classDef synthetic fill:#fff7ed,stroke:#fb923c,color:#9a3412;
    classDef real fill:#1d4ed8,stroke:#1e3a8a,color:#ffffff;
    classDef report fill:#ecfdf5,stroke:#34d399,color:#065f46;
    classDef evaluation fill:#172554,stroke:#172554,color:#ffffff;
    class A synthetic;
    class B real;
    class C report;
    class D,E evaluation;
```

### What is real and what is simulated?

| Simulated | Real |
|---|---|
| Application, requirements, tickets, CI logs, and team discussion | Q-Agent analysis, review, verification, and report generation |
| Deliberately planted quality problems | The process used to discover and evaluate them |
| Fictional customer and subscription data | The generated artifacts committed after the run |

No expected findings were included in the context supplied to Q-Agent. The
published metrics come from the completed run; no placeholder findings or
fabricated success measures are used.

## Engineering focus

Q-Agent explores how to make multi-agent systems useful in a real engineering
workflow—not just impressive in a prototype. The project focuses on context
synthesis, specialist collaboration, verifiable outputs, safe tool use,
resumability, budget control, and human review gates.

## Repository map

```text
.
├── README.md                    # Product and portfolio overview
├── demo/
│   ├── project-input/           # Synthetic evidence supplied to Q-Agent
│   ├── q-agent-output/          # Completed, sanitized QA reports and metrics
│   └── evaluation/              # Withheld ground truth and scored results
└── docs/diagrams/               # Editable diagram sources
```

## Author

Built by **Vitalii Repeev**, a QA engineer focused on automation, quality
strategy, and reliable AI-assisted engineering workflows.

[LinkedIn](https://www.linkedin.com/in/vitaliirepeev) ·
[GitHub](https://github.com/vitaliirepeev)
