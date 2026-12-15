"""Synthetic regression checks. No simulation of benchmark targets."""
import tempfile
import unittest
from pathlib import Path

import numpy as np

import exp_lp100_multiscale_living_protein_folding as bench
import exp_lp100_summary as stats


def panel():
    def row(seed):
        return dict(seed=seed, E_final=0., E_rescore_living=0., rmsd_ang=3.,
                    gdt_ts=0.625, lyap_violations=0, pooled_annealed=1., initial_rmsd=4.)

    return {
        "blind": {p: {a: [row(s) for s in stats.BLIND_SEEDS] for a in stats.BLIND_ARMS}
                  for p in stats.BLIND},
        "kink": {p: {a: [row(s) for s in stats.KINK_SEEDS] for a in stats.KINK_ARMS}
                 for p in stats.KINK},
        "decoy": {p: {a: [[0.] + list(range(32)) for _ in range(8 if a == "shuffled" else 1)]
                      for a in stats.DECOY_ARMS} for p in stats.PRIMARY},
    }


class TestLP100(unittest.TestCase):
    def test_c_mobility_and_covariance(self):
        with tempfile.TemporaryDirectory() as d:
            bench.compile_benchmark(Path(d))
            bench.init_worker(Path(d))
            bench.check_projectors()

    def test_g08_and_selection(self):
        raw = panel()
        for p in stats.PRIMARY:
            trials = raw["blind"][p]["multi"]
            trials[0].update(E_final=-1., rmsd_ang=3.7)
            trials[1].update(E_rescore_living=-2., rmsd_ang=2.)
            raw["blind"][p]["base"][0]["E_rescore_living"] = -2.
        s = stats.summarize(raw)
        self.assertTrue(s["gates"]["G08_legacy_base"])
        self.assertFalse(s["gates"]["G08_matched_base"])
        self.assertEqual(s["blind"]["1le1"]["multi"]["selected_rmsd"], 3.7)
        self.assertEqual(s["blind"]["1le1"]["multi"]["best_rmsd"], 2.)
        raw["blind"]["1le1"]["multi"][0]["lyap_violations"] = 1
        self.assertFalse(stats.summarize(raw)["gates"]["G08_legacy_base"])

    def test_paired_trials(self):
        raw = panel()
        for arms in raw["kink"].values():
            for r in arms["multi"][:7]:
                r["rmsd_ang"] = 2.
            arms["legacy"].reverse()
        self.assertTrue(stats.summarize(raw)["gates"]["kink_escape"])
        raw["kink"]["1le1"]["multi"][6]["rmsd_ang"] = 3.
        self.assertFalse(stats.summarize(raw)["gates"]["kink_escape"])
        raw["kink"]["1le1"]["multi"][0]["seed"] += 1
        with self.assertRaises(ValueError):
            stats.summarize(raw)

    def test_population_z(self):
        raw = panel()
        d = stats.summarize(raw)["decoy"]["1le1"]["living"]
        self.assertEqual(d["ranks"], [1])
        self.assertAlmostEqual(d["mean_z"], -15.5 / np.std(np.arange(32)))


if __name__ == "__main__":
    unittest.main()
