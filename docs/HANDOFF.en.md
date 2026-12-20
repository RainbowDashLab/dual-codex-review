[简体中文](HANDOFF.md) · [Home](../README.md)

# Handoffs across stages

One chat builds and another reviews independently. The owner chooses the recipient, scope and release point. Copy messages manually or authorize a specific chat to relay them where supported. The templates run no service and monitor no conversations.

## Before work starts

Separate standing constraints from the current task. Include the applicable agreements so the recipient has more than the last two messages. A task card is enough for a small change.

| Material | What the recipient needs |
| --- | --- |
| Entry point | Stage, revision, goal, protected behavior, prerequisites and stop conditions |
| Agreements | Current safety and quality requirements, remaining permissions and superseded instructions |
| Evidence | Stable version, candidate, original failure, invariants and open hypotheses |
| Upstream options | Version, license, limits, trials, cost and reasons for adoption or rejection |
| Acceptance | Original example, similar wording with different intent, boundary cases and recovery |
| Handoff | Next action, owner, result location and pending decisions. Keep blind cases with the reviewer |

Use one directory or ZIP per stage. Include a file manifest and store the package digest separately. For a shared folder, send the relative path and digest. Across machines, confirm access first. Keep secrets, private logs and unpublished code out of public repositories. A digest checks consistency but cannot authenticate the source.

## From review to delivery

1. **Review quietly.** Record expectations from the task card before reading results. Locate the first divergence. Distinguish reading about an upstream option, borrowing its design, prototyping it, comparing on identical inputs and integrating it. Ask why custom code is needed. Check generalization and regressions.
2. **Preview the message.** For important changes, show the owner the target chat, full text and referenced materials first. Send only within explicit authorization. Stay silent when asked only to observe. Ask before expanding scope.
3. **Advance on evidence.** Hand over the next package only after verified completion or an explicit change of scope. Check the version, manifest, live state and permissions. Investigate missing files, conflicts and uncertain delivery before retrying. A repeated stage and digest must not restart work.
4. **Separate the records.** Log dispatch, acknowledgment, evidence of work and acceptance independently. Preserve blockers. Keep referenced packages in place, archive unique history and check every file and dependency before removing duplicates.

## Copy and fill in

> At the next safe point, check stage ____, revision ____. Materials ____, digest ____. Keep ____ and change only ____. Verified ____, unknown ____. Compare ____ with ____ using counterexample ____. Stop repeating trials if no outcome can change the decision about ____. Do not ____. Record evidence at ____ and advance when ____.

For a missing order at midnight, find whether the query, time zone conversion or display dropped it. Test the last millisecond of the day and midnight, then change the date. Check the report after the query boundary passes. The owner still controls release.
