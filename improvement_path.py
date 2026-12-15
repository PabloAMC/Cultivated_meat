#!/usr/bin/env python3
"""
improvement_path.py: which lever to move first, and when to switch to the next (2026-12-15).

Why not a gradient
------------------
A gradient of cost on the engine's levers does not work. The levers have different units, so "dollars per hour of doubling" and
"dollars per mmol of lactate" cannot be compared without choosing a scale. The density is set by whichever limit binds first
(oxygen, waste, the CO2 column), so a lever is worth nothing until its limit binds and then suddenly a lot. A small step misses a
lever that pays only after a long move.

What this does instead
----------------------
Every lever goes on one scale, 0 at the case's own value and 1 at the all-favourable example's value
(`scenarios.all_favourable`). At each step it tries moving each lever a quarter of the way further, keeps the move that lowers the
cost most, and repeats. The result is the order in which to push, the dollars each step saves, and, for every lever at every
step, what a quarter step would save. A lever shows up late when something else limits first.

The scale is a judgement: a quarter of the lactate-yield range is not the same effort as a quarter of the doubling-time range. It
is stated, and the order can change if the ends change (`END_NOTE`). The path is greedy: it can miss a pair of levers that pay
only together.

Cases: `meatly` (the cells and medium of Lopes and Cruz 2026, one 1 L run, with the acoustic separator it used) and
`low_lactate` (the model's reference point). Run:

    python improvement_path.py              # both, as text
    python improvement_path.py --markdown   # the tables for the note
    python improvement_path.py --png        # the chart, research_notes/improvement_path_<case>.png
"""
from __future__ import annotations

import sys
from dataclasses import dataclass

import floor_physics as fp
import retention
import scenarios as S

from inputs import value

STEP = 0.25
MIN_GAIN = 0.005       # $ a kilo: a quarter step that saves less than this is not a reason to move
_DEFAULT_INPUT = {"min_perfusion": "pf_min_perfusion"}
GBP_USD = 1.28          # the page's pound rate, a 2024-25 average (page text: "pounds at $1.28")

# The Meatly run, as the engine's arguments. Observed, not model inputs: research_notes/evidence_meatly_acoustic_2026.md
# (conversions in section 3). Cell mass is not measured in the run: 2 ng, the model's, with the 1 to 3 ng range in the note.
MEATLY_RUN = dict(
    mode="perfusion", doubling_h=66.0,                 # mean over days 11-18 at 8 vessel volumes a day
    mass_pg=2000.0,
    nh3_kg=1.73 / 2.0,                                 # 1.73 pmol per cell grown over 2 ng a cell = 0.865 mol per kg wet
    lac_yield=1.4,                                     # mol lactate per mol glucose, the run's median
    nh3_limit=2.5, lac_limit=25.0,                     # the levels the run held, a choice and not a measured tolerance
    medium_price=0.22 * GBP_USD, gf_in_medium=0.0, growth_factors=0.0,      # protein-free medium at 22p a litre: no growth factors in it
    hazard=0.0,                                        # a 1 L bench run reports no lost runs
)


@dataclass(frozen=True)
class Lever:
    key: str            # explore() argument
    label: str
    end: float          # the all-favourable example's value
    extra: tuple = ()   # further explore() arguments that go with it (a cleaning route)


def _levers(end_kw: dict) -> list:
    """The levers, ends read from the all-favourable example's own explore() arguments."""
    return [
        Lever("doubling_h", "Doubling time, h", end_kw["doubling_h"]),
        Lever("lac_yield", "Lactate per glucose, mol/mol", end_kw["lac_yield"]),
        Lever("nh3_kg", "Ammonia made, mol/kg", end_kw["nh3_kg"]),
        Lever("lac_limit", "Lactate held in the tank, mM", end_kw["lac_limit"]),
        Lever("nh3_limit", "Ammonia held in the tank, mM", end_kw["nh3_limit"]),
        Lever("min_perfusion", "Least medium flow, mL/g/day", end_kw["min_perfusion"]),
        Lever("medium_price", "Medium price, $/L", end_kw["medium_price"]),
        Lever("hazard", "Runs lost, share a day", end_kw["hazard"]),
        Lever("clean_share", "Share of the medium cleaned and reused", 0.9, extra=(("clean", "electrodialysis"),)),
    ]


END_NOTE = ("Ends are the all-favourable example's values, so every lever is moved only as far as some source already assumes "
            "inside the model's limits. The medium cleaned and reused ends at 90% of the litres that would clear all the waste.")


def _case(name: str) -> dict:
    """{'kw': start explore() arguments, 'cost': function of kw -> result dict}"""
    if name == "meatly":
        kw = S.explore_kwargs(S.SCENARIOS["central"].choice)
        kw.update(MEATLY_RUN)
        return {"kw": kw, "label": "Meatly's run: DF-1 cells, 66 h doubling, acoustic separator, protein-free medium",
                "cost": lambda k: retention.scenario_cost("acoustic", k)}
    if name == "low_lactate":
        kw = S.explore_kwargs(S.SCENARIOS["central"].choice)
        return {"kw": kw, "label": "The low-lactate example", "cost": lambda k: {**fp.explore(**k)}}
    raise KeyError(name)


