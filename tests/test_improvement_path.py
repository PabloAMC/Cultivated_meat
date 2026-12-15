#!/usr/bin/env python3
"""test_improvement_path.py: the greedy improvement path (improvement_path.py, research_notes/improvement_path.md).

Pins what must hold for any path, and the findings the note states: the cost never rises along a path, a case's own inputs are
left as they were, the low-lactate example's path starts at its reference cost, and in Meatly's case the first levers are the
waste levers (lactate yield, ammonia tolerated) and the medium reuse, in the order the note gives."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import improvement_path as IP
import inputs
import scenarios as S


def check() -> list:
    fails = []
    before = dict(inputs.REGISTRY)
    ll = IP.path("low_lactate")
    me = IP.path("meatly")
    half = IP.path("meatly", 0.5)
    if inputs.REGISTRY != before:
        fails.append("a path left an input changed")
    # the low-lactate path starts at the reference point's own cost
    ref = S.run(S.SCENARIOS["central"].choice)["total"]
    if abs(ll["rows"][0]["cost"] - ref) > 1e-6:
        fails.append(f"low-lactate path starts at {ll['rows'][0]['cost']:.3f}, the reference point costs {ref:.3f}")
    for p in (ll, me, half):
        costs = [r["cost"] for r in p["rows"]]
        if any(b > a + 1e-9 for a, b in zip(costs, costs[1:])):
            fails.append(f"{p['case']} (reach {p['reach']}): the cost rose along the path")
        if any(v < -1e-9 or v > 1 + 1e-9 for r in p["rows"] for v in r["x"].values()):
            fails.append(f"{p['case']}: a lever left its 0 to 1 scale")
        if not (len(p["rows"]) > 5 and costs[-1] < 0.5 * costs[0]):
            fails.append(f"{p['case']}: the path should at least halve the cost ({costs[0]:.1f} -> {costs[-1]:.1f})")
    # Meatly's case: the waste levers and the medium reuse lead, with or without every end reached
    lead = {"Lactate per glucose, mol/mol", "Ammonia held in the tank, mM", "Share of the medium cleaned and reused"}
    for p in (me, half):
        if set(IP.order(p)[:3]) != lead:
            fails.append(f"Meatly (reach {p['reach']}): first three levers are {IP.order(p)[:3]}")
    # at its start the case costs hundreds of dollars a kilo and passes hundreds of litres of medium a kilo
    r0 = me["rows"][0]
    if not (150 < r0["cost"] < 400 and 300 < r0["medium_l"] < 700):
        fails.append(f"Meatly start: ${r0['cost']:.0f} a kilo, {r0['medium_l']:.0f} L/kg")
    # in the low-lactate example medium reuse saves little against a membrane's cost per litre; it is not the first lever
    if IP.order(ll)[0] == "Share of the medium cleaned and reused":
        fails.append("low-lactate: medium reuse should not lead")
    return fails


def test_improvement_path():
    assert not check()


if __name__ == "__main__":
    fails = check()
    for f in fails:
        print("FAIL:", f)
    print("PASS: the improvement path holds." if not fails else f"{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)
