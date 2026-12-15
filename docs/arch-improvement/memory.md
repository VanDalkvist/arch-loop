# Arch Loop memory

## 2026-12-15 — Negative controls for review receipts

When changing structured review contracts, include cases with entirely N/A coverage and missing canonical rule source. In the first slice, removing the guards for these conditions made two native tests fail; restoring the exact candidate returned 11/11. This demonstrates sensitivity of the structural checks, while actual agent execution and semantic review quality require separate evidence. Preserve both the negative and positive results in the source ledger.

Evidence: [candidate tests](https://github.com/VanDalkvist/arch-loop/blob/564b3ebb8ecb8e81805001d58d2e5c1013d70a35/tests/test_review_contract.py), [schema](https://github.com/VanDalkvist/arch-loop/blob/564b3ebb8ecb8e81805001d58d2e5c1013d70a35/skills/arch-review/references/review.schema.json), [round](review-log.md#2026-12-15-on-demand-review-01).
