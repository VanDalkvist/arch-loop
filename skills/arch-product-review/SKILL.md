---
name: arch-product-review
description: Black-box synthetic user journey review for CLIs, APIs, agent tools, and UIs. Traverses real user journeys as an outside operator without inspecting internal implementation code.
---

# Arch Product Review (Black-Box Synthetic User Testing)

## Purpose

Independently verify the actual end-to-end user experience by executing real user journeys as an outside operator.

Evaluate the product as a black box: observe what the user or calling agent actually sees, experiences, and encounters, without inspecting internal implementation details.

## Core Invariant: Black-Box Isolation

```
DO NOT READ IMPLEMENTATION SOURCE CODE OR GIT DIFF DURING PRODUCT REVIEW.
INTERACT EXCLUSIVELY THROUGH COMPILED / PRODUCTION SURFACES.
```

- When conducting a product review, you are an external user, downstream consumer, or calling agent.
- Do not inspect internal files, functions, schemas, or git diffs to see how the code is structured (that is the job of unit tests and architecture review).
- **Surface Restriction:** Interact with the system **exclusively through its public compiled/packaged surfaces**:
  - For CLIs/binaries: execute compiled binaries via bash/subprocesses (`node dist/bin/...` or global CLI), NEVER importing internal TypeScript files directly.
  - For services/servers: communicate over real network sockets, HTTP endpoints, or stdio streams.
  - For libraries/SDKs: consume strictly through public exported package entry points (`package.json#exports`), never reaching into internal `src/` modules.

## When To Use

- In state S9 of `arch-loop` as the product verification circuit alongside `arch-implementation-review`.
- When evaluating any feature, bugfix, or refactor to verify that the end-to-end user or operator experience remains intact, coherent, and free of regressions.
- When an implementation passes unit tests but needs verification against actual user expectations, CLI/UI ergonomics, and edge states.

## The Three Golden Journeys (Execution Matrix)

Actively execute real commands or interactions across three mandatory journeys:

### 1. Happy Path (Primary Value Journey — Functional Outcome Invariant)
- Execute the primary intended user flow with realistic, valid inputs.
- **Functional Outcome Invariant (Anti-Receipt Rule):**
  - An acknowledgment receipt (e.g. an acceptance token, task ID ticket, HTTP 202 response, or "task queued" banner) **IS NOT A FINISHED HAPPY PATH**.
  - The journey is complete ONLY when the actual functional deliverable is observed: response streamed/printed, file created, database record persisted, or task outcome verified.
  - Returning an acknowledgment receipt while the underlying operation was never executed or fails silently is classified as **[P1] False Success / Hollow Acknowledgment**.
- **Verification checks:**
  - Did the command/flow complete successfully with exit code 0?
  - Is the delivered outcome complete, clear, and directly usable?
  - Does the output avoid cognitive noise, internal stack traces, or developer jargon?
  - Is progress feedback provided if the operation takes noticeable time?

### 2. Cold-Start / Empty State (Zero-Data Journey)
- Trigger the command or view in a fresh environment, with no prior records, an empty query, or missing data.
- **Verification checks:**
  - Does the system show a helpful, legible empty state (e.g. "No items found. Run `...` to create one")?
  - Does it avoid crashing, throwing raw runtime errors, or exiting with silent blankness?

### 3. Error Recovery & Edge Case (Adversarial Operator Journey)
- Pass invalid arguments, malformed options, nonexistent paths/IDs, or trigger an abort (Ctrl-C/cancellation).
- **Verification checks:**
  - Does the failure surface an actionable error message explaining **what went wrong** and **what the user can do next**?
  - Are internal exceptions or raw stack traces shielded from the user?
  - Does failure or cancellation leave background processes, locks, or dirty files hanging?

## Classify user impact

Use [arch-review's severity definitions](../arch-review/SKILL.md#finding-format). For example, catastrophic data loss or indefinite hang is P0; a failed primary journey or hollow acknowledgement is P1; degraded feedback, recovery or a secondary edge case is P2 where the consequence is bounded. Cosmetic polish is P3. Grade actual impact; keep one severity authority.

## Return and verdict

Return actual public-surface scenario evidence, findings, coverage and circuit verdict using the [shared review artifact contract](../arch-review/references/review-artifact.md). Preserve caller-assigned identity, candidate and scope. The caller supplies rule-source identity for attribution; product review stays black-box and may leave rule mapping unresolved. Report each of the three golden journeys with exact action, expected and observed outcome, verification evidence and any skipped, blocked or unsafe-to-run scenario. Acknowledgements alone do not satisfy the primary journey. Standalone review uses the same verdict semantics and a readable rendering of the same findings, journeys and residual risks. No product repairs or external side effects beyond the authorized test scope.

## Common Mistakes

- Inspecting code or git diff instead of executing black-box commands.
- Substituting unit test results for real user interaction.
- Excusing raw stack traces or silent exits as "expected internal errors".
- Testing only the happy path while ignoring empty states and invalid arguments.
