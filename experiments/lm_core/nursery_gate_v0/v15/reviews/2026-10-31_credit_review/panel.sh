#!/bin/sh
# Panel on credit assignment: one tool-less, non-persistent Claude Code session per pinned model (three, to keep cost low).
cd "$(dirname "$0")" || exit 1
mkdir -p round1
HEAD="You are one of several independent reviewers, each asked separately. Read the brief below and answer its questions from first principles. Think hard before writing; your value here is original insight and well-reasoned leaps grounded in physics, not a summary of the brief."
for m in claude-fable-5-1 claude-opus-4-8 claude-opus-4-6; do
  ( { printf '%s\n\n' "$HEAD"; cat credit_brief.md; } | timeout 1800 claude -p --model "$m" --tools "" --effort high \
      --no-session-persistence > "round1/$m.md" 2> "round1/$m.err"; echo "$m exit $?" >> round1/status.txt ) &
done
wait
echo done > round1/done.flag
