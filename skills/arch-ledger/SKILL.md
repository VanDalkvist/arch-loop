---
name: arch-ledger
description: Use when an arch-improvement cycle needs durable markdown records of findings, fix decisions, patches, skipped style issues, verification, residual risk, and cycle outcomes.
---

# Arch Ledger

## Purpose

Keep detailed review and repair history outside the chat. The final user answer stays short; the ledger carries the trace.

## Locate Ledger

Use the first existing project-local file:

1. `docs/arch-improvement/review-log.md`
2. `.arch-improvement/review-log.md`
3. A project-policy equivalent named by local instructions.

If none exists, create the same directory family selected by `arch-memory`.

## Persist review rounds

For S4/S9 consume original structured receipts under the [review artifact contract](../arch-review/references/review-artifact.md). Store them in `reviews/<reviewId>.json` beside the selected ledger; record relative locators and exact candidate identity in the cycle section. Use existing project-approved storage and access boundaries. Review IDs are immutable per attempt; compare existing content before a retry, reuse an identical receipt, and record a conflict rather than overwriting different evidence. Do not duplicate a cycle/round entry on retry.

Validate against the referenced native JSON Schema with available trusted tooling, check semantic invariants from the contract and read actual saved content back. If validation or write/readback cannot be completed, preserve available sanitized receipt (or a failure receipt) through the authorized path, name the exact gap, and return BLOCKED or NOT_VERIFIED persistence. Do not fabricate missing findings or rerun reviewers solely because a write failed.

Persist the S4 discovery receipt at S5 before execution; S10 links it rather than rewriting it. S10 records every terminal attempt, including FAIL, BLOCKED and NOT_RUN. The human ledger references original receipts and preserves triage, repair and follow-up decisions; render summaries from those fields without reclassifying evidence. Record overall verification, persistence status, unresolved checks and the next permissible route. S11 adds its learning outcome and links to the same checkpoint; verify the updated record. A failed checkpoint write remains explicit.

## What To Record

Append one section per cycle and one subsection per review round using its roundId. On retry locate that subsection; preserve existing evidence and update only persistence/learning outcomes.

```markdown
## Cycle N - YYYY-MM-DD - <scope>

### Review round <roundId>
- Mode and authorized scope:
- Source candidate, workflow and rule revisions:
- Context / plan locator:
- Source review receipts (reviewIds and paths):
- Completion and acceptance verdict:
- Persistence/readback status and failure reason:
- Learning outcome and references (S11):
- Next permissible route / resume locator:

### Context
- Branch:
- Source docs:
- Architecture gates:
- Memory entries used:

### Findings
- [P1] <title> - fix-now | log-only | blocked
  - Evidence:
  - Impact:
  - Rule:

### Fixes Applied
- <finding title>
  - Changed:
  - Tests:
  - Architecture check:

### Logged Only
- <item> - <why it was not fixed>

### Verification
- Command/check:
- Result:

### Residual Risk
- ...

### Lessons For Memory
- ...
```

## Logging Rules

- Log all findings with their actual severity, confirmation and disposition. Preserve open or blocked P0–P2 even when deferred. Only optional observations are `log-only` by default.
- Keep sensitive data out of the ledger. Redact tokens, secrets, chat contents, private user data, and provider credentials.
- Include enough evidence that a later agent can recheck the issue without trusting the prior agent.
- If the repo uses issue tracker IDs, include them, but do not require any external system.

## Final Response Shape

Summarize:

- Fixed: count and titles.
- Logged only: count.
- Blocked: count and reason.
- Verification: commands/checks.
- Review round ID, acceptance and completion status.
- Persistence/readback and learning outcome.
- Ledger/checkpoint path or exact blocker.
