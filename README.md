# Q-Agent

> **From fragmented project context to verified quality evidence.**

Q-Agent is a multi-agent QA pipeline I designed and built. It reads the ticket,
the code change, the existing tests, and the team's decisions, then produces
risks, test cases, and automated tests, and checks its own findings before
reporting them.

**In its first week of regular use, across 10 product features, it surfaced 10
confirmed defects, five of them in previously untested paths.**

**Start here:** [the report from a sample run](demo/q-agent-output/01-summary.md)
(2-minute read) · [the inputs it was given](demo/project-input/) ·
[how the result was scored](demo/evaluation/results.md)

> [!NOTE]
> The sample is a July 2026 run on fictional data. The working version does
> more, see [Sample and working version](#sample-and-working-version).
> Its source, prompts, and integrations are not public.

## Sample run result

| Measure | Completed run |
|---|---:|
| Planted issues detected | **6 / 6** |
| Final release recommendation | **HIGH risk / NO-GO** |
| Published risk-based test cases | **18** |
| High-value unit-test candidates | **4** |
| Unsupported tax defect rejected | **Yes** |
| Output-token cost (input and cached tokens not included) | **$1.82** |

This is one small synthetic scenario. It shows how the system works; it is not a
benchmark.

**One finding from the run:** a payment callback received an event ID but never
checked it, so a repeated delivery wrote a second ledger entry and sent a second
email. CI had failed on this once and then passed on retry, because the retry
delivered the callback only once. Q-Agent connected the failed run to the code
and did not accept the green retry as proof.

## Sample and working version

| Area | Public sample (July 2026) | Working version (December 2026) |
|---|---|---|
| Scope | Analysis and test design | Also runs API test cases in a test environment and checks open findings there |
| Agents | 24 agents took part in the run | 75 specialized agent definitions; each run uses only the ones it needs |
| Automated tests | Lists candidates | Writes pytest tests, runs them, repairs failures with a retry limit, and opens a merge request |
| Test review | Reviews test cases | Also breaks the tested behavior on purpose to see whether a test fails |
| Findings | Checked against documents and code | A flaw in the code is kept separate from proof that a user can reach it |
| Untested work | Listed as a gap | Too many untested cases, or one on a money or access path, make the run incomplete |
| Unattended runs | None | Scheduled test review in a sandbox, with pushes, outbound network, and credential files blocked for the agents |

Nothing is merged automatically. A person reviews every change.

**The main lesson:** reading code produces many plausible findings, and a large
share of them do not turn out to be defects that users can hit. Running the
product and proving each claim matters more than adding another agent.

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

## How it is built

- **Orchestration:** deterministic JavaScript workflows running in Claude Code.
  Code decides the order, retries, and limits; agents do the judgment work.
- **Agents:** each has one job, its own instructions, and most return a structured
  result that the workflow can check.
- **Plain scripts where possible:** collecting tickets and code changes is done
  by scripts, so facts do not depend on a model's reading of them.
- **Tests for the orchestrator itself:** the workflow code has its own automated
  test suite.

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
