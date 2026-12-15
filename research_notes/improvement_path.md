# The improvement path: which lever to move first, and when to switch

Date: 2026-12-15. Code: `improvement_path.py`; test: `tests/test_improvement_path.py`. Costs are 2025 dollars per kg of wet cells.
Charts: `improvement_path_meatly.png`, `improvement_path_low_lactate.png` (one bar per lever: the dollars it saves along the path). Detail heatmaps: `improvement_path_meatly_detail.png`, `improvement_path_low_lactate_detail.png`.

**The question** (Pablo): is there a good way to show the direction of greatest improvement in the model? A plain gradient is not
one (section 1). This note uses a greedy path on a common scale (section 2), applied to Meatly's run and to the low-lactate example.

## 1. Why not a gradient

- **Units.** Dollars per hour of doubling time and dollars per mmol of lactate cannot be compared without a scale for each lever.
- **Limits that switch.** The tank's density is set by whichever limit binds (oxygen, waste, the CO2 column). A lever does nothing
  until its limit is the one that binds, then pays a lot. A gradient at the start calls it useless.
- **Step size.** A small step misses a lever that pays only after a long move.

## 2. What the path does

Every lever sits on a 0 to 1 scale: 0 at the case's own value, 1 at the all-favourable example's value
(`scenarios.all_favourable`). The medium cleaned and reused runs from none to 90% of the litres that would clear all the waste
(electrodialysis, `medium_reuse.md`). At each step the path tries a quarter step of every lever, keeps the one that lowers the
cost most, and repeats. It stops when no quarter step saves more than half a cent. The main charts show each lever's total saving. The
detail charts show, for every lever at every step, what a quarter step would save: the levers light up and fade as the limit changes.

**Two limits of the method.** The scale is a judgement: a quarter of the lactate-yield range is not the same effort as a quarter of
the doubling-time range, so the path ranks where the *dollars* are for an equal share of each range, not where the effort is
cheapest. And it is greedy: a pair of levers that pay only together can be missed. As a check, the same paths with every end only
half as far give: Meatly `Lactate per glucose > Ammonia held in the tank > Share of the medium cleaned and reused > Medium price > Doubling time > Ammonia made`; low-lactate `Ammonia made > Doubling time > Lactate per glucose > Ammonia held in the tank > Share of the medium cleaned and reused > Runs lost`. Against the full-reach order, Meatly's first three levers
do not change; the low-lactate order moves more (reuse and lost runs drop behind the waste levers).

## 3. Meatly's case

The cells and medium of the preprint (`evidence_meatly_acoustic_2026.md`): DF-1 chicken fibroblasts, a 66 h doubling, 0.865 mol
of ammonia a kilo (1.73 pmol a cell at an assumed 2 ng), 1.4 mol lactate per mol glucose, the run's held levels of 25 mM lactate and
2.5 mM ammonia (operating choices, not measured tolerances), protein-free medium at 22p a litre ($0.28
at $1.28 a pound) with no growth factors in it, run in a 20 m3 stirred tank with the acoustic separator, sized by
`retention.scenario_cost`. Everything else is the model's reference point. The run itself was a 1 L bench culture: the case is what
its cells and medium would cost at the model's scale, not a forecast.

At the start it costs **$258 a kilo** and passes 482 litres of medium a kilo. With the same cells in
a filter loop it costs $487 (the loop's membranes cost about $0.7 a litre filtered in the model, and every litre of medium passes
the filter); the acoustic separator is the better start.

**Meatly's run: DF-1 cells, 66 h doubling, acoustic separator, protein-free medium**: $258.40 a kilo at the start, $11.91 with every lever at its end.

