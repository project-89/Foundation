#!/bin/sh
# First-principles panel on long-range memory: one tool-less, non-persistent Claude Code session per pinned model.
cd "$(dirname "$0")" || exit 1
mkdir -p round1
HEAD="You are one of several independent reviewers, each asked separately. Read the brief below and answer its questions from first principles. Think hard before writing; your value here is original insight and well-reasoned leaps grounded in physics, not a summary of the brief."
for m in claude-opus-4-5 claude-opus-4-6 claude-opus-4-7 claude-opus-4-8 claude-fable-5 claude-fable-5-1; do
  ( { printf '%s\n\n' "$HEAD"; cat depth_brief.md; } | timeout 1800 claude -p --model "$m" --tools "" --effort high \
      --no-session-persistence > "round1/$m.md" 2> "round1/$m.err"; echo "$m exit $?" >> round1/status.txt ) &
done
wait
echo done > round1/done.flag
