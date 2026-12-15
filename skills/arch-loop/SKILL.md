---
name: arch-loop
description: "Use for an explicitly requested repository review or architecture improvement cycle. Триггеры: «поревьюй», «поревьюй ещё раз», «арх ревью», «архитектурное ревью», «арх луп», «почини через арх луп», «следующий виток». Ordinary development follows the target project policy."
---

# Arch Loop

Workflow contract: 5.0.0. Version source: repository `VERSION`.

## Purpose

Run a bounded review -> fix -> verify -> learn cycle for any repository. This is a thin orchestrator; delegate real work to the narrower skills below instead of expanding this skill into a god-skill.

## Runtime Contract

This skill is a state machine over Superpowers plans. Do not treat the cycle as an informal checklist.

Hard rules:

- No code edits before a written Superpowers plan exists for the selected fixes.
- No plan before memory, orientation, and architecture context are loaded.
- No fix execution outside the plan, except to unblock a verification command; log the exception.
- Every attempted state returns its required artifact or an explicit failure receipt naming missing evidence. Missing required evidence blocks acceptance or execution, not finalization.
- Repository integration, version-control strategy, release, and activation belong to the target project's operating contract. This loop supplies scoped verification evidence and does not prescribe delivery mechanics.
- Use an explicitly authorized scope. Clarify material ambiguity; request approval only when the applicable operating contract or authorization requires it. For a settled task, record the existing intent.
- The orchestrator owns state transitions, required skills and artifacts. Canonical architecture policy and application methods remain with their owners. Pass the finalized map and plan to the required skills; consume their findings/evidence and verdicts. Do not restate rule requirements, criteria, or execution methods here.
- Technical failures in S4/S8/S9 route through `arch-review`'s evidence gate. Remediation requires execution authority and a reviewed plan. Retain all terminal evidence before selecting the next action. No new cycle state.

## Entry and continuation

Resolve caller intent and authority before selecting a route. Ordinary development uses the target project's workflow and proportionate native verification; it creates no automatic S9 obligation.

- Explicit review (including «поревьюй», «поревьюй ещё раз»): use the review-only route. A bare repository/change review requires both S9 circuits. If the caller explicitly restricts the review to one circuit, record the excluded circuit NOT_RUN and overall independent acceptance incomplete. S0/S1/S2 hydrate target, applicable context and prior receipts; finalize the context map for the requested scope without creating a plan. Then S9 -> S10 -> S11 -> S12. Review alone grants no product repair, branch move, publication or delivery authority.
- Explicit full Arch Loop / authorized improvement: use S0–S8 and required S9 verification. Every unsuccessful round still enters S10/S11 before scoped remediation, replanning, next slice or stop. Existing applicable acceptance and project delivery obligations remain in force.
- «следующий виток» / continue improvement: start S1 using the saved checkpoint, refresh orientation and intent, and proceed under existing or newly granted execution authority. A request to fix findings enters S5 only after current context, findings and authority are established. Review-only findings do not grant repair authority.
- A subsequent review request creates a fresh review round even on an unchanged candidate. Resume an interrupted persistence attempt with original IDs rather than rerunning completed reviewers. S12 ends the invocation; a new invocation recovers the S11 checkpoint and enters S1 or S9. No pending background work or implicit next-cycle approval is required.

## State Machine

| State | Required skills | Required artifact | Allowed next states |
| --- | --- | --- | --- |
| S0 Bootstrap | `superpowers:using-superpowers`, local project instructions | Target root, source revision, existing changes, mode and authority | S1; S10 if blocked |
| S1 Memory Load | `arch-memory` | Active memory lessons or `none` | S2; S10 if blocked |
| S2 Orientation | `arch-orientation`, `arch-context` | Architecture Context Map; finalized for explicit review | S9 for review-only; S3 for improvement; S10 if blocked |
| S3 Intent & Research | `superpowers:brainstorming` when applicable, relevant research, `arch-context` | Established intent and finalized Architecture Context Map | S3a; S10 if blocked |
| S3a Legacy Discovery | `arch-legacy-discovery` | Bounded candidate packet or explicit SKIPPED/NOT_RUN | S4; S10 if blocked |
| S4 Review | `arch-review`, `arch-implementation-review` | Structured source review receipt (arch-review, incorporating architecture findings) and severity-ranked findings | S5; S10 if blocked |
| S5 Triage & Scope Filter | `arch-review`, `arch-scope-filter` (MUST), `arch-ledger` | Triage and Scope Decision | S6 only with READY; S10 for REVIEW_ONLY / NO_SELECTED_FIXES / BLOCKED |
| S6 Plan Write | `superpowers:writing-plans`, `arch-slice-planning` | Saved Superpowers plan with checkbox steps | S7; S10 if blocked |
| S7 Plan Review | `arch-slice-planning`, `superpowers:writing-plans` | Critical review of the plan before execution | S8 if sound; S6 for plan gaps; S5 if scope changes; S10 if blocked |
| S8 Execute Fix Slice | `arch-fix`, `superpowers:test-driven-development` | Red/green evidence or documented non-code validation | S9 for selected slice verification; S10 if blocked |
| S9 Verify Gate | `superpowers:verification-before-completion`, `arch-implementation-review`, `arch-product-review` | Terminal structured receipts for both circuits, actual acceptance and coverage | S10 for every terminal attempt |
| S10 Ledger Update | `arch-ledger` | Source review artifact paths, persistence/readback outcome and cycle checkpoint | S11, including persistence failure |
| S11 Learn Gate | `arch-memory` | Learning outcome, source links and resumable checkpoint | S12 for review-only or stop; S1 / S9 on authorized continuation; S5 / S6 / S8 for authorized full-cycle follow-up |
| S12 Stop | `arch-ledger` | Final summary, checkpoint locator or persistence blocker | terminal |