| step | lever moved a quarter further | cost, $/kg | saved | density, g/L | medium, L/kg | what limits |
|---:|---|---:|---:|---:|---:|---|
| 0 | start | 258.40 | | 152 | 482 | what the column can strip safely |
| 1 | Lactate per glucose, mol/mol (to 25%) | 209.53 | 48.87 | 152 | 381 | what the column can strip safely |
| 2 | Ammonia held in the tank, mM (to 25%) | 172.65 | 36.87 | 152 | 305 | what the column can strip safely |
| 3 | Share of the medium cleaned and reused (to 25%) | 154.23 | 18.42 | 204 | 257 | what the column can strip safely |
| 4 | Share of the medium cleaned and reused (to 50%) | 127.56 | 26.67 | 204 | 182 | what the column can strip safely |
| 5 | Share of the medium cleaned and reused (to 75%) | 100.57 | 27.00 | 204 | 108 | what the column can strip safely |
| 6 | Share of the medium cleaned and reused (to 100%) | 73.98 | 26.59 | 204 | 36 | what the column can strip safely |
| 7 | Ammonia made, mol/kg (to 25%) | 66.59 | 7.39 | 204 | 36 | what the column can strip safely |
| 8 | Doubling time, h (to 25%) | 57.21 | 9.38 | 193 | 28 | what the column can strip safely |
| 9 | Doubling time, h (to 50%) | 51.39 | 5.82 | 176 | 24 | what the column can strip safely |
| 10 | Ammonia held in the tank, mM (to 50%) | 46.02 | 5.37 | 176 | 22 | what the column can strip safely |
| 11 | Doubling time, h (to 75%) | 41.06 | 4.96 | 152 | 19 | what the column can strip safely |
| 12 | Doubling time, h (to 100%) | 37.48 | 3.58 | 113 | 19 | what the column can strip safely |
| 13 | Ammonia made, mol/kg (to 50%) | 31.61 | 5.87 | 113 | 16 | what the column can strip safely |
| 14 | Lactate per glucose, mol/mol (to 50%) | 27.90 | 3.70 | 113 | 13 | what the column can strip safely |
| 15 | Ammonia made, mol/kg (to 75%) | 21.41 | 6.49 | 113 | 10 | what the column can strip safely |
| 16 | Lactate per glucose, mol/mol (to 75%) | 19.46 | 1.95 | 113 | 9 | what the column can strip safely |
| 17 | Ammonia made, mol/kg (to 100%) | 16.79 | 2.68 | 113 | 9 | what the column can strip safely |
| 18 | Lactate per glucose, mol/mol (to 100%) | 13.45 | 3.34 | 113 | 9 | what the column can strip safely |
| 19 | Medium price, $/L (to 25%) | 12.96 | 0.49 | 113 | 9 | what the column can strip safely |
| 20 | Lactate held in the tank, mM (to 25%) | 12.50 | 0.46 | 113 | 9 | what the column can strip safely |
| 21 | Lactate held in the tank, mM (to 50%) | 12.31 | 0.19 | 113 | 9 | what the column can strip safely |
| 22 | Ammonia held in the tank, mM (to 75%) | 12.17 | 0.14 | 113 | 9 | what the column can strip safely |
| 23 | Lactate held in the tank, mM (to 75%) | 12.11 | 0.07 | 113 | 9 | what the column can strip safely |
| 24 | Ammonia held in the tank, mM (to 100%) | 11.92 | 0.19 | 113 | 9 | what the column can strip safely |
| 25 | Lactate held in the tank, mM (to 100%) | 11.91 | 0.01 | 113 | 9 | what the column can strip safely |

| lever | first moved at step | saved along the path, $/kg |
|---|---:|---:|
| Lactate per glucose, mol/mol | 1 | 57.86 |
| Ammonia held in the tank, mM | 2 | 42.57 |
| Share of the medium cleaned and reused | 3 | 98.68 |
| Ammonia made, mol/kg | 7 | 22.43 |
| Doubling time, h | 8 | 23.74 |
| Medium price, $/L | 19 | 0.49 |
| Lactate held in the tank, mM | 20 | 0.73 |

Never worth a step on this path: Least medium flow, mL/g/day; Runs lost, share a day.

What it says:

