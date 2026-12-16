---
name: arch-product-review
description: Black-box synthetic user journey review for CLIs, APIs, agent tools, and UIs. Traverses real user journeys as an outside operator without inspecting internal implementation code.
---

# Arch Product Review (Black-Box Synthetic User Testing)

## Purpose

Independently assess the product against the user's job, intended outcomes and experience, and verify actual end-to-end behavior through public user journeys. Ground semantic findings in observable behavior or an explicit public product contract; distinguish confirmed defects from inferred preferences and hypotheses. Actual execution evidence remains separately required for acceptance.

## Core Invariant: Black-Box Isolation

```
DO NOT READ IMPLEMENTATION SOURCE CODE OR GIT DIFF DURING PRODUCT REVIEW.
INTERACT EXCLUSIVELY THROUGH ACTUAL PUBLIC USER OR CONSUMER SURFACES.
```

- When conducting a product review, you are an external user, downstream consumer, or calling agent.
- Do not inspect internal files, functions, schemas, or git diffs to see how the code is structured (that is the job of unit tests and architecture review).
- **Surface Restriction:** Interact with the system **exclusively through its actual public user or consumer surfaces** (compiled/packaged interfaces where applicable). Use caller-provided intent and public product documentation as criteria, not implementation details:
  - For CLIs/binaries: execute compiled binaries via bash/subprocesses (`node dist/bin/...` or global CLI), NEVER importing internal TypeScript files directly.
  - For services/servers: communicate over real network sockets, HTTP endpoints, or stdio streams.
  - For libraries/SDKs: consume strictly through public exported package entry points (`package.json#exports`), never reaching into internal `src/` modules.
  - For agent workflows and skills: invoke the actual installed/loaded public workflow through the host's supported user interaction (conversation, command or public tool), in an authorized bounded target. Observe the useful response, real artifacts/effects and follow-up behavior through authorized public readback. A source read, prompt simulation, or invocation acknowledgement alone cannot establish that the workflow executed. Avoid recursively invoking review of the review; use a representative target and finite scenarios. Exercise mutating workflows only on an isolated authorized fixture with real public behavior; never mutate the reviewed candidate under review-only authority. If a necessary safe fixture is unavailable, record NOT_RUN or BLOCKED with the specific gap.

## When To Use

- In state S9 of `arch-loop` as the product verification circuit alongside `arch-implementation-review`.
- When evaluating any feature, bugfix, or refactor to verify that the end-to-end user or operator experience remains intact, coherent, and free of regressions.
- When an implementation passes unit tests but needs verification against actual user expectations, CLI/UI ergonomics, and edge states.

## Product intent and scenario selection

Before execution, establish the primary user's job and observable desired outcome using the caller's explicit intent, plan requirements and available public product vision/persona/criteria. Carry settled decisions and scope; label inferred preferences and uncertainty. If no product documents exist, state the bounded inference from the request and public surface. Do not invent a mandatory persona or specification file.

Trace the complete affected journey from entry to the true end state, including relevant failure/empty/permission branches and effects. Derive a compact scenario set before acting, proportionate to the changed behavior and risks. For each scenario assess both functional correctness and experiential fit: value delivered, missing or unrequested behavior, unnecessary steps or cognitive load, understandable feedback and continuation. Distinguish explicit broken requirements from suggestions; an inferred preference alone cannot block acceptance. Ground confirmed findings in actual evidence. If execution is unavailable, a bounded public-contract assessment may still supply findings with actual provenance, but cannot establish independent behavioral PASS. Do not grant repair authority from an observation.

Recheck assigned previous user-visible failures using the frozen candidate and sanitized public symptoms, expected outcomes and stable references provided by the caller. Use the shared receipt contract for closure and gaps. No internal code or diff inspection.

## The Three Golden Journeys (Execution Matrix)

