[简体中文](GUIDE.md) · English

# Dual Codex Review

[Home](../README.md) · [Workflow ZIP](https://github.com/RainbowDashLab/dual-codex-review/archive/refs/heads/main.zip) · [Changelog](../CHANGELOG.en.md)

Open two independent chats. Use manual handoff or authorize a [stage handoff](HANDOFF.en.md). Neither monitors the other or publishes automatically. No service is required.

## Why separate the chats?

An order filter includes 23:59:59 but misses 23:59:59.500 if the database stores milliseconds. A reviewer who picks cases before reading the builder’s report may spot that gap. Check midnight too, so the fix does not pull in tomorrow’s orders. [Walk through the example](EXAMPLE.en.md).

## 1. Set the boundaries

Copy the [task card](../TASK.en.md) into your private project and share one revision with both chats.

| Field | Order filter example |
| --- | --- |
| Goal | Include the entire last day in store time |
| Preserve | Exclude next-day orders |
| Allowed | Modify the query on a development copy with synthetic data |
| Stop | Hand over a candidate. No production data or release |

## 2. Give each chat its role

**A · Builder.** Supply [builder instructions](../BUILD.en.md), the card and a separate working directory. Consider higher reasoning effort for complex changes.

```text
Read BUILD.en.md and the task card. Reproduce the issue, compare solutions, fix and test within scope.
Hand over a frozen build, changes from baseline and test evidence. Keep the report separate and stop.
```

**B · Reviewer.** Supply [reviewer instructions](../REVIEW.en.md), the same card and the baseline. Hold back A’s report. Increase reasoning effort if evidence conflicts or data or permissions are at risk.

```text
Read REVIEW.en.md and the task card. Independently list expectations, counterexamples and overlooked boundaries.
Keep them here. Wait for the candidate before reading the builder’s conclusions.
```

## 3. Hand the frozen candidate to B

```text
Candidate [path or commit], baseline [version]. Inspect changes read-only first.
Then read [report path]. Use REPORT.en.md for your verdict and the smallest retest.
```

Testing requires separate permission and an independent copy. Both chats can share a blind spot. Check actual inputs, versions and results.

| Verdict | Owner’s next step |
| --- | --- |
| Pass | Verify the deliverable, try it and decide whether to ship |
| Return for repair | Send A the reproduction steps. Keep failures and retest affected and mandatory paths on the new candidate |
| Insufficient evidence | Request the smallest decisive check. After two inconclusive repair rounds, the owner decides how to proceed |

## When can review wait?

Let B wait during normal development and long tests. Bring it back for recurring failures, conflicting evidence or a candidate ready to try. Stop and preserve evidence on device protection events or data risks.

Use [the report](../REPORT.en.md) to resume after switching accounts. Check files with [the optional tool](TOOLS.en.md) on Python 3.10+. Run `python -B test_check.py` to check the tool itself. For one chat use [Evidence-Led Engineering](https://github.com/RainbowDashLab/evidence-led-engineering).

## Moving to a new computer

Extract the ZIP outside your project or clone the repository.

```sh
git clone https://github.com/RainbowDashLab/dual-codex-review.git
```

Move your project, real task card and checkpoints separately. Git worktrees separate directories. Access restrictions still apply. This repository contains generic templates, fictional examples and optional tools. No open-source license has been selected.
