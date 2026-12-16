# Arch Loop memory

## 2026-12-15 — Negative controls for review receipts

When changing structured review contracts, include cases with entirely N/A coverage and missing canonical rule source. In the first slice, removing the guards for these conditions made two native tests fail; restoring the exact candidate returned 11/11. This demonstrates sensitivity of the structural checks, while actual agent execution and semantic review quality require separate evidence. Preserve both the negative and positive results in the source ledger.

Evidence: [candidate tests](https://github.com/VanDalkvist/arch-loop/blob/564b3ebb8ecb8e81805001d58d2e5c1013d70a35/tests/test_review_contract.py), [schema](https://github.com/VanDalkvist/arch-loop/blob/564b3ebb8ecb8e81805001d58d2e5c1013d70a35/skills/arch-review/references/review.schema.json), [round](review-log.md#2026-12-15-on-demand-review-01).

## 2026-12-15 — Adversarial receipt combinations
- Context: review of the 5.0.0 shared receipt contract.
- Symptom: the exact schema accepted four contradictory status/producer/target combinations in native validation; two additional cases rely on semantic checks.
- Cause: positive fixtures and selected negative controls covered only part of the closed status space.
- Use next time: test cross-field invariants with mutated otherwise-valid receipts and distinguish schema checks from semantic and live behavioral evidence. Preserve the observed counterexample before proposing repairs.
- Evidence: [review round](review-log.md#2026-12-15-on-demand-review-02), [pinned schema](https://github.com/VanDalkvist/arch-loop/blob/c415759bfa6e99afa24c918cfa7eac04084bf370/skills/arch-review/references/review.schema.json).

- Follow-up reproduction: exact schema blob 38513360fcaaa507acd50ad7dd87b1b946f9cb48; native Draft202012Validator 4.26.0 accepted all six mutations. The [audit disposition](review-log.md#ai-psychiatry-audit--repair-scope-for-round-02-2026-12-15) lists reproducible input mutations and distinguishes four structural contradictions from two semantic obligations. Reuse the same finding IDs; a second audit of unchanged evidence does not establish a separate defect.

- Stabilization result: schema v2 at [6e32b9d](https://github.com/VanDalkvist/arch-loop/blob/6e32b9d5b15979cd42a5e3e19076f884cfe6a110/skills/arch-review/references/review.schema.json), native tests 20/20; all six previously accepted counterexamples now rejected on the exact candidate, without a legacy decoder. Retain the same evidence class: structural validation and isolated installer checks do not prove independent agent adherence. [Verification round](review-log.md#2026-12-15-review-stabilization-03).

## 2026-12-15 — Finding identity and closure
- Context: review of 6.0.0 after source remediation of the previous findings.
- Observation: prior repair receipt carries no finding occurrences while independent closure remains explicitly open; the shared contract specifies identity and closure evidence but omits mandatory reconciliation of known in-scope open findings across rounds.
- Use next time: distinguish source remediation from verified closure, recover original IDs and compare prior open findings with the current reviewed scope; an absent finding is not closure evidence. Keep primary evidence in original receipts, decisions in ledger. Treat this as a source-backed design lesson, not observed runtime failure.
- Evidence: [round 03 architecture](reviews/2026-12-15-review-stabilization-03-architecture.json), [round 04](review-log.md#2026-12-15-product-meaning-review-04).

- 6.1.0 source follow-up: [round 05](review-log.md#2026-12-16-review-continuity-05) now requires reconciliation of the frozen prior in-scope finding set, retains omitted or excluded defects, distinguishes source remediation and verified closure, and assigns history retrieval/persistence to ledger. Native schema probes show a structurally valid empty findings array can still omit prior defects; do not infer closure from schema validation. Use the existing semantic reconciliation boundary and actual review evidence. No independent behavioral result yet.

- [Round 06 receipt-contract audit](review-log.md#2026-12-16-receipt-contract-review-06): native validation alone permits unknown/reserved or wrong-revision AP references and a generic architecture PASS with no AP coverage. Ten earlier incomplete receipts have zero rule coverage rows. Treat the expected applicability set, canonical catalog identity, attribution rationale and effective obligation as separate semantic evidence. Provide field-level authoring descriptions and validated examples; retain canonical rules at their source. Do not equate synthetic schema acceptance with observed agent behavior or semantic quality.

## 2026-12-16 — Receipt v3 cross-field guards and verification boundaries

A receipt's stage/circuit pair is part of its public contract: S4 is discovery; S9 is architecture/code or product. Reserve top-level `NOT_APPLICABLE` for completed S4 discovery. S9 records evidenced non-applicability at individual coverage rows. Keep `applicability`, obligation `requirement`, and observed `outcome` independent: either unknown axis blocks PASS, while a known blocking obligation can coexist with unknown applicability.

Use negative tests that mutate otherwise-valid receipts across these axes. A source parse, static inspection or isolated fragment test is not full-schema validation. If the exact native schema suite cannot run, record `NOT_VERIFIED`, preserve explicit gaps, and keep independent circuits `NOT_RUN`; do not infer acceptance from implementation progress.

Evidence: [frozen context and plan](../superpowers/plans/2026-12-16-review-receipt-v3.md), [schema](../../skills/arch-review/references/review.schema.json), [native test source](../../tests/test_review_contract.py), [round 07 ledger](review-log.md#2026-12-16-review-receipt-v3-07), [architecture receipt](reviews/2026-12-16-review-receipt-v3-07-architecture.json), [product receipt](reviews/2026-12-16-review-receipt-v3-07-product.json). Targeted Draft 2020-12 fragment probes passed 11/11; the exact full schema and all 35 repository test methods remain unexecuted.

- 2026-12-16 toolchain correction: ordinary receipt validation/testing belongs in the Node.js/TypeScript stack. Read the actual workspace language policy before introducing another runtime. Reuse Ajv Draft 2020-12 and node:test; avoid incidental Python dependencies. The pure-input sensor and explicit file/process composition boundary follow the existing module rule. [Pipeline and evidence boundary](../review-pipeline.md).
