"""Render a local EXP-LP-100 summary from the locked JSON using only the standard library."""

import argparse
import json
from pathlib import Path

TARGETS = ("1le1", "1l2y", "1fsd", "1vii", "1crn", "1pgb")
ARMS = ("multi", "legacy", "base", "single", "base_legacy", "frozen_hi", "frozen_dm", "shuffled")
HEADERS = ("● Multi", "■ Legacy", "◆ K=0", "Single", "Legacy K=0", "Frozen Hi", "Frozen DM", "Shuffled")

STYLE = """
*{box-sizing:border-box}body{margin:0;background:#f3f5f4;color:#172d3d;font:15px/1.4 system-ui,sans-serif}
main{margin:auto;max-width:1180px;padding:24px 3vw}header{border-top:4px solid #00655a;padding-top:12px}
h1,h2,p{margin:0}h1{font-size:clamp(24px,4vw,34px);letter-spacing:-.04em}h2,summary{font-size:17px;font-weight:700}
p{font-size:14px;color:#425566;margin:3px 0 8px}small{font-weight:750;color:#00655a;letter-spacing:.12em}
section,details{background:white;border:1px solid #d7dede;border-radius:12px;padding:14px 18px;margin:12px 0}
.scroll{overflow-x:auto}table{width:100%;min-width:900px;border-collapse:collapse;font-variant-numeric:tabular-nums}
td,th{padding:3px 7px;white-space:nowrap;text-align:right;border-bottom:1px solid #e4e9ec}
th:first-child{text-align:left;position:sticky;left:0;background:white}thead th{font-size:13px;color:#435669}
th:nth-child(2){font-weight:500;text-align:center}td:nth-child(2){width:160px}
tr>:nth-child(3){color:#00655a;background:#edf8f6;font-weight:700}tr>:nth-child(4){color:#a63e00}
tr>:nth-child(5){color:#5546a4}u{text-underline-offset:3px;text-decoration-thickness:2px}
svg{display:block;margin:auto}summary{cursor:pointer}details section{border:0;padding:0;margin:15px 0 0}
.kinks{display:grid;grid-template-columns:repeat(auto-fit,minmax(216px,1fr));gap:12px}
.kinks div{border-top:1px solid #ced9da;padding-top:6px}.kinks span{font-size:13px;display:flex;align-items:center;
justify-content:space-between;gap:6px;font-variant-numeric:tabular-nums;line-height:1.8}
.kinks svg{margin:0 0 0 auto}.kinks b{min-width:38px;text-align:right}
@media print{body{background:white}main{padding:0}section{break-inside:avoid}.scroll{overflow:visible}
table{min-width:0;font-size:11px}thead th{font-size:10px}td,th{padding:2px}details{break-before:page}}
"""


def plot(values, low, high):
    def x(value):
        return 74 if low == high else 5 + (value - low) * 138 / (high - low)
    a, b, c = map(x, values[:3])
    return f'''<svg width="148" height="24" aria-hidden="true" viewBox="0 0 148 24">
    <path d="M5 12h138M5 8v8M143 8v8" stroke="#bcc9cd"/>
    <circle cx="{a:.2f}" cy="5" r="4" fill="#00655a"/>
    <rect x="{b-3.5:.2f}" y="8.5" width="7" height="7" fill="#a63e00"/>
    <path d="M{c:.2f} 15l4 4-4 4-4-4Z" fill="#5546a4"/></svg>'''


def panel(blind, key, title, description, precision=2):
    rows = [[float(blind[p][a][key]) for a in ARMS] for p in TARGETS]
    domain = [v for row in rows for v in row[:3]]
    lo, hi = min(domain), max(domain)
    labels = "".join(f'<th scope="col">{label}</th>' for label in HEADERS)
    body = []
    for pid, row in zip(TARGETS, rows):
        best = (max if key == "selected_gdt" else min)(row)
        cells = [f"<u>{v:.{precision}f}</u>" if v == best else f"{v:.{precision}f}" for v in row]
        body.append(f'<tr><th scope="row">{pid.upper()}</th><td>{plot(row, lo, hi)}</td>'
                    + "".join(f"<td>{v}</td>" for v in cells) + "</tr>")
    return f'''<section><h2 id="{key}">{title}</h2><p>{description}</p>
    <div class="scroll"><table aria-labelledby="{key}"><thead><tr><th scope="col">Target</th>
    <th scope="col">{lo:.{precision}f} ⟶ {hi:.{precision}f}</th>{labels}</tr></thead>
    <tbody>{"".join(body)}</tbody></table></div></section>'''


def paired(wins, arm, label, color):
    n = int(wins[arm])
    return f'''<span>vs {label}<svg width="106" height="10" aria-hidden="true">
    <path d="M0 5h106" stroke="#dfe6e8" stroke-width="9" stroke-dasharray="7 2"/>
    <path d="M0 5h{9*n}" stroke="{color}" stroke-width="9" stroke-dasharray="7 2"/>
    </svg><b>{n}/12</b></span>'''


def render(results) -> str:
    summary = results["summary"]
    blind = summary["blind"]
    kink = []
    for pid in TARGETS[:4]:
        wins = summary["kink"][pid]["wins"]
        kink.append(f"<div><strong>{pid.upper()}</strong>"
                    + paired(wins, "legacy", "Legacy", "#a63e00")
                    + paired(wins, "frozen_hi", "Frozen Hi", "#475f75") + "</div>")
    return f'''<!doctype html><html lang="en"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>EXP-LP-100 · Blind structure benchmark</title><style>{STYLE}</style><main>
    <header><small>EXP-LP-100 &nbsp; / &nbsp; FIXED BENCHMARK</small><h1>Blind structure benchmark</h1>
    <p>Each plot compares multiscale Living, the original Living sampler and the matched K=0 control.
    Underlines mark the best unrounded value across all eight arms for each target.</p></header>
    {panel(blind, "selected_rmsd", "Energy-selected Cα RMSD · Å ↓", "Each arm picks its lowest internal energy. Lower RMSD means a closer match to the reference.")}
    {panel(blind, "best_energy", "Minimum common energy · kcal/mol ↓", "Final structures are rescored with the same living objective. This minimum can come from a different run than the structure above.")}
    <section><h2>Five-residue kink recovery</h2><p>Each filled mark counts a paired trial where multiscale Living finished closer to the reference than the named control.</p>
    <div class="kinks">{"".join(kink)}</div></section>
    <details><summary>Energy-selected GDT and oracle RMSD</summary>
    {panel(blind, "selected_gdt", "Energy-selected GDT · fraction ↑", "Higher is better. The score averages fractions within 1, 2, 4 and 8 Å after a single Kabsch alignment.", 3)}
    {panel(blind, "best_rmsd", "Oracle minimum Cα RMSD · Å ↓", "This retrospective selection uses the reference structure. It measures the closest sampled candidate.")}</details>
    </main></html>'''


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(render(json.loads(args.results.read_text(encoding="utf-8"))), encoding="utf-8")
