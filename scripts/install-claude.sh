#!/usr/bin/env sh
set -eu

repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
dest="${1:-$HOME/.claude/skills}"

# Retire only the exact v3 IDs; preserve old content outside skill discovery.
retired="$(dirname -- "$dest")/arch-loop-retired-v3"
for old in arch-improvement-loop arch-improvement-review arch-improvement-fix arch-improvement-ledger arch-improvement-memory arch-improvement-orientation arch-improvement-legacy-discovery arch-improvement-scope-filter arch-improvement-product-review arch-rules-context arch-rules-implementation-review arch-rules-slice-planning; do
  if [ -e "$dest/$old" ] || [ -L "$dest/$old" ]; then
    if [ -e "$retired/$old" ] || [ -L "$retired/$old" ]; then
      printf 'Retired skill backup already exists: %s\n' "$retired/$old" >&2
      exit 1
    fi
  fi
done
mkdir -p "$dest"
cp -R "$repo_dir"/skills/arch-* "$dest"/
for old in arch-improvement-loop arch-improvement-review arch-improvement-fix arch-improvement-ledger arch-improvement-memory arch-improvement-orientation arch-improvement-legacy-discovery arch-improvement-scope-filter arch-improvement-product-review arch-rules-context arch-rules-implementation-review arch-rules-slice-planning; do
  if [ -e "$dest/$old" ] || [ -L "$dest/$old" ]; then
    mkdir -p "$retired"
    mv "$dest/$old" "$retired/$old"
  fi
done

printf 'Installed Arch Loop skills into %s\n' "$dest"
printf 'Restart Claude Code if the top-level skills directory did not exist before installation.\n'
