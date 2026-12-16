# Arch Loop data flow, guides and sensors

Workflow 7.0.2, receipt schema v3. This describes the current agent protocol and separates implemented source mechanisms from execution evidence.

## State pipeline and data contracts

| State | Inputs | Transformation / owner | Output artifact |
| --- | --- | --- | --- |
| S0 Bootstrap | user intent, repository, authority, Git state | arch-loop + project instructions | target/mode/authority checkpoint |
| S1 Memory | project memory, original receipts, prior checkpoint | arch-memory | relevant lessons or none |
| S2 Orientation | target, pinned baseline, workspace/project policies, lessons | arch-orientation + arch-context | Architecture Context Map and finite Review Evidence Set |
| S3 Intent/research | context, user goal, reference evidence | relevant research / arch-context | settled intent, finalized map |
| S3a Legacy | scoped candidate | arch-legacy-discovery | bounded candidate packet or skip |
| S4 Discovery | frozen scope, context, candidate | arch-review + architecture methods | discovery receipt JSON (schema v3) |
| S5 Triage | original findings, intent, authority | arch-review + arch-scope-filter; arch-ledger persists S4 | decisions and Scope Decision |
| S6 Plan | READY decision, evidence, selected fixes | arch-slice-planning + planning skill | saved Markdown plan with slices and acceptance checks |
| S7 Plan review | saved plan and context | planning review | reviewed plan or required changes |
| S8 Fix | reviewed slice, candidate | arch-fix, native checks | changed candidate, red/green or inspection evidence |
| S9 Verify | candidate, frozen evidence set and prior finding refs | independent architecture/code and product reviewers | two source receipts JSON, reconciliation and provisional verdict |
| S10 Persist | original receipts, context, decisions | arch-ledger, structural sensor and semantic review | immutable receipt files, ledger checkpoint, final acceptance or explicit gap |
| S11 Learn | verified evidence and outcomes | arch-memory; ledger checkpoint update | memory update or explicit learning outcome |
| S12 Stop | checkpoint | orchestrator | user summary and next authorized route |

Review-only: S0 → S1 → S2 → S9 → S10 → S11 → S12. Early blocked attempts retain actual evidence; no invented receipts. S10 retry preserves original bytes and IDs. Full-cycle continuation returns to the appropriate existing state. The map, triage and plan review may be retained in existing plan/ledger/host artifacts; they do not have a separate JSON contract today. A frozen map must remain recoverable for validation. Repeated prose tokens do not measure guide adherence; behavioral verification requires actual agent execution.

## Data ownership and persistence

- Arch Rules and project policies own canonical rule text, identity, priority and stage. Context selects relevant obligations and expected evidence, without copying the entire catalog into receipts.
- S4/S9 receipt JSON: target, workflow/baseline revision, contextRef, producer, coverage, findings, verdict, gaps. Shared qualified ruleRef joins coverage and finding links. Review identity, finding identity and occurrence identity are distinct.
- Ledger: decisions, source refs, prior-finding reconciliation, completion and persistence evidence. Markdown; no separate structured lifecycle registry.
- Memory: distilled lessons; Markdown. S11 may return NO_CHANGE. Changes to normative guides go through their owner/Knowledge Loop, with verified evidence and authority.
- Downstream Engineering Observations integration is source-owned and follows the current authorized publication protocol; this portable pack neither exports nor implements its consumer. Ouroboros owns research on intervention effects.

## Guides, sensors, gates

Interpretation of Birgitta Böckeler's [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) (2026-04-02) and Martin Fowler's [Refactoring Module Dependencies](https://martinfowler.com/articles/refactoring-dependencies.html) (2015-10-13).

| Role | Actual mechanism | Evidence boundary |
| --- | --- | --- |
| Inferential feedforward (guide) | AGENTS, Arch Rules, context map, skills, reviewed plan, memory | Guides are inputs to reasoning; reading is not adherence. |
| Computational feedforward | JSON Schema descriptions and valid examples constrain the output contract; native tool affordances when available | JSON Schema is a declarative contract; examples guide authors. It does not itself generate or enforce an agent output. |
| Computational feedback (sensor) | Native tests, lint/build/checks supplied by the target; Ajv structural sensor in this repo | Specific executed result on a candidate. The TS sensor has source code; execution needs a Node checkout with Ajv. |
| Inferential feedback (sensor) | S4/S9 architecture/code review, product intent assessment, semantic attribution | Requires actual evidence, scope, provenance; inference is fallible. |
| Behavioral feedback | Product black-box real journeys, native e2e | Only actual interactions count; unavailable execution remains NOT_RUN. |
| Gate | S5 scope, S7 plan, S9 provisional/S10 final acceptance | Policy decision consumes sensor results. It is not a measurement. |
| Observation/history | immutable receipt, ledger and evidence | Carries measurement and provenance; receipt creation alone is not a sensor. |
| Adaptation | S11 Knowledge Loop, source-owned improvement of guides/sensors | Reuse lessons, verify effects; no forced growth of instructions. |

The structural sensor exposes a narrow API with explicit inputs; composition supplies filesystem and process effects. The semantic validation sequence in the artifact contract remains agent-executed: external catalog membership, expected-set matching, cross-receipt identity and evidence truth are not guaranteed by Ajv. The current context/decision history is partly Markdown; deterministic cross-artifact checking needs a stable structured expected-set input first. Do not duplicate semantic policy, introduce a registry or claim complete automation. Keep inexpensive native feedback close to S8, use S9 for independent evidence, then S11 to improve the guides or sensors where justified.

## Current toolchain

Node.js >=22.18 with native type stripping and test runner; Ajv 8 Draft 2020-12. `npm install`, `npm test`, `npm run validate:receipt -- <receipt.json>` in the checkout. The sensor is structural only and does not mutate input. Exit 0 valid structure, 1 invalid, 2 invocation/input/schema failure. No production service or new workflow state.
