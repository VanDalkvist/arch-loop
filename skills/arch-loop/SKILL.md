---
name: arch-loop
description: "Use for an explicitly requested repository review or architecture improvement cycle. Триггеры: «поревьюй», «поревьюй ещё раз», «арх ревью», «архитектурное ревью», «арх луп», «почини через арх луп», «следующий виток». Ordinary development follows the target project policy."
---

# Arch Loop

Workflow version source: repository `VERSION`. Receipt schema: v3.

## Purpose

Run a bounded review -> fix -> verify -> learn cycle for any repository. This is a thin orchestrator; delegate real work to the narrower skills below instead of expanding this skill into a god-skill.

## Runtime Contract

This skill is a state machine over Superpowers plans. Do not treat the cycle as an informal checklist.

Hard rules:

- No code edits before a written Superpowers plan exists for the selected fixes.
- No plan before memory, orientation, and architecture context are loaded.
- Fix execution requires the reviewed scope and plan; refresh the plan through S5/S6/S7 for material changes. Review-only never grants repair authority, including verification-command repairs.
- Every attempted state returns its required artifact or an explicit failure receipt naming missing evidence. Missing required evidence blocks acceptance or execution, not finalization.
- Repository integration, version-control strategy, release, and activation belong to the target project's operating contract. This loop supplies scoped verification evidence and does not prescribe delivery mechanics.
- Use an explicitly authorized scope. Clarify material ambiguity; request approval only when the applicable operating contract or authorization requires it. For a settled task, record the existing intent.
- The orchestrator owns state transitions, required skills and artifacts. Canonical architecture policy and application methods remain with their owners. At S2, freeze the finite Review Evidence Set inside the finalized Architecture Context Map and assign each entry to its circuit. Pass that exact map and assignment to the producers. Each S9 schema v3 receipt contains exactly one coverage row per assigned expected item. Do not make reviewers rediscover the expected set or enumerate every active AP. Consume their findings, evidence and verdicts; do not restate canonical rule criteria or execution methods here.
- Technical failures in S4/S8/S9 route through `arch-review`'s evidence gate. Remediation requires execution authority and a reviewed plan. Retain all terminal evidence before selecting the next action. No new cycle state.

## Entry and continuation

Resolve caller intent and authority before selecting a route. Ordinary development uses the target project's workflow and proportionate native verification; it creates no automatic S9 obligation.

- Explicit review (including «поревьюй», «поревьюй ещё раз»): use the review-only route. A bare repository/change review requires both S9 circuits. If the caller explicitly restricts the review to one circuit, record the excluded circuit NOT_RUN and overall independent acceptance incomplete. S0/S1/S2 hydrate target and applicable context; finalize the context map for the requested scope without creating a plan. Then S9 -> S10 -> S11 -> S12. Review alone grants no product repair, branch move, publication or delivery authority.
- Explicit full Arch Loop / authorized improvement: use S0–S8 and required S9 verification. Every unsuccessful round still enters S10/S11 before scoped remediation, replanning, next slice or stop. Existing applicable acceptance and project delivery obligations remain in force.
- «следующий виток» / continue improvement: start S1 using the saved checkpoint, refresh orientation and intent, and proceed under existing or newly granted execution authority. A request to fix findings enters S5 only after current context, findings and authority are established. Review-only findings do not grant repair authority.
- A subsequent review request creates a fresh round even on an unchanged candidate. To resume an interrupted write, hydrate the authorized target and recover the original receipt bytes, IDs and checkpoint locator via `arch-ledger`, then enter S10 directly; do not dispatch S9 again. If recovery is impossible, record the missing evidence and terminate that attempt. A later fresh review links the incomplete round and uses new IDs. S12 ends the invocation; new invocations enter S1, S9 after hydration, or S10 for persistence recovery.

## State Machine

| State | Required skills | Required artifact | Allowed next states |
| --- | --- | --- | --- |
| S0 Bootstrap | `superpowers:using-superpowers`, local project instructions | Target root, source revision, existing changes, mode and authority | S1; S10 if blocked |
| S1 Memory Load | `arch-memory` | Active memory lessons or `none` | S2; S10 if blocked |
| S2 Orientation | `arch-orientation`, `arch-context` | Architecture Context Map with frozen Review Evidence Set; finalized for explicit review | S9 for review-only; S3 for new improvement; S5 for authorized repair of recovered findings; S10 for persistence resume or blocked context |
| S3 Intent & Research | `superpowers:brainstorming` when applicable, relevant research, `arch-context` | Established intent and finalized Architecture Context Map | S3a; S10 if blocked |
| S3a Legacy Discovery | `arch-legacy-discovery` | Bounded candidate packet or explicit SKIPPED/NOT_RUN | S4; S10 if blocked |
| S4 Review | `arch-review`, `arch-implementation-review` | Structured source review receipt (arch-review, incorporating architecture findings) and severity-ranked findings | S5; S10 if blocked |
| S5 Triage & Scope Filter | `arch-review`, `arch-scope-filter` (MUST), `arch-ledger` | Triage and Scope Decision | S6 only with READY; S10 for REVIEW_ONLY / NO_SELECTED_FIXES / BLOCKED |
| S6 Plan Write | `superpowers:writing-plans`, `arch-slice-planning` | Saved Superpowers plan with checkbox steps | S7; S10 if blocked |
| S7 Plan Review | `arch-slice-planning`, `superpowers:writing-plans` | Critical review of the plan before execution | S8 if sound; S6 for plan gaps; S5 if scope changes; S10 if blocked |
| S8 Execute Fix Slice | `arch-fix`, `superpowers:test-driven-development` | Red/green evidence or documented non-code validation | S9 for selected slice verification; S10 if blocked |
| S9 Verify Gate | `arch-ledger` (history recovery), `superpowers:verification-before-completion`, `arch-review` + `arch-implementation-review` (one architecture/code circuit), `arch-product-review` | Schema v3 terminal receipts; coverage reconciled to the frozen Review Evidence Set; prior-finding reconciliation and provisional acceptance | S10 for every terminal attempt |
| S10 Ledger Update | `arch-ledger` | Available receipts or actual attempted-state failure evidence, persistence/readback, final acceptance and checkpoint or explicit loss | S11, including persistence failure |
| S11 Learn Gate | `arch-memory`, `arch-ledger` (checkpoint update) | Learning outcome and existing checkpoint or explicit persistence blocker | S12 for review-only, persistence failure or stop; S1 / S9 on authorized continuation; S5 / S6 / S8 for authorized full-cycle follow-up |
| S12 Stop | orchestrator | Final summary, checkpoint locator or persistence blocker | terminal |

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

