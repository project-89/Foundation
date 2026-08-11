# K Write/Read Localization v1.2 — Diff-focused Contract Review

**Verdict: FATAL — narrow and repairable**

## Independence and custody

This was a fresh read-only review of the exact submitted v1.2 candidate. The reviewer did not
author the amendment and performed no runner, seed, request, image, qualification, or scientific
execution.

- Work: `LMWORK-0025`
- Candidate commit: `5f2dafa93f6b960ee4c635d75ef6cd422fe9710a`
- Candidate tree: `fe33673babc01d4f51934a3e551f00abde06be6a`
- Candidate: `experiments/lm_core/protocols/K_WRITE_READ_LOCALIZATION_V1_2.md`
- Candidate SHA-256: `673af06900891a9a434c405a19bb596c8a498518ee94ce66cd64733297ba4ce7`
- Candidate size: 13,711 bytes / 298 lines
- Submission event: `20260811T223708Z-LM-CORE-RIG-decision-e5bf6af5ffca`
- Bound predecessor SHA-256: `8547818daae7a4e45eb3af11df1e06c127836e4c18ec1eb77a97ed1aa35ef021`

The predecessor v1.1 bytes are unchanged. The candidate makes no fourth scientific change beyond
the three declared compatibility repairs.

## F1 — impossible signed-zero fixture

Section 5.3 freezes exact IEEE-754 binary64 multiplication:

```text
term = RN(value_rows[s][v_sites[j]] * theta_words[v_sites[j]])
```

Theta is `+0` on V, while the Hadamard value rows contain both `+1/4` and `-1/4`. IEEE-754 sign
rules therefore require:

```text
(+1/4) * (+0) = +0 = 0000000000000000
(-1/4) * (+0) = -0 = 8000000000000000
```

Across the frozen 64 products, exactly 40 are positive zero and 24 are negative zero. The
candidate instead requires every term to be positive zero. Normalizing negative zero would violate
the separately frozen exact multiplication and trace. N2 therefore cannot satisfy its own
contract.

The repair must preserve the exact signed-zero product pattern. The subsequent additions and all
four final scores may remain positive zero, with prediction 0 and balanced accuracy `4/16`.

## F2 — non-total N2 failure classification

Section 5.6 maps N2 failures to four possible existing tokens “as appropriate.” This leaves the
builder to decide which verdict token applies. The successor must give every N2 failure family one
exact token, with the existing v1.1 verdict precedence resolving simultaneous failures.

## Passed surfaces

- exact six-key environment: PASS;
- uppercase-hyphen command grammar, digest transformation, and collision hard stop: PASS;
- recursively closed K-free request: PASS;
- distinct statically linked executable and exact argv: PASS;
- exact 131-event trace count and order: PASS except the signed-zero fixture;
- six-field child receipt and six-field custody join: PASS;
- hostile-capsule boundary and auxiliary no-credit ceiling: PASS;
- preservation of v1.1 scientific algebra and scope: PASS.

## Required recovery

Adjudicate `LMWORK-0025` blocked. Preserve its bytes and this FATAL. Register a versioned v1.3
design successor changing only the two E3 defects above. Construction must move from the previously
reserved `LMWORK-0026` to `LMWORK-0027`; no executable or scientific material may exist before the
v1.3 successor passes a fresh diff review.
