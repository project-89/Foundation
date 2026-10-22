#!/bin/sh
# First-principles panel: one tool-less, non-persistent Claude Code session per pinned model, same brief for all.
cd "$(dirname "$0")" || exit 1
mkdir -p panel
HEAD="You are one of several independent reviewers, each asked separately. Read the brief below and answer its question from first principles. Think hard before writing; your value here is original insight and well-reasoned leaps, not a summary of the brief."
for m in claude-opus-4-5 claude-opus-4-6 claude-opus-4-7 claude-opus-4-8 claude-fable-5 claude-fable-5-1; do
  ( { printf '%s\n\n' "$HEAD"; cat organism_brief.md; } | timeout 1500 claude -p --model "$m" --tools "" --effort high \
      --no-session-persistence > "panel/$m.md" 2> "panel/$m.err"; echo "$m exit $?" >> panel/status.txt ) &
done
wait
echo done > panel/done.flag
