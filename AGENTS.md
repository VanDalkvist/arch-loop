# Agent Instructions

This repository contains portable agent skills. Keep it generic and open-source safe.

## Rules

- Do not add machine-specific paths, private repository names, tokens, chat contents, or user-specific memory.
- Keep skills under `skills/<skill-name>/SKILL.md`.
- Keep `arch-loop` as a thin state-machine orchestrator. It owns required skill dispatch, artifact gates and transitions. Architecture policy belongs to the selected baseline; application methods belong to architecture skills; execution and verification methods belong to their respective skills. Do not copy normative AP rules or review, fix, memory, or ledger procedures into the loop.
- Install all twelve `arch-*` skills from one repository revision for the full loop. The three architecture application skills remain independently callable.
- Before publishing, check for local coupling:

```sh
grep -R "<project-specific-name>\|<absolute-home-path>\|<private-user-name>\|<private-provider>" -n skills docs README.md AGENTS.md scripts || true
```

- Validate Codex skill frontmatter with `quick_validate.py` when available.

## Receipt validation tooling

`modules/receipt-validation/index.ts` owns the pure-input structural validation API (Ajv 8); `composition/validate-receipt.ts` owns file input and process output. Tests use Node.js native `node:test` and TypeScript. `npm test` and `npm run validate:receipt -- <receipt.json>` are the active commands. The skill pack still installs as portable skills; the sensor requires an authorized repository checkout with dependencies. Do not add a second schema, language-specific receipt implementation or runtime orchestration. Upstream optional skill-creator tools retain their own toolchain.

## Agent Install Summary

Codex personal skills go under:

```text
${CODEX_HOME:-$HOME/.codex}/skills/<skill-name>/SKILL.md
```

Claude Code personal skills go under:

```text
$HOME/.claude/skills/<skill-name>/SKILL.md
```

Claude Code project skills go under:

```text
.claude/skills/<skill-name>/SKILL.md
```
