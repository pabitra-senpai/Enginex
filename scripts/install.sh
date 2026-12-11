#!/usr/bin/env bash
# Install Enginex skills for agents that read skill folders (for example Claude Code).
#
# Usage:
#   scripts/install.sh --user                 # copy to ~/.claude/skills
#   scripts/install.sh --project <directory>  # copy to <directory>/.claude/skills
#   scripts/install.sh --target <directory>   # copy to any skills directory
# Options:
#   --dry-run   show what would be copied without copying
#
# Existing folders with the same skill names are replaced. Other skills are untouched.
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
src="$repo_root/skills"
target=""
dry_run=0

usage() {
  sed -n '2,12p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
  exit "${1:-0}"
}

while [ $# -gt 0 ]; do
  case "$1" in
    --user) target="$HOME/.claude/skills"; shift ;;
    --project)
      [ $# -ge 2 ] || { echo "error: --project needs a directory" >&2; usage 1; }
      target="$2/.claude/skills"; shift 2 ;;
    --target)
      [ $# -ge 2 ] || { echo "error: --target needs a directory" >&2; usage 1; }
      target="$2"; shift 2 ;;
    --dry-run) dry_run=1; shift ;;
    -h|--help) usage 0 ;;
    *) echo "error: unknown option: $1" >&2; usage 1 ;;
  esac
done

[ -n "$target" ] || { echo "error: choose --user, --project, or --target" >&2; usage 1; }
[ -d "$src" ] || { echo "error: $src not found" >&2; exit 1; }

echo "Installing Enginex skills to: $target"
[ "$dry_run" -eq 1 ] || mkdir -p "$target"

count=0
for dir in "$src"/*/; do
  name="$(basename "$dir")"
  [ -f "$dir/SKILL.md" ] || continue
  if [ "$dry_run" -eq 1 ]; then
    echo "  would install $name"
  else
    rm -rf "${target:?}/$name"
    cp -R "$dir" "$target/$name"
    echo "  installed $name"
  fi
  count=$((count + 1))
done

echo "Done: $count skills."
