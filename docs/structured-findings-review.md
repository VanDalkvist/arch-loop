# Structured findings — architecture review and proposed next release

Review-only, 2026-12-15. Current portable workflow 4.0.0, source 35f8998f9da7267fc246d5f61e4675a309527748. Scope: make a review's original findings consumable by deterministic downstream tools, while preserving the existing fourteen state-machine rows, independent verification and project-owned delivery. No new runtime or publication requirement in this review.

## Findings

| ID | Severity | Evidence | Consequence / proposed decision |
|---|---|---|---|
| SF-01 | P1 | [arch-review](../skills/arch-review/SKILL.md) Finding Format: free Markdown, optional singular Rule, title/evidence/impact/decision; [arch-implementation-review](../skills/arch-implementation-review/SKILL.md) has its own output form. | A consumer must parse prose or reinterpret labels. Produce one canonical structured review artifact at S4 and both S9 circuits; allow multiple references with specific rationale. |
| SF-02 | P1 | [arch-product-review](../skills/arch-product-review/SKILL.md) requires black-box isolation and its findings list has no explicit rule reference. | Findings from this circuit would be omitted or assigned speculative architecture labels. Use the same envelope and evidence fields with explicit rule disposition, keep black-box isolation. Local-only/no-match and genuinely unresolved attribution are valid distinct outcomes. |
| SF-03 | P1 | [arch-ledger](../skills/arch-ledger/SKILL.md) records Markdown at S10; [arch-loop](../skills/arch-loop/SKILL.md) carries findings to triage, plan, fix and repeated S9, but has no common stable finding identity. | Rechecks/triage/correction can generate new records for the same finding; blocked/incomplete cycles can lose observations. Assign identity at first publication, reference it in later artifacts. Persist source review output even when execution or acceptance is incomplete. |
| SF-04 | P1 | [arch-context](../skills/arch-context/SKILL.md) pins a baseline and applicable local constraints, while [arch-review](../skills/arch-review/SKILL.md) permits canonical or project rule references. | A static AP enum or mandatory AP attribution would couple the portable workflow to one catalog and encourage fabricated links. Capture catalog namespace, version/revision and rule ID; resolve against the pinned catalog and local rule source, keep explicit classification states. |
| SF-05 | P2 | S4/S9 and S10 have no machine-readable review coverage/completion contract. | Empty output can be mistaken for zero defects, failed validation for no AP, and counts of repeated verification for independent recurrence. Make review-level completeness and stage explicit; exclude incomplete coverage from zero/denominator claims. |

## Ownership and recommendation

Portable Arch Loop owns the original review artifact contract and the producer/validation methods. The selected rule baseline owns normative criteria and canonical IDs. The source project owns actual records and evidence. A downstream observations system owns its accepted records, corrections, metric definitions, delivery and storage; it consumes the published facts through a small deterministic projection. Neither the portable workflow nor a source review needs a dependency on a downstream analytics product.