Freeze authority, applicable context, expected coverage, candidate and review scope using the [common review artifact contract](../arch-review/references/review-artifact.md). For change reviews resolve the actual base and candidate diff, including exclusions, before dispatch; inspect the same range against the settled intent. Record governing policy revisions separately from candidate policy changes. Use `arch-ledger` to recover relevant original findings and decisions once for this scope, reusing already recovered evidence when unchanged. Freeze the expected prior-finding references and their review assignment using `arch-review`'s common contract; include unresolved history gaps. Allocate a round ID and distinct review IDs for the two circuits. Dispatch independently, in parallel when supported:

1. Architecture/code reviewer: load `arch-review` for general review scope and technical evidence gates and `arch-implementation-review` for applicable architecture probes. One reviewer owns one architecture receipt.
2. Product reviewer: `arch-product-review`, with public surfaces, user job, authorized intent, intended outcomes, candidate identity and safe execution limits. Preserve black-box isolation. Supply only user-visible prior symptoms, stable references and public expected behavior to this reviewer.

Run `superpowers:verification-before-completion` and reconcile actual terminal returns with the frozen scope and evidence using the common contract. The lead checks the actual diff or declared repository scope and accounts for concurrent changes. A changed candidate requires fresh evidence for affected coverage. Dispatch acknowledgement, inline evidence, missing results or malformed receipts cannot establish independent acceptance; retain real partial evidence and actual execution provenance. Each reviewer owns its circuit verdict. Apply `arch-review`'s prior-finding reconciliation contract to the returned evidence before determining provisional acceptance; retain the reconciliation in the existing round context/ledger. Finalize aggregate acceptance with S10 persistence evidence. Report only acceptance at the declared scope.

Every terminal attempt enters S10; `arch-ledger` owns persistence, recovery and readback. For early failures in S0–S8 record only actual attempted states and available evidence; do not manufacture S9 receipts or select an unverified repository to write them. At S11 `arch-memory` returns the learning outcome and `arch-ledger` updates the existing checkpoint with it. A persistence blocker returns through S11 to S12 and can resume at S10 as described under Entry and continuation. Review-only returns control after S11. An authorized full cycle can select the next reviewed slice or bounded in-plan remediation at S8, replan at S6/S7, return to S5 on scope change, or start a fresh S9 when evidence changes; existing plan and authority guards apply. User-observed outcomes are scoped evidence of the exact candidate and scenario, not a substitute for unseen checks or independent execution.

## Triage Gate (S5)

In S4, `arch-review` owns the discovery receipt; `arch-implementation-review` contributes original architecture evidence and findings. Preserve and validate the discovery receipt through `arch-ledger` in S5 before any selected fixes execute. In S5 delegate classification of current S4 or recovered S9 findings to `arch-review`'s Fix Decision Rules. Consume the decisions; preserve all finding identities and reasons.

After preliminary triage, MUST load and invoke [arch-scope-filter](../arch-scope-filter/SKILL.md) from the same resolved workflow revision. Pass established intent, finalized Architecture Context Map, findings/triage and authorization. Require its Scope Decision in the existing triage artifact. Missing skill, unreadable source, missing decision or BLOCKED status blocks S6; record the exact gap. S6 consumes a READY decision only. REVIEW_ONLY / NO_SELECTED_FIXES / BLOCKED route to S10. Preserve structured source review receipts and all triage decisions. Material changes to requirements or selected scope invalidate the decision; return to S5 (refresh the architecture context when affected). The scope-filter skill owns the selection method; the loop owns dispatch, artifact presence and allowed transitions.

## Stop Conditions

Finalize the current attempt through S10 and S11 before stopping or returning control. Stop the current cycle when:

- No remaining fix-now items are bounded enough to repair safely.
- Verification fails for reasons outside the selected slice.
- The next change would require product or architecture approval.
- A critical architecture rule conflicts with the proposed direction.

## Output

Report the useful review result first: material findings, verified closures, remaining and unassessed prior findings, and decisions within the declared scope. Include round/cycle identity, acceptance and coverage, persistence/readback and learning outcomes, and ledger/checkpoint locator. Distinguish review completion from candidate acceptance and source remediation from verified closure. On a persistence blocker, name the exact missing write and retained recovery evidence. Keep the answer short.
