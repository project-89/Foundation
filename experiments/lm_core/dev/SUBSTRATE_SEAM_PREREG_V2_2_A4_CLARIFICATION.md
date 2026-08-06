# SUBSTRATE SEAM PREREG — A4 CLARIFICATION (2026-08-06)

Descendant of `SUBSTRATE_SEAM_PREREG_V2.md` @ `00ff9fa` and its v2.1 amendment @ `00d2870`; both
unchanged. This clarifies A4's parent mechanism to match the rig's actual provenance object — writes
parent `state_read` RECEIPTS, not state events directly:

> Each successor write has exactly two data parents:
> `{"role":"previous_state","read_event_id":...}` and `{"role":"coupling","read_event_id":...}`.
> The independent walker follows those receipts to verify that the first sources step k−1 and the
> second sources the immutable coupling-initialization write.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
