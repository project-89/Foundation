# Grandfather compatibility cleanup

Living Mind v2 activation preserved twenty nonterminal legacy work rows. Their
history, scopes, dependencies, and adjudications remain immutable. They are not,
however, twenty permanently running workers.

The minimum research runtime uses this operational rule:

1. A frozen grandfather row with no live, unexpired legacy claim is dormant and
   consumes no runtime slot.
2. A live legacy claim restores that row's exact scope/resource conflict.
3. A malformed claim record fails the schedule closed.
4. Expired claims are ignored without rewriting or deleting their evidence.
5. Foundation's activation certificate and raw scheduler projection remain
   unchanged; the cleanup is an explicit, visible research-runtime projection.

At cleanup time, Foundation reported zero sessions, zero v2 activities, and no
live legacy work claims. The twenty preserved grandfather identifiers were:

- `LMFORMAL-0013`
- `LMWORK-0002`, `LMWORK-0003`, `LMWORK-0004`, `LMWORK-0005`, `LMWORK-0006`
- `LMWORK-0007`, `LMWORK-0008`, `LMWORK-0010`, `LMWORK-0011`
- `LMWORK-0018`, `LMWORK-0019`, `LMWORK-0020`, `LMWORK-0021`, `LMWORK-0023`
- `LMWORK-0033`, `LMWORK-0036`, `LMWORK-0038`, `LMWORK-0039`, `LMWORK-0040`

This does not declare unfinished legacy research scientifically complete. It
only stops a dormant historical queue row from masquerading as live occupancy.
Any work worth resuming should be registered as a new v2 WorkSpec, preserving
the legacy row as provenance.
