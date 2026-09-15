# Pre-execution scheduling declaration correction

The first registration, Work `lmw2-8a8369b785e095fbcf881f5bca503ebb`, Spec
`153c661c2b9d2a69c0f03cba9bd91f5718a3b82cb2a9805785d727759e3b7f83`, is
preserved and operationally withdrawn. The author used resource class
`experiment`, which is a concurrency limit label, not a resource-capacity
class. Native planning refused `unknown_capacity_class` before any command,
Candidate, test, model load or attempt was executed. An earlier plan query
during incomplete registration returned not_ready; it likewise ran nothing.

The corrected input manifest changes scheduling.resource_class to the existing
`experiment_light` class (capacity 4 in committed work_registry.json), and adds
the administrative suffix `_LIGHT` to display_id to distinguish the preserved
withdrawn registration. An intermediate registration preserving the original
display_id was refused by the native unique-display identity guard, before
Work publication or execution; its temporary worktree is preserved at
`/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-research-register.3yqt5nkk/worktree`.
Question, command, donor, paths, 42 fixtures, claims and dependencies are byte-
equivalent as parsed values. These are administrative pre-execution replacements,
not a repeated qualification, a new science attempt or a review-budget reset.
Both registrations must be disclosed to independent software/Decision custody.
No source, scheduler implementation, capacity map or policy is changed.

The exact scientific/engineering source donor remains
`ed38315a1cf13816355862c9d7c0fc393819d458`; this note is not an extra qualified
postimage. Only one actual qualification is authorized. Future corrections
still obey PLAN.md and the registered review budget.
