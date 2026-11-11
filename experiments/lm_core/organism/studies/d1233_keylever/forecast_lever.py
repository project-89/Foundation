"""11.233: THE WEAR FORECAST AT THE HORIZON SETTING WITH AND WITHOUT THE WEAR TERM (passive; no organism is opened).
wear_forecast.py's own forecast (11.225 follow-up, unchanged, with the fit it saved in forecast_check.json), run on
the filler sequences of seeds 105 and 106 at 32 back to 512 per combination, once with the law's rate (2.572e-5 a
hearing, the organism as built) and once with the rate set to 0 (a key that only its trace changes). Written and
committed before any lever run starts.
usage: forecast_lever.py D1225_DIR OUT_JSON"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d1225_replay"))
import wear_forecast as wf  # noqa: E402

MARKS = [24, 48, 96, 160, 256, 384, 512]


def main():
    d, out = sys.argv[1:3]
    fit = tuple(json.load(open(f"{d}/forecast_check.json"))["fit"])
    rho = wf.RHO
    res = {"fit": fit, "marks": MARKS}
    print(f"fit (wear_forecast.py's, on the twenty): noisy mean = {fit[0]:.4f} x clean, sd^2 = {fit[1]:.4f}^2 +"
          f" {fit[2]:.5f} (1 - clean^2); bar {wf.BAR}")
    for seed in (105, 106):
        fillers = json.load(open(f"{d}/P_HZ32_{seed}_t3.json"))["fillers"]
        row = {}
        for label, r in (("as_built", rho), ("no_wear", 0.0)):
            wf.RHO = r
            fc, n_end, plays = wf.forecast(fillers, len(fillers) + 1, MARKS, fit)
            top = max(n_end.values())
            row[label] = {"forecast": fc, "n_end_max": top, "clean_end_min": wf.clean_of(top)}
            print(f"seed {seed} {label:8s}: " + "  ".join(f"{a}-{b} {f:.4f}" for a, b, f in zip([0] + MARKS, MARKS, fc))
                  + f";  the busiest key at the end: n {top:.0f}, clean {wf.clean_of(top):.4f}")
        wf.RHO = rho
        res[str(seed)] = row
    json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
