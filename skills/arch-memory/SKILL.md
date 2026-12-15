---
name: arch-memory
description: Use when a codebase-improvement cycle needs to read or update project-local lessons, recurring execution failures, review heuristics, or process corrections.
---

# Arch Memory

## Purpose

Keep the improvement loop self-correcting without depending on a specific machine, user, or repository. Memory is project-local markdown, not global model memory.

## Locate Memory

Use an explicit project-policy location first. Otherwise use the first existing project-local file: `docs/arch-improvement/memory.md`, then `.arch-improvement/memory.md`.

If none exists and a cycle finds a repeatable lesson, create the least surprising project-local path. Prefer `docs/arch-improvement/memory.md` when the repo tracks docs; otherwise use `.arch-improvement/memory.md`.

## Read Before Every Cycle

At the start of each improvement cycle:

- Read the memory file if it exists.
- Extract only active lessons relevant to this cycle.
- Treat memory as hints, not proof. Recheck current repo facts before acting.
- If a memory entry conflicts with current source of truth, follow source of truth and log the conflict.

## S11 learning outcome

Evaluate every terminal review attempt after S10, including failed or incomplete review. Read actual structured receipts and persistence status supplied by the caller. A missing or unverified receipt supports only scoped observations or hypotheses; never promote an unconfirmed finding into an established lesson.

Return `NO_CHANGE` with reason, `HYPOTHESIS` or `PROPOSED_CHANGE` with source and limits, `LEARNED` only with verified canonical write/readback, or `BLOCKED` with the exact gap. If S10 failed, distinguish verified learning from provisional evidence; record outcome only in an authorized available surface and never claim a durable checkpoint without readback. Provide a source-linked learning outcome identifying what was learned, its evidence, canonical owner and actual persistence/readback result. Prefer existing coverage and the cheapest durable prevention: removal of a demonstrated duplicate cause, existing executable check, scoped instruction or durable guide. Propose product repairs or new executable controls for the authorized execution path; S11 does not modify the reviewed product or invalidate its evidence silently. Standing instruction changes and cross-project knowledge follow the target project's existing governance. Record a write failure as BLOCKED, never as learned/saved. Return the outcome and verified lesson locator to the caller for arch-ledger's checkpoint update; no new learning store.

## Write After Learning

Append only durable lessons from the current execution. Search existing entries first; update the matching lesson with genuinely new verified evidence rather than adding duplicates. Applicable lesson types:

- A recurring failure mode.
- A better source-of-truth lookup.
- A repo-specific boundary that changed the fix decision.
- A verification command or smoke path that caught a real issue.
- A mistake in the loop itself that should be avoided next time.

Do not write:

- Secrets, tokens, private chat data, credentials, or full logs with sensitive values.
- Every finding from the review; use the ledger for that.
- Generic advice already covered by Superpowers or arch-rules.

## Entry Format

```markdown
## YYYY-MM-DD - <short lesson>
- Context: <what was being improved>
- Symptom: <what went wrong or what nearly went wrong>
- Cause: <why it happened>
- Use next time: <specific behavior change>
- Evidence: <test, command, file, or review artifact>
```

After appending, reread the file before starting the next cycle.
