# Arch Loop review ledger

## 2026-12-15-on-demand-review-01

- Candidate: [564b3ebb8ecb8e81805001d58d2e5c1013d70a35](https://github.com/VanDalkvist/arch-loop/blob/564b3ebb8ecb8e81805001d58d2e5c1013d70a35/README.md); original implementation workflow 4.0.0 at 128bf379f57d7e7e8f8968792f4d9679b2d0374f; post-change source contract 5.0.0.
- Scope and S4–S8 decisions: [plan](../superpowers/plans/2026-12-15-on-demand-review.md), F-01–F-04. All selected source changes integrated; no claim of independent closure.
- Evidence: source contract RED 0/5, GREEN 7/7 (including two additional distribution/reference checks). Native JSON Schema tests 11/11; negative control yielded two failing tests; restored exact candidate 11/11.
- S9 architecture: BLOCKED, partial inline evidence only. [Receipt](reviews/2026-12-15-on-demand-review-01-architecture.json).
- S9 product: NOT_RUN. [Receipt](reviews/2026-12-15-on-demand-review-01-product.json).
- Acceptance: BLOCKED. Independent reviewer dispatch and fresh executable host unavailable; no behavioral PASS.
- Distribution: source consumer routing updated and private plugin 0.7.2 read back (33 skills, two manifests, updated discovery description). Host activation remains unverified.
- S10: persist both terminal source receipts and this ledger entry; verify committed content by readback. No external publication of findings beyond source-owned project records.
- S11: [verified lesson](memory.md#2026-12-15--negative-controls-for-review-receipts). No new workflow or architecture rules proposed.
- Resume: a new explicit review against the published candidate, with actual independent architecture/product evidence; an authorized next improvement cycle may start from S1. No pending S9 invocation is carried forward.

## 2026-12-15-on-demand-review-02

- Mode: explicit review-only of 5.0.0 changes; no repairs authorized. Candidate c415759bfa6e99afa24c918cfa7eac04084bf370; change baseline 128bf379f57d7e7e8f8968792f4d9679b2d0374f; workflow pinned at candidate. Previous round and source plan recovered. Applicable architecture baseline 1.1.1 @ 7071d05cb9c099e42f3923111700401cc0dbfe65, current workspace development/review contract inspected. Full independent applicability assessment not established.
- S9 architecture: FAIL (inline source review, independent invocation NOT_RUN). Product: NOT_RUN. Overall acceptance FAIL on confirmed source defects; no independent PASS. Both circuit receipts describe actual provenance.
- Findings (4 P1, 2 P2):
  - R01 [P1] General review coverage omitted: Explicit review can miss correctness, security, data integrity and error-handling defects. Open; repair requires authorized improvement cycle.
  - R02 [P1] Conflicting verdict authorities: Identical missing evidence may receive different terminal statuses. Open; repair requires authorized improvement cycle.
  - R03 [P1] Incomplete persistence recovery route: A failed S10 followed by lost context can lose receipt identity or require duplicate work. Open; repair requires authorized improvement cycle.
  - R04 [P1] Missing immutable change range: Main-first review can inspect the wrong range; edited review policy can influence its own assessment. Open; repair requires authorized improvement cycle.
  - R05 [P2] Schema accepts contradictory receipt states: Mechanically decidable invalid combinations pass schema validation. Open; repair requires authorized improvement cycle.
  - R06 [P2] Behavioral regression matrix remains unexecuted: No demonstrated agent-level proof of routing, failed write recovery, repeated review or actual learning. Open; repair requires authorized improvement cycle.
- Native schema probe: exact Git blob 38513360fcaaa507acd50ad7dd87b1b946f9cb48 reconstructed byte-for-byte; Python jsonschema Draft202012Validator accepted all six adversarial cases. Four structurally decidable contradictions: FAIL with passed coverage and no findings; product circuit/architecture producer; incomplete S4 NOT_APPLICABLE; complete S4 unknown target with no gaps. Two separate semantic checks: duplicate coverage and product PASS with rule-only coverage. No agent E2E claim.
- CE comparison @ 6ac8fc35e542f97f803031191513d17d99ba4999: ce-code-review modes-and-output separates report-only, review coverage, completion and failures; scope uses explicit base and derived change facts; finish-input persists dispatch context and original returns. Reuse those boundaries, without adding CE runtime or another review circuit. Existing positive changes: explicit ordinary-development exclusion, terminal S10/S11, bounded learning, source-owned structured receipts.
- S10 receipts: [architecture](reviews/2026-12-15-on-demand-review-02-architecture.json), [product](reviews/2026-12-15-on-demand-review-02-product.json). Both receipt blobs, ledger and memory were read back byte-for-byte from main at 1b58ee17a6316694ad348309844efd8617ff8c99. The exact reconstructed receipt blobs b14bb2ce38c3f72d83507784525f19388e447536 and 337aa64bf3236ceeb9b93e6a58e33849ca5adf22 passed native Draft202012Validator (2/2). Persistence/readback PASS; independent acceptance remains FAIL.
- S11: [verified schema-test lesson](memory.md#2026-12-15--adversarial-receipt-combinations). No normative or product changes. Review findings remain open.
- Resume: stop review-only. An explicitly authorized repair enters S1/S5; a fresh review receives new IDs. No pending reviewer invocation.