def _at(kw: dict, levers: list, x: dict, reach: float = 1.0) -> dict:
    """The explore() arguments with each lever `x[key]` of the way (0..1) from the case's value to its end. `reach` shortens every
    end to that share of the way (the check that the order does not hang on how far the ends are)."""
    out = dict(kw)
    for lv in levers:
        f = x[lv.key]
        start = kw.get(lv.key)
        if lv.key == "clean_share":
            start = 0.0
        elif start is None:                       # an argument the case leaves at the engine's default input
            start = value(_DEFAULT_INPUT[lv.key])
        out[lv.key] = start + f * reach * (lv.end - start)
        if f > 0.0:
            out.update(dict(lv.extra))
    return out


def path(name: str, reach: float = 1.0) -> dict:
    """The greedy path for a case: rows of {step, moved, cost, limit, medium_l, density, gains: {lever: dollars a quarter step saves}}."""
    case = _case(name)
    end_kw = S.all_favourable()["kw"]
    levers = _levers(end_kw)
    kw = case["kw"]
    x = {lv.key: 0.0 for lv in levers}
    run = lambda xs: case["cost"](_at(kw, levers, xs, reach))
    cur = run(x)
    rows = [dict(step=0, moved=None, cost=cur["total"], limit=cur.get("limit"), medium_l=cur.get("medium_l"),
                 density=cur.get("density"), x=dict(x), gains={})]
    while any(v < 1.0 - 1e-9 for v in x.values()):
        gains, results = {}, {}
        for lv in levers:
            if x[lv.key] >= 1.0 - 1e-9:
                continue
            trial = {**x, lv.key: min(1.0, x[lv.key] + STEP)}
            r = run(trial)
            results[lv.key] = r
            gains[lv.key] = cur["total"] - r["total"]
        best = max(gains, key=gains.get)
        if gains[best] <= MIN_GAIN:             # no lever pays any more at this point: the rest never matter on this path
            break
        x[best] = min(1.0, x[best] + STEP)
        cur = results[best]
        rows.append(dict(step=len(rows), moved=best, cost=cur["total"], limit=cur.get("limit"), medium_l=cur.get("medium_l"),
                         density=cur.get("density"), x=dict(x), gains=gains))
    return {"case": name, "label": case["label"], "levers": levers, "rows": rows, "start_kw": kw, "reach": reach}


def summary(p: dict) -> list:
    """Per lever: dollars saved over the whole path (as chosen, in order) and the step it was first moved."""
    names = {lv.key: lv.label for lv in p["levers"]}
    saved, first = {}, {}   # levers never moved are the ones that did not matter on this path (see `unused`)
    for a, b in zip(p["rows"], p["rows"][1:]):
        saved[b["moved"]] = saved.get(b["moved"], 0.0) + (a["cost"] - b["cost"])
        first.setdefault(b["moved"], b["step"])
    return sorted(((names[k], first[k], v) for k, v in saved.items()), key=lambda t: t[1])


def order(p: dict) -> list:
    """The levers in the order the path first moved them."""
    names = {lv.key: lv.label for lv in p["levers"]}
    return [names[k] for k in dict.fromkeys(r["moved"] for r in p["rows"] if r["moved"])]


def unused(p: dict) -> list:
    """Levers the path never moved: a quarter step of them saved nothing worth the name at every step."""
    moved = {r["moved"] for r in p["rows"] if r["moved"]}
    return [lv.label for lv in p["levers"] if lv.key not in moved]


def markdown(p: dict) -> str:
    names = {lv.key: lv.label for lv in p["levers"]}
    out = [f"**{p['label']}**: ${p['rows'][0]['cost']:.2f} a kilo at the start, ${p['rows'][-1]['cost']:.2f} with every lever at its end.",
           "", "| step | lever moved a quarter further | cost, $/kg | saved | density, g/L | medium, L/kg | what limits |", "|---:|---|---:|---:|---:|---:|---|"]
    prev = None
    for r in p["rows"]:
        if r["moved"] is None:
            out.append(f"| 0 | start | {r['cost']:.2f} | | {r['density']:.0f} | {r['medium_l']:.0f} | {r['limit']} |")
        else:
            out.append(f"| {r['step']} | {names[r['moved']]} (to {r['x'][r['moved']] * 100:.0f}%) | {r['cost']:.2f} | {prev - r['cost']:.2f} | "
                       f"{r['density']:.0f} | {r['medium_l']:.0f} | {r['limit']} |")
        prev = r["cost"]
    out += ["", "| lever | first moved at step | saved along the path, $/kg |", "|---|---:|---:|"]
    out += [f"| {n} | {s} | {v:.2f} |" for n, s, v in summary(p)]
    if unused(p):
        out += ["", "Never worth a step on this path: " + "; ".join(unused(p)) + "."]
    return "\n".join(out)