Fowler's [Bounded Context (2014)](https://martinfowler.com/bliki/BoundedContext.html) supports explicit model ownership. Ian Robinson's [Consumer-Driven Contracts (2006)](https://martinfowler.com/articles/consumerDrivenContracts.html) supports stating real consumer obligations and checking them against producer changes. Fowler's [Yagni (2015)](https://martinfowler.com/bliki/Yagni.html) supports avoiding speculative framework/transport work. These are design lenses, not proof of correctness.

Alternatives:
- Keep Markdown and post-process with a model: easy for producers, repeated semantic interpretation and unbounded omission risk.
- Inject a downstream-specific schema into every review: immediate integration, but couples portable reviewers to a consumer's metric/storage lifecycle and makes ordinary third-party projects depend on it.
- **Recommended:** generic, versioned review artifact at the source, explicit rules, one deterministic validation contract, native structured output where available, and deterministic Markdown presentation plus consumer projection. Keep the existing ledger for cycle narrative/fixes/verification, referencing finding IDs. No duplicate independently authored finding list, no new broker or review stage.

## Proposed contract (illustrative, not implemented)

Review envelope: schema version, source project/repository identity, immutable target revision, review ID, review stage/circuit, selected scope and completion (complete / incomplete / not-run), exact rule catalog references, findings. Empty complete review has zero findings; incomplete review has a reason and whatever observed findings exist. Capture review artifact commit/blob on publication, independently of target evidence (avoid self-referential commit hashes).

Each finding: stable original ID allocated once per review, severity, title, observed evidence (typed source pointer or actual command/result/receipt reference), impact, triage disposition, rule attribution:
- established references: baseline or local namespace, rule ID, pinned source/revision, concise applicable-obligation reason;
- disputed references: specific candidate and reason (may coexist with established);
- other: evaluated and no match, explicit rationale;
- unresolved: insufficient classification evidence, explicit reason; never silently converted to Other.

S9 product reviewers preserve their black-box limits. A valid local-only finding may be outside the selected AP catalog. A source reviewer must consider additional applicable obligations, and must avoid inventing APs to satisfy the schema. Source classification remains a semantic judgment. Schema and catalog checks only establish structural validity and reference identity. Revisit the primary reviewed labels through a bounded independent sample, preserve correction provenance. No exhaustive per-rule binary matrix for routine review.

Identity: allocate stable finding IDs from review identity and finding index at first recording; preserve ID on correction and follow-up. Distinct newly detected issues get new IDs; duplicate/related observations have explicit original reference where known. Triage and fix status changes do not change identity or rewrite original review evidence. Record actual observed target revision per review. Prefer one source artifact per review invocation, with explicit corrections referencing it; decide the minimal correction representation using a real fixture. Do not equate repeated review of the same defect with new recurrence.

## Changes by skill

| Skill | Required change |
|---|---|
| arch-review | Emit validated finding records at S4; explicit multiple rule links, disposition, completeness. |
| arch-implementation-review | Same contract at S4/S9; use pinned context, exact applicable obligations and references. |
| arch-product-review | Same contract at S9; keep black-box evidence and explicit local-only/unresolved state. |
| arch-context | Supply the exact rule catalog identity and local-source obligations already loaded. No copied rules. |
| arch-scope-filter, arch-slice-planning, arch-fix | Carry IDs through triage, plan, repair and recheck. |
| arch-ledger | Persist source artifact and render readable findings from it; narrative links by ID. |
| arch-loop | Require artifacts before existing transitions; record incomplete review/invalid artifact; no new state. |
| arch-memory, arch-orientation, arch-legacy-discovery | Preserve existing responsibilities; only adjust references if necessary. |

One schema authority: prefer a standard JSON Schema artifact for cross-host portability, or generate it from a single maintained Zod declaration if the actual host workflow can use that dependency. Check native host support and existing validators before selecting. A runtime validator must enforce cross-record ID/duplicate-link and catalog revision invariants that JSON Schema shape alone does not enforce. No separate hand-maintained schema for the same artifact.

## Acceptance of next implementation

- Freeze one complete real review fixture with mixed mapped, multiple AP, local-only/Other, pending/disputed and an explicit incomplete review; preserve all source findings and evidence.
- Produce structured artifact directly during ordinary review without Markdown extraction or second classifier; validate exact pinned catalog membership and invariants; render Markdown from the accepted artifact. Complete empty review and incomplete no-output must remain distinguishable.
- Rerun a review/correction and recheck scenario: same original ID and exact distinct finding-rule counts; distinguish new finding vs duplicate; accepted/disputed/Other/unresolved separated. Reject unknown/archived-as-active IDs, missing artifact, duplicate pair, duplicate ID and invalid source revision. Preserve older catalog revision meaning.
- Consumer contract test: import one actual permitted source artifact and compare IDs, exact per-rule counts and coverage. Avoid requiring a new service or paid model.
- Independently audit source review labels against actual applicable rules, recording pair precision/recall, exact count errors and correction effort; structural test results are not semantic accuracy. Test a complete fresh review to avoid tuning on exposed fixtures. Choose intended-use acceptance with evidence before broad adoption.
- Verify normal S4 review-only and S9 verification flows, no extra subagents or approvals beyond existing contract. Actual production import and host-specific structured-output execution remain independent acceptance gates.

This review proposes the next behavior change. Version 4.0.0 contains the naming cutover only; schema, generator, producer changes and downstream ingestion are NOT_IMPLEMENTED. Do not start broad historical backfill or new classifier research merely to prove this source-first design.


## External skill precedents and Pareto selection (2026-12-15)

The closest inspected precedent is EveryInc Compound Engineering at revision `6ac8fc35e542f97f803031191513d17d99ba4999`: [findings-schema.json](https://github.com/EveryInc/compound-engineering-plugin/blob/6ac8fc35e542f97f803031191513d17d99ba4999/skills/ce-code-review/references/findings-schema.json), [modes-and-output.md](https://github.com/EveryInc/compound-engineering-plugin/blob/6ac8fc35e542f97f803031191513d17d99ba4999/skills/ce-code-review/references/modes-and-output.md), [finish-input.md](https://github.com/EveryInc/compound-engineering-plugin/blob/6ac8fc35e542f97f803031191513d17d99ba4999/skills/ce-code-review/references/finish-input.md), [finish-merge.md](https://github.com/EveryInc/compound-engineering-plugin/blob/6ac8fc35e542f97f803031191513d17d99ba4999/skills/ce-code-review/references/finish-merge.md). Its leaf reviewers share a JSON Schema; the same review process supports human Markdown and agent JSON, records scope/completion, and separates exact mechanical dedup from semantic reconciliation. It uses project-specific standards to guide review. Its richer routing, confidence anchors, cross-model peers and multi-stage artifact pipeline are excluded from this migration unless actual need is established.

Other references: [Superpowers requesting-code-review](https://github.com/obra/superpowers/blob/main/skills/requesting-code-review/code-reviewer.md) preserves severity, location, consequences and assessment in Markdown; [Anthropic PR Review Toolkit](https://github.com/anthropics/claude-code/tree/main/plugins/pr-review-toolkit) uses specialized reviewer roles; [OpenClaw autoreview](https://github.com/openclaw/agent-skills/tree/main/skills/autoreview) uses validated JSON; [Codex review rubric](https://github.com/openai/codex/blob/main/codex-rs/prompts/templates/review/rubric.md) explicitly supports rule-grounded findings and a strict JSON result with locations, priority and correctness verdict; [Agent Skills specification](https://agentskills.io/specification) permits bundled references and scripts, without a standard result-schema frontmatter property. These are source precedents, not a measured quality guarantee.

Pareto selection for the proposed next release:

1. Keep the existing twelve skills, rule-driven methodology and state graph. Keep canonical rule bodies and their requirements/verification criteria as authority. A rule reference is a consequence of evaluating an actual applicable obligation against observed evidence.
2. Share one review schema under the existing review skill's references (public, portable, external-catalog neutral). Producers at S4 and both S9 circuits emit the same finding shape. Use native structured output if available; file + ordinary JSON Schema validation is the portable approach. No new required subagent, service, custom execution engine or confidence score.
3. Minimum review envelope: version, review ID, cycle/stage/circuit, target snapshot reference (exact commit, or immutable captured diff for dirty work), scope, completion and verdict, baseline source/version/revision, findings. Keep the existing probe/verification/coverage evidence in referenced artifacts; preserve the distinction between incomplete review and complete zero findings.
4. Minimum finding: original ID, title, P0–P3, evidence, impact, triage disposition (pending until decided), rule links with short reasons against canonical requirements/criteria, explicit mapped/disputed/other/unresolved disposition. Rule references inherit pinned catalog at envelope level; qualify separately for local rule sources. One finding may have several links. Findings without an applicable baseline rule remain admissible. Preserve approved deviations and maturity/applicability in the context map.
5. Produce one source artifact per reviewer invocation, preserve identity on recheck/correction, derive readable findings and accepted metric inputs deterministically. Keep ledger narrative and memory in their existing formats. Do not equate exact-ID replay with semantic duplicate detection or independence of tasks. For the first slice count distinct original finding/rule pairs, report coverage and preserve incomplete/Other/disputed separately; comparative rates require explicit applicable-and-checked denominators.
6. Implement in a bounded vertical slice: existing review artifact -> validation -> rendered report -> consumer contract fixture -> one fresh ordinary review and independent semantic sample. Use existing runtime and test capabilities. Only then change active producer/consumer instructions together. Historical records and research receipts stay immutable; historical conversion is independent of collecting useful new observations. No new taxonomy or post-review routine classifier.

This is a proposed design refinement, not a new workflow implementation, publication, or semantic acceptance. The exact JSON schema dialect/validator and native host integration need a small real implementation check before selecting the executable contract.
