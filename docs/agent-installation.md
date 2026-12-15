# Agent Installation Guide

Use this guide when an agent is asked to install the Arch Loop pack.

## Install Contract

6.1.0 uses the unchanged source receipt schema version 2 and adds prior-finding reconciliation and product-intent assessment. Install the matching skill pack as a unit. Install all twelve skills including references from one revision. Use the current install scripts. Historical skill-ID migrations are recorded in CHANGELOG; the active installer only installs current skills. If an old independent installation still exposes retired names, resolve it outside active discovery under the host's data-preservation policy. No automatic deletion of user files.

Install every directory under `skills/`:

- `arch-loop`
- `arch-memory`
- `arch-orientation`
- `arch-legacy-discovery`
- `arch-scope-filter`
- `arch-review`
- `arch-product-review`
- `arch-fix`
- `arch-ledger`
- `arch-context`
- `arch-slice-planning`
- `arch-implementation-review`

Do not install only `arch-loop`; it is an orchestrator and depends on the narrower skills.

## Required Dependencies

This pack depends on Superpowers. Do not run `arch-loop` until the target environment has the Superpowers plugin or equivalent Superpowers skills installed.

Canonical links:

- Superpowers source project: https://github.com/obra/superpowers
- Claude plugin page: https://claude.com/plugins/superpowers
- Codex installation guide: https://github.com/obra/superpowers/blob/main/docs/README.codex.md

Required Superpowers skill surface:

- `superpowers:using-superpowers`
- `superpowers:writing-plans`
- `superpowers:executing-plans`
- `superpowers:test-driven-development`
- `superpowers:verification-before-completion`

The three architecture-rule skills are included in this package and can be invoked independently. Install all twelve from the same revision for the full loop.

The target project must provide or point to an architecture-rules baseline. If it does not, use the default public baseline documented by `arch-context`: https://github.com/ai-meatbags/arch-rules

Before running `arch-loop`, resolve a readable baseline and ensure `arch-context` supports preflight and finalization. S2 finalizes the map for review-only; for an improvement cycle S3 finalizes it after intent/research. Record the installed source revision and workflow VERSION.

Fail fast if any dependency is missing:

```text
Cannot start arch-loop.
Missing: <Superpowers skill | arch-rules skill | readable architecture-rules baseline>
Tried: <paths and URLs checked>
Next action: <install dependency or provide baseline URL/path>
```

Do not degrade into a plain review checklist.

## Codex

Preferred:

1. Confirm Superpowers is available in Codex, or install it from https://github.com/obra/superpowers/blob/main/docs/README.codex.md.
2. Install all twelve skills from this repository.
3. Resolve a readable architecture-rules baseline: project-pinned first, otherwise https://github.com/ai-meatbags/arch-rules.
4. Use Codex's `skill-installer` flow for this GitHub repository if available.
5. Install all twelve `skills/arch-*` paths.
6. Tell the user to restart Codex after installation.

Manual fallback:

```sh
git clone https://github.com/VanDalkvist/arch-loop.git
cd arch-loop
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/arch-* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Verify:

```sh
find "${CODEX_HOME:-$HOME/.codex}/skills" -maxdepth 2 -path "*/arch-*/SKILL.md" -print
```

## Claude Code

Install the Superpowers Claude plugin first, or confirm equivalent Superpowers skills are already installed: https://claude.com/plugins/superpowers

Personal install:

```sh
git clone https://github.com/VanDalkvist/arch-loop.git
cd arch-loop
mkdir -p "$HOME/.claude/skills"
cp -R skills/arch-* "$HOME/.claude/skills/"
```

Project install:

```sh
git clone https://github.com/VanDalkvist/arch-loop.git
cd your-project
mkdir -p .claude/skills
cp -R ../arch-loop/skills/arch-* .claude/skills/
```

Verify:

```sh
find "$HOME/.claude/skills" -maxdepth 2 -path "*/arch-*/SKILL.md" -print
find .claude/skills -maxdepth 2 -path "*/arch-*/SKILL.md" -print 2>/dev/null || true
```

Restart Claude Code if the top-level skills directory did not exist before installation.

## Companion Skill Requirement

The loop references Superpowers and architecture-rule skills by name. If the target agent does not have those skills, stop and install or map equivalents before running the loop. Do not degrade into an unplanned review checklist.