1. **Waste first.** The first three levers are the two waste levers and the reuse of medium. At the levels the run held, lactate
   needs 438 L of medium a kilo (10.9 mol a kilo at a 1.4 yield, over 25 mM) and ammonia 346 (0.865 mol over 2.5 mM). Lactate binds,
   so the path lowers the lactate yield first; that leaves ammonia as the limit, so it raises the ammonia level next (the run held
   2.5 mM, a choice, and the model's range for the tolerance is 2 to 8 mM).
2. **Medium reuse is the biggest single saving**, because an acoustic separator has no membrane to pay for per litre filtered.
   This is also the least certain number here: the model's electrodialysis (90% of ammonia and 99% of lactate removed a pass)
   comes from a secondary citation (`mr_ed_nh3`, `mr_ed_lac`: published_partly), and in the low-lactate example, with its filter
   loop, reuse saves little.
3. **Doubling time pays through the plant and the medium.** With the waste levers and reuse at their ends, going from 66 h to 16 h
   takes the case from $37.80 to $12.40 a kilo: the plant's yearly charge falls from $18.8 to $6.4 and the crew from $4.6 to
   $1.8 (output per tank scales with growth rate times density), and the medium from 36 to 9 litres a kilo, because slow cells burn
   more glucose on upkeep for every kilo grown and so make more lactate. On the path it saves less ($24) because it comes after
   other levers.
4. **The least medium flow and lost runs never paid on this path.** The medium price pays only at the end, once the litres are few.
5. **Ammonia made and lactate per glucose are traits.** The run measured them at one cell mass that was assumed, in one run.
   If the cells weigh 1 ng, not 2, the ammonia per kilo doubles (ammonia per cell is what was measured).

## 4. The low-lactate example

**The low-lactate example**: $48.68 a kilo at the start, $15.51 with every lever at its end.

| step | lever moved a quarter further | cost, $/kg | saved | density, g/L | medium, L/kg | what limits |
|---:|---|---:|---:|---:|---:|---|
| 0 | start | 48.68 | | 168 | 39 | what the column can strip safely |
| 1 | Ammonia made, mol/kg (to 25%) | 44.08 | 4.60 | 168 | 34 | what the column can strip safely |
| 2 | Doubling time, h (to 25%) | 40.86 | 3.22 | 158 | 32 | what the column can strip safely |
| 3 | Doubling time, h (to 50%) | 38.89 | 1.97 | 146 | 32 | what the column can strip safely |
| 4 | Doubling time, h (to 75%) | 36.78 | 2.11 | 131 | 32 | what the column can strip safely |
| 5 | Ammonia made, mol/kg (to 50%) | 33.42 | 3.36 | 131 | 28 | what the column can strip safely |
| 6 | Doubling time, h (to 100%) | 29.27 | 4.15 | 84 | 26 | what the column can strip safely |
| 7 | Share of the medium cleaned and reused (to 25%) | 27.83 | 1.44 | 68 | 19 | what the column can strip safely |
| 8 | Share of the medium cleaned and reused (to 50%) | 26.78 | 1.05 | 84 | 14 | what the column can strip safely |
| 9 | Runs lost, share a day (to 25%) | 26.11 | 0.67 | 84 | 14 | what the column can strip safely |
| 10 | Runs lost, share a day (to 50%) | 25.46 | 0.66 | 84 | 14 | what the column can strip safely |
| 11 | Runs lost, share a day (to 75%) | 24.81 | 0.64 | 84 | 14 | what the column can strip safely |
| 12 | Runs lost, share a day (to 100%) | 24.18 | 0.63 | 84 | 14 | what the column can strip safely |
| 13 | Ammonia held in the tank, mM (to 25%) | 23.97 | 0.21 | 84 | 14 | what the column can strip safely |
| 14 | Lactate per glucose, mol/mol (to 25%) | 22.98 | 0.99 | 84 | 13 | what the column can strip safely |
| 15 | Ammonia held in the tank, mM (to 50%) | 21.96 | 1.02 | 84 | 12 | what the column can strip safely |
| 16 | Ammonia held in the tank, mM (to 75%) | 21.87 | 0.08 | 84 | 13 | what the column can strip safely |
| 17 | Lactate per glucose, mol/mol (to 50%) | 21.02 | 0.86 | 113 | 12 | what the column can strip safely |
| 18 | Ammonia made, mol/kg (to 75%) | 19.99 | 1.03 | 113 | 12 | what the column can strip safely |
| 19 | Lactate per glucose, mol/mol (to 75%) | 18.02 | 1.97 | 113 | 10 | what the column can strip safely |
| 20 | Lactate per glucose, mol/mol (to 100%) | 17.26 | 0.76 | 113 | 9 | what the column can strip safely |
| 21 | Ammonia made, mol/kg (to 100%) | 16.59 | 0.67 | 113 | 9 | what the column can strip safely |
| 22 | Lactate held in the tank, mM (to 25%) | 16.13 | 0.46 | 113 | 9 | what the column can strip safely |
| 23 | Lactate held in the tank, mM (to 50%) | 15.75 | 0.38 | 113 | 9 | what the column can strip safely |
| 24 | Lactate held in the tank, mM (to 75%) | 15.71 | 0.04 | 113 | 9 | what the column can strip safely |
| 25 | Ammonia held in the tank, mM (to 100%) | 15.51 | 0.19 | 113 | 9 | what the column can strip safely |

| lever | first moved at step | saved along the path, $/kg |
|---|---:|---:|
| Ammonia made, mol/kg | 1 | 9.66 |
| Doubling time, h | 2 | 11.45 |
| Share of the medium cleaned and reused | 7 | 2.49 |
| Runs lost, share a day | 9 | 2.60 |
| Ammonia held in the tank, mM | 13 | 1.51 |
| Lactate per glucose, mol/mol | 14 | 4.58 |
| Lactate held in the tank, mM | 22 | 0.88 |

Never worth a step on this path: Least medium flow, mL/g/day; Medium price, $/L.

What it says: here the order is different. Waste made and doubling time lead, medium reuse comes after them and saves little
(the filter loop costs per litre filtered, which reuse cannot avoid), and lost runs matter more because the cost is lower. The
low-lactate example is a model point rather than a cell line; the path says which of its traits is worth the most.

## 5. How to use it, and what would settle it

- **For a process developer**: the first quarter steps are the cheap-to-test ones. Lactate made per glucose at a lower glucose
  level (a fed-glucose run), the growth of the cells at 3 to 4 mM of ammonia, and the lactate and ammonia removed from the outflow
  of the acoustic separator are three measurements that decide the top of the path.
- **Cell weight**: a dry and wet mass per cell would remove the largest uncertainty in turning cells per mL into kilos.
- **What not to read into it**: the path is not a forecast, and a lever's end is not a prediction that it can be reached. A
  quarter of a lever's range is a unit of the model's scale, not a unit of effort.