## Context and Planning Rules

S2 loads constraints before design. S3 settles intent and research, then finalizes the same context map before review/planning. For an already established review-only task, record the review scope and finalize the map at S2, then enter S9 directly. A prior plan is useful evidence when present; record its absence explicitly. Use the applicable clarification workflow or project-authorized equivalent; do not add an approval requirement solely because a generic template contains one. If the selected workflow requires approval beyond available authorization, stop or use a permitted equivalent.


In S6, delegate plan creation to `superpowers:writing-plans` and `arch-slice-planning`. Save it to the Superpowers plan location unless local instructions override it:

```text
docs/superpowers/plans/YYYY-MM-DD-arch-improvement-cycle-N.md
```

The plan artifact must satisfy the contracts of the required planning skills and the finalized Architecture Context Map. Require bounded fix slices covering selected findings, explicit exclusions, and ledger/memory updates. Rule interpretation and planning methods belong to the delegated skills and their selected baseline.

Do not execute S8 until S7 has critically reviewed the saved plan.

## Execution Rules

In S7/S8, delegate execution to `arch-fix` (supported by `superpowers:executing-plans` or `superpowers:subagent-driven-development`).

Require the executor to follow the reviewed plan and the execution/evidence contract of `arch-fix`. Send the selected scope, finalized context map and current plan; retain the returned evidence. Remediation follows that skill's procedure.

### Two-Circuit Parallel Verification (S9)

Freeze reviewed candidate, scope, authority, workflow/baseline revisions and applicable expected evidence. Allocate a round ID and a review ID for each circuit. Dispatch the two independent circuits in parallel when the host supports it:

1. Architectural reviewer: `arch-implementation-review`, with finalized map and scoped change.
2. Product reviewer: `arch-product-review`, with public surfaces, intended outcomes, candidate identity and safe execution limits. Preserve black-box isolation.

Run the required verification skill and consume actual terminal reviewer returns under the [common review artifact contract](../arch-review/references/review-artifact.md). The lead inspects the actual candidate and returned evidence; a dispatch acknowledgement, inline substitute, missing artifact, changed candidate or malformed result cannot establish independent acceptance. When independence or a required execution surface is unavailable, preserve available evidence and the exact BLOCKED/NOT_RUN gap. Do not invent a reviewer or a result.

Both independent circuit verdicts must be PASS, their coverage and evidence sufficient, and no open P0/P1/P2 or unresolved mandatory obligation may remain for overall acceptance PASS. A confirmed blocking finding yields FAIL; missing required proof prevents PASS. Record actual verdict and completion separately. Do not mark an unexecuted required circuit N/A.

**Every terminal attempt enters S10, regardless of verdict.** S10 validates/persists/readbacks the receipts and records a checkpoint; S11 evaluates learning even for an incomplete or failed attempt. A failed write is an explicit persistence blocker, with recoverable evidence and original IDs retained. It cannot be described as saved, and an overall PASS is not established without valid durable receipts. Stop with the recovery locator if persistence is blocked; resume the same write before dependent continuation. After S11, review-only returns control to the caller. In an explicitly authorized full cycle, select the next planned slice (S8), bounded remediation (S8), plan revision (S6), scope change (S5) or new independent round (S9) only under existing authority and relevant guards. A new review of a changed candidate gets fresh evidence. A subsequent user-observed result is scoped evidence (candidate, scenario, expected/observed effect, source); it cannot substitute for unseen checks or independent execution. Never repair inside S9 or silently lower a verdict to make progress.

## Triage Gate (S5)

In S4, `arch-review` owns the discovery receipt; `arch-implementation-review` contributes original architecture evidence and findings. Preserve and validate the discovery receipt through `arch-ledger` in S5 before any selected fixes execute. In S5, classify every finding from S4 using the fix decision rules defined in `arch-review`:
- `fix-now`: Bounded P0/P1/P2 defects with an available verification path -> advance to S6.
- `log-only`: Style, optional cleanup, or low-value refactors -> record in ledger and exclude from plan.
- `blocked`: A concrete missing authorization, unavailable prerequisite or unresolved material risk blocks the affected change. Record it and continue independent authorized work; ask for owner action only where required.

After preliminary triage, MUST load and invoke [arch-scope-filter](../arch-scope-filter/SKILL.md) from the same resolved workflow revision. Pass established intent, finalized Architecture Context Map, findings/triage and authorization. Require its Scope Decision in the existing triage artifact. Missing skill, unreadable source, missing decision or BLOCKED status blocks S6; record the exact gap. S6 consumes a READY decision only. REVIEW_ONLY / NO_SELECTED_FIXES / BLOCKED route to S10. Preserve structured source review receipts and all triage decisions. Material changes to requirements or selected scope invalidate the decision; return to S5 (refresh the architecture context when affected). The scope-filter skill owns the selection method; the loop owns dispatch, artifact presence and allowed transitions.

## Stop Conditions

Finalize the current attempt through S10 and S11 before stopping or returning control. Stop the current cycle when:

- No remaining fix-now items are bounded enough to repair safely.
- Verification fails for reasons outside the selected slice.
- The next change would require product or architecture approval.
- A critical architecture rule conflicts with the proposed direction.

## Output

Report round/cycle identity, actual acceptance and coverage, open findings, persistence/readback and learning outcomes, and ledger/checkpoint locator. Distinguish a completed review attempt from acceptance. On a persistence blocker, name the exact missing write and retained recovery evidence. Keep the answer short.
