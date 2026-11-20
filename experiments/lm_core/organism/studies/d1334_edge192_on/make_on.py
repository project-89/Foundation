"""11.334: THE SIDE-192 BANDS LET RUN ON. Written BEFORE any run of this folder (a development look, kernel only).
usage: make_on.py lists DIR | parents DIR PREV_OUT
11.329's rule: "a band still moving at the end is let run on before it is read as a stop". After 4,800 learning
times three of its four kernel runs were not stopped by 11.332's rule. All four continue from their own final
states for 4,800 more learning times (24,000,000 steps): the three still widening, and the stopped one as a check
that "stopped" holds under fresh noise. Same lattice numbers (11.312's, through make_192.py), same kernel binary.
The final state (th, Kx, Ky) is the kernel's whole state: the price is recomputed at every step and the total is
taken from the starting file, so a run from a final state with an independent stream of noise is a continuation.
Noise: old stream + 200 (11.314's runs let run on used + 100; here that would be 401, the name of the Python
instrument's stream). Names N_L192_w<plant>_s<old stream>; one run per list."""
import importlib.util, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    s = importlib.util.spec_from_file_location(name, os.path.join(HERE, "..", rel))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m192 = _load("make_192", os.path.join("d1329_edge192", "make_192.py"))
T, K, ETA, DT, L, LENGTH = m192.T, m192.K, m192.ETA, m192.DT, m192.L, m192.LENGTH
RUNS = [(2 * m + 1, s) for m in m192.MS for s in m192.KERNEL_STREAMS]      # (77, 301), (77, 302), (85, 301), (85, 302)
SHIFT = 200
def lists():
    return {f"jobs_N_{k}.txt": [f"N_L{L}_w{w}_s{s} hebbfloor file:@P@/cont_K_L{L}_w{w}_s{s}.npz {L} {T} {ETA} {K} {DT} {LENGTH} {s + SHIFT}"]
            for k, (w, s) in enumerate(RUNS, 1)}
def main():
    mode, d = sys.argv[1], sys.argv[2]
    os.makedirs(d, exist_ok=True)
    if mode == "parents":
        prev = sys.argv[3]
        for w, s in RUNS:
            shutil.copyfile(os.path.join(prev, f"K_L{L}_w{w}_s{s}.npz"), os.path.join(d, f"cont_K_L{L}_w{w}_s{s}.npz"))
        print(f"{len(RUNS)} final states of 11.329 copied"); return
    for name, lines in lists().items():
        open(os.path.join(d, name), "w").write("\n".join(lines) + "\n")
    print(f"{len(lists())} lists written")
if __name__ == "__main__":
    main()
