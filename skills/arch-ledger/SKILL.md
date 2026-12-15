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

## Persist and resume review rounds

Consume the original receipts under the [review artifact contract](../arch-review/references/review-artifact.md). Store them in `reviews/<reviewId>.json` beside the selected ledger, subject to project storage and access rules. Preserve original bytes and record the actual round identity, receipt locators, scope and candidate. Use the existing authorized host/project artifact surface to retain original returns as soon as available, before relying on conversational context alone. Record a recovery locator only if the bytes can actually be recovered. No new storage service is required.

Validate incoming receipts with the referenced native JSON Schema and semantic checks; read back the saved content. For a failed write or interrupted S10, recover the original bytes and IDs from the actual locator. Check destination: identical content is success; different content at the same identity is a conflict; absent content may be written from the original. Never overwrite conflicting evidence or rerun reviewers solely to retry a write. If the original is lost, record the missing evidence and stop that attempt; a later explicitly requested review has new IDs and links the incomplete attempt. Without an authorized destination or recoverable source report the blocker in the available authorized context, with no false saved status or invented locator. When native validation cannot run, preserve the provisional receipt and mark validation NOT_VERIFIED.

Persist S4 discovery at S5 before execution; S10 links it. At S10 record every terminal attempt including early blocked states; store only actual receipts and state failure evidence, never fabricate unattempted S9 results. Use one round subsection with separate review completion, verdict, acceptance, validation, persistence and next route. S11 adds its learning outcome and references to this checkpoint and reads back the update; an unavailable checkpoint remains an explicit blocker. Historical receipts stay immutable and refer to their original workflow/schema revision; new receipts use the current schema only.

## What To Record

Append one section per cycle and one subsection per review round using its roundId. On retry locate that subsection; preserve existing evidence and update only persistence/learning outcomes.

```markdown
## Cycle N - YYYY-MM-DD - <scope>

### Review round <roundId>
- Mode and authorized scope:
- Source candidate, workflow and rule revisions:
- Context / plan locator:
- Source review receipts (reviewIds and paths):
- Review completion and circuit verdicts:
- Overall acceptance:
- Validation and persistence/readback status, failure reason and available recovery locator:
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
