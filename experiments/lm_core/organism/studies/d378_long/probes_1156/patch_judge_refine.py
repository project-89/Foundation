"""11.156 refinement (apply after the running twin): the place may be claimed only by the cue's family (slots whose keys
accept the cue), and the usual cosine's variance is bias-corrected for its start at zero."""
import sys

ROOT = sys.argv[1]


def patch(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        c = s.count(a)
        if c != 1:
            raise SystemExit(f"{path}: expected 1 of {a[:90]!r}, found {c}")
        s = s.replace(a, b)
    open(path, "w").write(s)
    print("patched", path)


patch(f"{ROOT}/organism.py", [
    # doc: who may claim the place; the variance's start
    ("#   0, 1) (the reading within one spread of m's usual place: 0; two or more out: 1) and r = max over the other judged\n"
     "#   slots of clip(2 - z_j, 0, 1) (the reading is someone else's usual place). A reading that is no slot's place (after a\n",
     "#   0, 1) (the reading within one spread of m's usual place: 0; two or more out: 1) and r = max over the other judged\n"
     "#   slots of the cue's family (in use, keys at their acceptance bar: the slots that answer this cue) of clip(2 - z_j,\n"
     "#   0, 1) (the reading is another answerer's usual place). The variance is bias-corrected for its start at zero (1 -\n"
     "#   (1 - PLACE_RATE)^(n - 2) after n successes). A reading that is no answerer's place (after a\n"),
    # signature: the cue
    ("    def _place_h(self, m, rewarded):\n",
     "    def _place_h(self, m, rewarded, cue=None, mask=None):\n"),
    ("        sd = np.maximum(np.sqrt(np.maximum(body.place_var, 0.0)), PLACE_SD_FLOOR)\n"
     "        z = (body.place_mean - cos) / sd                   # each slot's departure from its usual place, in spreads\n"
     "        foreign = min(1.0, max(0.0, float(z[m]) - 1.0))\n"
     "        others = judged.copy()\n",
     "        updates = np.maximum(body.place_n - 2.0, 1.0)     # the variance's leaky updates so far (from the third success)\n"
     "        var = np.maximum(body.place_var, 0.0) / (1.0 - (1.0 - PLACE_RATE) ** updates)\n"
     "        sd = np.maximum(np.sqrt(var), PLACE_SD_FLOOR)\n"
     "        z = (body.place_mean - cos) / sd                   # each slot's departure from its usual place, in spreads\n"
     "        foreign = min(1.0, max(0.0, float(z[m]) - 1.0))\n"
     "        others = judged.copy()\n"
     "        if cue is not None:                                # only the cue's family can claim the place\n"
     "            k = keys.all_key_matches(body.C, body, keys.cue_pattern(np.ravel(cue), np.ravel(mask).astype(bool)))\n"
     "            others &= np.array([bool(self.filing.in_use[j]) and k[j] >= self.filing.acceptance_bar(j)\n"
     "                                for j in range(body.registers)])\n"),
    ("        hp = self._place_h(m, rewarded) if getattr(self, \"place_judge\", None) is not None else 1.0\n",
     "        hp = self._place_h(m, rewarded, cue, mask) if getattr(self, \"place_judge\", None) is not None else 1.0\n"),
])
