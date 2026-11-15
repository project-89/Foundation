"""dry_smoke.py: static dry check of judge_256.py smoke (R-C2, B-C0) on STAND-INS built from the stored 128-back smoke S128
(d1247/smoke): S256_6 is S128 with the six-band arm's configuration; S256_7 widens the readings to 896 columns with a
synthesized seventh band and a copy of S128's pickled organism with bank 896, seven rates and a widened bank state (the
pickle is loaded with the snapshot's package and re-dumped; no dynamics). The judge's depth is passed as 128 for the dry
run only. Writes only under foundation-scratch/d1270_standin."""
import copy, json, os, pickle, shutil, sys, io, contextlib
import numpy as np
ST = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies"
os.environ["STUDIES_DIR"] = ST
os.environ.setdefault("HISTORY_VOCAB", "16")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import judge_256 as J
SRC = "/Users/parzival/workspace/foundation-runs/d1247/smoke/S128"
SA = "/Users/parzival/workspace/foundation-scratch/d1270_standin"
X, X6, X7 = J.arms()


def build(label, widen=True, rates7=None, bank7=896, bs7=True, six_extra=None, seven_extra=None):
    dst = f"{SA}/smoke_{label}/smoke"
    if os.path.exists(os.path.dirname(dst)):
        shutil.rmtree(os.path.dirname(dst))
    os.makedirs(dst)
    for arm, n in ((6, "S256_6"), (7, "S256_7")):
        j = json.load(open(SRC + ".json"))
        j["extra"] = copy.deepcopy(X6 if arm == 6 else X7)
        if arm == 6 and six_extra:
            j["extra"].update(six_extra)
        if arm == 7 and seven_extra:
            j["extra"].update(seven_extra)
        json.dump(j, open(f"{dst}/{n}.json", "w"))
        for e in (".json.law.json", ".json.cert.json"):
            shutil.copy(SRC + e, f"{dst}/{n}{e}")
        z = np.load(SRC + ".json.trace.npz")
        a = {k: np.asarray(z[k]) for k in z.files}
        if arm == 7 and widen:
            for P in (1, 2):
                r = a[f"ck{P}_reading"]
                a[f"ck{P}_reading"] = np.concatenate([r, r[:, -128:] + 0.1 * r.std() * np.random.default_rng(P).normal(size=(r.shape[0], 128))], axis=1)
        np.savez(f"{dst}/{n}.json.trace.npz", **a)
        if arm == 6:
            os.symlink(SRC + ".final.pkl", f"{dst}/{n}.final.pkl")
        else:
            ev = J.load_org(SRC + ".final.pkl", ST)
            ev.bank = bank7
            ev.bank_rates = tuple(rates7) if rates7 else tuple(3.0 ** -k for k in range(7))
            bs = ev.substrate.bank_state
            ev.substrate.bank_state = np.concatenate([bs, np.zeros((bs.shape[0], 128), bs.dtype)], axis=1) if bs7 else bs
            pickle.dump(ev, open(f"{dst}/{n}.final.pkl", "wb"), protocol=pickle.HIGHEST_PROTOCOL)
    return os.path.dirname(dst)


def run(label, expect, depth=128, **kw):
    d = build(label, **kw)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = J.smoke(d, depth=depth)
    ls = buf.getvalue().splitlines()
    print(f"=== {label}: exit {rc}; expected: {expect}")
    for x in ls:
        if "FAIL" in x and "ok" not in x[-6:] or x.startswith(("R-C2 and", "FAILS")):
            print("    " + x[:250])
    print("    last line: " + (ls[-1] if ls else ""))


run("BASE", "R-C2 and B-C0 HOLD")
run("WRONG_DEPTH", "FAILS: R-C2 (the judge asked 256 back, the stand-in is 128)", depth=None)
run("NARROW_READING", "FAILS: R-C2 and B-C0 (seven-band reading has 768 values)", widen=False)
run("RATES_NOT_THIRD", "FAILS: B-C0 (seventh rate is not a third of the sixth)", rates7=[3.0 ** -k for k in range(6)] + [3.0 ** -5 / 2])
run("BANK_768", "FAILS: B-C0 (bank 768 with seven rates)", bank7=768)
run("SIX_RATES", "FAILS: B-C0 (six rates in the seven-band organism)", rates7=[3.0 ** -k for k in range(6)])
run("WRONG_ARM_CONFIG", "FAILS: R-C2 (the seven-band smoke records no bank_bells)", seven_extra={"bank_bells": 6})
