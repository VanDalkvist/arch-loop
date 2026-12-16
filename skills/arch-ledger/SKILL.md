---
name: arch-ledger
description: Use when an arch-improvement cycle needs durable markdown records of findings, fix decisions, patches, skipped style issues, verification, residual risk, and cycle outcomes.
---

# Arch Ledger

## Purpose

Own durable source receipt storage, decision history and recoverable round checkpoints. Keep the trace outside chat. Finding semantics belong to arch-review, review evidence to original producers, and lessons to arch-memory.

## Locate Ledger

Use an explicit project-policy location first. Otherwise use the first existing project-local file: `docs/arch-improvement/review-log.md`, then `.arch-improvement/review-log.md`. If none exists, create the same directory family selected by `arch-memory`. Do not silently switch between conflicting locations; preserve existing evidence and follow the authorized owner location.

## Recover prior findings

At S5/S9 recover relevant prior round references and decision history from the authorized ledger and original receipts. Supply the actual original finding IDs/locators and existing evidence of disposition, including known open findings from earlier relevant rounds that the last receipt omitted. Use recorded workflow/schema provenance for historical evidence, not the current schema to reject older receipts. Follow source references only as needed for this scope; report missing/ambiguous evidence and history gaps. Do not infer closure from missing occurrences, build a second registry, or reclassify findings here; the shared review contract owns reconciliation.

## Persist and resume review rounds

Consume the original receipts under the [review artifact contract](../arch-review/references/review-artifact.md). Store them in `reviews/<reviewId>.json` beside the selected ledger, subject to project storage and access rules. Preserve original bytes and record the actual round identity, receipt locators, scope and candidate. Use the existing authorized host/project artifact surface to retain original returns as soon as available, before relying on conversational context alone. Record a recovery locator only if the bytes can actually be recovered. No new storage service is required.

Validate incoming receipts using the Node.js/TypeScript structure sensor and semantic checks in the referenced contract; read back the saved content. For new receipts use schema v3 and follow the exact semantic validation sequence in the [shared review artifact contract](../arch-review/references/review-artifact.md). Resolve each qualified rule reference against its pinned catalog or local source revision; reconcile coverage against the finalized context map's frozen Review Evidence Set; check semantic identity duplicates, mapping state/reason, requirement effect, circuit ownership, cross-circuit scope and prior references. Schema validity alone does not establish catalog membership, coverage completeness or evidence truth. Enforce unique finding occurrence/finding IDs, unique qualified rule links and semantic coverage keys; for product PASS require exactly one row for each of the three journey classes. NOT_RUN receipts may contain only BLOCKED/NOT_RUN coverage rows. An empty rule-coverage array is meaningful only after the context map proves that no rule checks were selected. Never require a catalog-wide AP matrix. For a failed write or interrupted S10, recover the original bytes and IDs from the actual locator. Check destination: identical content is success; different content at the same identity is a conflict; absent content may be written from the original. Never overwrite conflicting evidence or rerun reviewers solely to retry a write. If the original is lost, record the missing evidence and stop that attempt; a later explicitly requested review has new IDs and links the incomplete attempt. Without an authorized destination or recoverable source report the blocker in the available authorized context, with no false saved status or invented locator. When native validation cannot run, preserve the provisional receipt and mark validation NOT_VERIFIED.

Persist S4 discovery at S5 before execution; S10 links it. At S10 record every terminal attempt including early blocked states; store only actual receipts and state failure evidence, never fabricate unattempted S9 results. Use one round subsection with separate review completion, verdict, acceptance, validation, persistence and next route. At S11 consume arch-memory's returned outcome, update the existing checkpoint and read back the update; an unavailable checkpoint remains an explicit blocker. Historical receipts stay immutable and refer to their original workflow/schema revision; new receipts use the current schema only.

## What To Record

One section per cycle and one subsection per review round using its roundId. On retry locate that subsection; preserve original evidence and prior decisions, update only verified persistence/learning outcomes. Reference the source artifact rather than re-authoring its evidence or taxonomy.

```markdown
## Cycle N - YYYY-MM-DD - <scope>

### Review round <roundId>
- Mode / scope and candidate / governing workflow:
- Context / plan locator:
- Original receipt references:
- Prior-finding reconciliation: original findingId (or unresolved occurrence locator) + receipt ref -> linked current occurrence ref, or explicit unassessed/excluded reason
- Decisions: findingId + receipt ref -> selected/deferred/blocked repair and reason; plan/check reference for any applied fix
- Completion / circuit verdicts / aggregate acceptance:
- Validation / persistence / readback or exact recovery blocker:
- Remaining work / residual risks: references and decision reasons
- Learning outcome and canonical lesson reference (S11):
- Next permissible route / resume locator:
```

Record actual execution evidence not already in a receipt via the existing plan or ledger reference. Human summaries may display original finding titles and severity as projections with stable references; source facts remain authoritative in the receipts. No duplicate full finding list, coverage table or learning narrative. Preserve historical ledger entries unchanged.

## Logging Rules

- Reference original findings and actual decisions; preserve open or blocked P0–P2 even when deferred. Do not reclassify source evidence.
- Keep sensitive data out of the ledger. Redact tokens, secrets, chat contents, private user data, and provider credentials.
- Include enough evidence that a later agent can recheck the issue without trusting the prior agent.
- If the repo uses issue tracker IDs, include them, but do not require any external system.

Return the actual receipt/checkpoint locators, persistence and recovery evidence to the caller. The orchestrator owns the final user report.