def blocks(p: dict) -> list:
    """The path as one block per run of quarter-steps on the same lever: {key, label, before, after, v0, v1} (costs, and the lever's
    own value before and after, in its own units)."""
    levers = {lv.key: lv for lv in p["levers"]}
    kw, reach = p["start_kw"], p.get("reach", 1.0)

    def val(key, x):
        lv = levers[key]
        start = 0.0 if key == "clean_share" else (kw.get(key) if kw.get(key) is not None else value(_DEFAULT_INPUT[key]))
        return start + x * reach * (lv.end - start)

    out = []
    for a, b in zip(p["rows"], p["rows"][1:]):
        k = b["moved"]
        if out and out[-1]["key"] == k:
            out[-1].update(after=b["cost"], v1=val(k, b["x"][k]))
        else:
            out.append(dict(key=k, label=levers[k].label, before=a["cost"], after=b["cost"],
                            v0=val(k, a["x"][k]), v1=val(k, b["x"][k])))
    return out


def _num(v: float) -> str:
    return f"{v:.3g}"


def per_lever(p: dict) -> list:
    """One row per lever the path moved, in the order it was first moved: {key, label, step, saved, v0, v1}: the dollars it saved
    along the whole path (its runs of steps added) and its value at the start and at the end of the path, in its own units."""
    out = {}
    for b in blocks(p):
        d = out.setdefault(b["key"], dict(key=b["key"], label=b["label"], saved=0.0, v0=b["v0"], v1=b["v1"], step=None))
        d["saved"] += b["before"] - b["after"]
        d["v1"] = b["v1"]
    first = {}
    for r in p["rows"][1:]:
        first.setdefault(r["moved"], r["step"])
    for k, d in out.items():
        d["step"] = first[k]
    return sorted(out.values(), key=lambda d: d["step"])


def png(p: dict, path_: str) -> None:
    """Two files: `path_`, one bar per lever (the dollars it saves along the path, in the order they are first pushed), and `path_`
    with `_detail` before the extension: what a quarter step of every lever would save at every step."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    esc = lambda t: t.replace("$", r"\$")
    levers = per_lever(p)
    keys = [lv.key for lv in p["levers"]]
    start, end = p["rows"][0]["cost"], p["rows"][-1]["cost"]
    fig, ax = plt.subplots(figsize=(11, 0.6 * len(levers) + 2.4))
    top = max(d["saved"] for d in levers)
    labels = []
    for i, d in enumerate(levers):
        ax.barh(i, d["saved"], color="#2a4d8f", height=0.6)
        unit = d["label"].split(",", 1)[1].strip() if "," in d["label"] else ""
        name = d["label"].split(",")[0]
        labels.append(esc(f"{i + 1}. {name}\n{_num(d['v0'])} to {_num(d['v1'])} {unit}"))
        ax.text(d["saved"], i, esc(f"  saves ${d['saved']:.1f}"), va="center", fontsize=9)
    ax.set_yticks(range(len(levers)), labels, fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0, top * 1.25)
    ax.set_xlabel(esc("dollars a kilo of cells saved along the path (2025 dollars)"))
    ax.set_title(esc(f"{p['label']}\n${start:.0f} a kilo at the start, ${end:.1f} with every lever at its end. "
                     "Levers in the order the path first pushes them."), fontsize=10, loc="left")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig(path_, dpi=130)
    plt.close(fig)

    names = {lv.key: lv.label for lv in p["levers"]}
    rows = p["rows"][1:]
    grid = np.full((len(keys), len(rows)), np.nan)
    for j, r in enumerate(rows):
        for i, k in enumerate(keys):
            if k in r["gains"]:
                grid[i, j] = max(r["gains"][k], 0.0)
    fig, a2 = plt.subplots(figsize=(11, 5))
    im = a2.imshow(np.log10(grid + 0.01), aspect="auto", cmap="viridis", extent=(0.5, len(rows) + 0.5, len(keys) - 0.5, -0.5))
    a2.set_yticks(range(len(keys)), [names[k] for k in keys], fontsize=8)
    a2.set_xlabel("step (a quarter of a lever's range each)")
    a2.set_title(p["label"] + "\nwhat a quarter step of each lever would save at that step (brighter = more); the box is the one taken",
                 fontsize=10, loc="left")
    for j, r in enumerate(rows):
        a2.plot(j + 1, keys.index(r["moved"]), marker="s", ms=5, color="#ff6b3d", mfc="none")
    fig.colorbar(im, ax=a2, label="log10 of $ saved a kilo", shrink=0.8)
    fig.tight_layout()
    fig.savefig(path_.replace(".png", "_detail.png"), dpi=130)
    plt.close(fig)


def main() -> None:
    cases = ("meatly", "low_lactate")
    for name in cases:
        p = path(name)
        if "--png" in sys.argv:
            png(p, f"research_notes/improvement_path_{name}.png")
        print(markdown(p) if "--markdown" in sys.argv or "--png" in sys.argv else
              "\n".join(f"  {n:<45} step {s:>2}  saves ${v:7.2f}" for n, s, v in summary(p)))
        print()
    print(END_NOTE)


if __name__ == "__main__":
    main()