Actively execute real commands or interactions across the three required journey classes. In schema v3 set `journeyClass` to the exact values `happy_path`, `empty_state`, and `error_recovery`; the product circuit records public journey coverage only. A product PASS receipt contains exactly three rows, one per class, each with PASS or evidence-backed NOT_APPLICABLE, and at least one actual PASS. Duplicate journey classes invalidate PASS even when their row IDs differ. Record unavailable expected journeys as NOT_RUN with a gap. Derive concrete actions and success criteria from the affected product, recording unavailable checks and evidenced non-applicability under the shared contract:

### 1. Happy Path (`happy_path` — Primary Value Journey — Functional Outcome Invariant)
- Execute the primary intended user flow with realistic, valid inputs.
- **Functional Outcome Invariant (Anti-Receipt Rule):**
  - An acknowledgment receipt (e.g. an acceptance token, task ID ticket, HTTP 202 response, or "task queued" banner) **IS NOT A FINISHED HAPPY PATH**.
  - The journey is complete ONLY when the actual functional deliverable is observed: response streamed/printed, file created, database record persisted, or task outcome verified.
  - Returning an acknowledgment receipt while the underlying operation was never executed or fails silently is classified as **[P1] False Success / Hollow Acknowledgment**.
- **Verification checks:**
  - Did the command/flow deliver its expected result, including exit code 0 where that surface defines one?
  - Is the delivered outcome complete, clear, and directly usable?
  - Does the output avoid cognitive noise, internal stack traces, or developer jargon?
  - Is progress feedback provided if the operation takes noticeable time?

### 2. Cold-Start / Empty State (`empty_state` — Zero-Data Journey)
- Trigger the command, view or conversation in a fresh authorized environment, with no prior records, an empty query, or missing data.
- **Verification checks:**
  - Does the system show a helpful, legible empty state (e.g. "No items found. Run `...` to create one")?
  - Does it avoid crashing, throwing raw runtime errors, or exiting with silent blankness?

### 3. Error Recovery & Edge Case (`error_recovery` — Adversarial Operator Journey)
- Exercise relevant invalid input, nonexistent paths/IDs, denied authority, or safe cancellation/recovery through the real public surface. For agent workflows, check a bounded interrupted or incomplete operation and follow-up continuation when relevant.
- **Verification checks:**
  - Does the failure surface an actionable error message explaining **what went wrong** and **what the user can do next**?
  - Are internal exceptions or raw stack traces shielded from the user?
  - Does failure or cancellation leave background processes, locks, or dirty files hanging?

## Classify user impact

Use [arch-review's severity definitions](../arch-review/SKILL.md#finding-format). For example, catastrophic data loss or indefinite hang is P0; a failed primary journey or hollow acknowledgement is P1; degraded feedback, recovery or a secondary edge case is P2 where the consequence is bounded. Cosmetic polish is P3. Grade actual impact; keep one severity authority.

## Return and verdict

Return actual public-surface scenario evidence, findings, coverage and circuit verdict using the [shared review artifact contract](../arch-review/references/review-artifact.md). Preserve caller-assigned identity, candidate and scope. The caller supplies rule-source identity for attribution; product review stays black-box and may leave rule mapping unresolved. Report each of the three golden journey classes with exact action, expected and observed outcome, functional/experiential evidence and any skipped, blocked or unsafe-to-run scenario. A conversational workflow review/fix/re-review scenario must observe real outcome and continuity, including original finding identity when relevant. Record actual gaps when the host cannot execute it. Acknowledgements alone do not satisfy the primary journey. Standalone review uses the same verdict semantics and a readable rendering of the same findings, journeys and residual risks. No product repairs to the reviewed candidate or external side effects beyond the authorized test scope.

## Common Mistakes

- Inspecting code or git diff instead of executing black-box commands.
- Substituting unit test results for real user interaction.
- Excusing raw stack traces or silent exits as "expected internal errors".
- Testing only the happy path while ignoring empty states and invalid arguments.
