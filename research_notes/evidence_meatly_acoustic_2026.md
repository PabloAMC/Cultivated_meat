# Chicken cells in protein-free medium with acoustic perfusion (Meatly preprint, 2026)

Lopes M, Cruz HJ. *High-Density Avian Cell Cultivation in a Chemically-Defined Protein-Free Medium Using Acoustic Wave Perfusion
for Cultivated Meat Production.* Research Square preprint rs-11732439 v1, posted 27 November 2026,
doi:10.21203/rs.3.rs-11732439/v1. Read in full on 2026-12-14, text and figures. Not peer reviewed. Both authors are at Meatly
(Good Dog Food Ltd), which funded it. One bioreactor run.

## 1. What it did

- Cells: spontaneously immortalised chicken embryonic fibroblasts, DF-1 (ATCC CRL-12203), adapted to suspension, no carriers.
- Medium: Meatly's own chemically defined, protein-free medium: no serum, albumin, transferrin, insulin, growth factors or
  hydrolysates. £0.22 a litre. The formulation is not disclosed. The paper says it supports the line for over 140 doublings
  (data not shown).
- Vessel: 3 L glass stirred tank, 1 L working volume, 39 °C, pH 7.1, dissolved oxygen 40% of air saturation, 150 rpm.
- Cell retention: Getinge Applikon BioSep "Medium" acoustic separator on the head plate. No membrane.
- Perfusion: started on day 1 at 2 x 10^6 cells/mL. 1 vessel volume a day (VVD), then 2, 4, back to 2 (cells leaked at 4 VVD
  while the culture was thin), 4, then 8 VVD from day 11 to day 18 (Fig. 1b).

## 2. What it reports

| quantity | value | where |
|---|---|---|
| Peak density | 66.3 x 10^6 cells/mL, day 18 | text, Fig. 1a |
| Biomass | "about 200 g/L", at an assumed 3 ng a cell | text |
| Peak daily productivity | 37.1 g/L/day on day 15, at 3 ng a cell | text, Fig. 3a |
| Mean productivity since perfusion began | 11.3 g/L/day on day 18; 192 g/L in all | text, Fig. 3b |
| Cells lost through the separator | about 3 x 10^4 cells/mL in the outflow; more at 4 VVD on a thin culture | text, Fig. 1c |
| Lactate held | under 25 mmol/L (10-21 in Fig. 2a) | text |
| Ammonia held | under 2.5 mmol/L (0.9-2.2 in Fig. 2b) | text |
| Glucose, glutamine held | 2-10 and 1-3.5 mmol/L | text |
| Lactate per glucose (Y lac/glc), daily | 0.9 to 1.9; most days 1.1 to 1.5 | Fig. 2c |
| Glucose and lactate per cell per day | about 5 and 6 µmol/10^6 cells, falling to 1.7 and 2.8 by day 18 | Fig. 2d |
| Glutamine and ammonia per cell per day | about 0.5-1.1, falling to 0.2 µmol/10^6 cells | Fig. 2e |
| Separator heat | at 5 W the chamber reached up to 60 °C; an air cooler was added | text |
| Proposed harvest | bleed 30% a day at 28-40 x 10^6 cells/mL | text |

## 3. Our conversions (digitised from Figs. 1a, 2a, 2d, 2e by eye, about ±5%)

The rates per cell per day are divided by the growth rate of each day to give what a cell grown costs. This is what sets the
cost per kilo. Days 10 to 18:

| days | doubling, h | glucose | lactate | ammonia (pmol per cell grown) | litres per 10^9 cells grown |
|---|---:|---:|---:|---:|---:|
| 10-11 | 62 | 17.9 | 27.3 | 2.37 | 2.96 |
| 11-12 | 63 | 18.4 | 26.0 | 2.16 | 2.29 |
| 12-13 | 43 | 12.9 | 15.4 | 1.24 | 1.14 |
| 13-14 | 63 | 17.2 | 23.8 | 1.56 | 1.21 |
| 14-15 | 48 | 9.3 | 15.3 | 0.97 | 0.68 |
| 15-16 | 86 | 12.7 | 19.4 | 1.76 | 0.93 |
| 16-17 | 90 | 13.5 | 15.6 | 1.70 | 0.80 |
| 17-18 | 143 | 17.6 | 23.6 | 1.93 | 1.10 |
| median | | 15.4 | 21.5 | 1.73 | |

Over days 11-18 the run used 56 L of medium per litre of culture and grew 54.8 x 10^9 cells per litre: 1.02 L per 10^9 cells.

- **The cost per cell grown did not fall.** The paper reads the falling rates per cell per day as better efficiency. Per cell
  grown, glucose and lactate are about the same on days 17-18 as on days 10-11. The rates fell because growth slowed.
- **Per kilo, everything depends on the weight of a cell, which the run did not measure.**

| cell weight | density on day 18 | medium, L/kg (days 11-18) | medium, L/kg (best day, 14-15) | glucose, mol/kg | lactate | ammonia |
|---|---:|---:|---:|---:|---:|---:|
| 1.0 ng (DF-1, a Tufts 2025 report, not verified) | 66 g/L | 1,020 | 680 | 15 | 21 | 1.7 |
| 2.0 ng (the model's `sc_mass_selected_pg`) | 133 g/L | 510 | 340 | 7.7 | 11 | 0.87 |
| 3.0 ng (the preprint's assumption) | 199 g/L | 340 | 230 | 5.1 | 7.2 | 0.58 |

The medium alone at £0.22 a litre (about $0.29) is about $100 to $300 a kilo of cells over days 11-18, and $65 to $200 on the
best day. The authors say the next step is to cut the vessel volumes a day.

## 4. Against the model

`floor_physics.backtest()` now has three rows for this run (on the page under "the back-test against reported runs"):

1. **Density claimed**: 200 g/L at 3 ng a cell against 66 g/L at 1 ng. The run did not weigh its cells. The preprint's 3 ng is
   "an internal estimate", supported by a growth simulation (Hauser et al. 2024) that also assumed it. The 1 ng is a Tufts 2025
   report for the same line that I could not verify. Neither is a measurement the model can rely on. As with Pasitka's 3.3 ng,
   the 3 ng is not used. The model's 2 ng gives 133 g/L, and the row's model column uses 1 ng, the low end of the range.
2. **Glucose per cell grown**: measured 15.4 pmol; the model's cell balance (`glucose_balance`) at 2 ng, the run's 66 h
   doubling, its ammonia and lactate yield gives 15.6. At 1 ng
   the balance gives half the measured glucose. So either these cells weigh about 2 ng or more in this medium, or they burn
   more glucose than the balance says.
3. **Medium per cell grown**: measured 1.02 L per 10^9 cells; the model's mass balance (the lactate made over the 17.5 mmol/L
   the run held) gives 1.25. In this run lactate, not ammonia, set the medium.

## 5. What it changes, and what it does not

- **Inputs moved: none.**
- `sc_lac_measured` (published cells' lactate per glucose, 1.05, range 0.8-1.4): this run's 1.4 overall is at the top of the
  range. The published-cells step takes the best value published, which stays Pasitka's 1.05.
- `sc_nh3_ordinary` (0.7 mol/kg, range 0.09-0.95): this run gives 0.87 at 2 ng, inside the range; 1.7 at 1 ng, above it.
- `sc_nh3_limit` (4 mmol/L) and `sc_lac_limit` (35 mmol/L): the run held 2.5 and 25. These are operating choices, not measured
  tolerances. They agree with the evidence note's "meat-cell processes hold 2-3" of ammonia.
- Doubling: 43 h at best, 66 h on average. Slower than the best published chicken figure (20 h, Pasitka 2023); no change.
- Growth factors: a second source, after Believer's FDA memo, that chicken fibroblasts grow for many doublings with none.
  This supports the settings that charge no growth factors on top of a complete medium.
- Medium price: £0.22 a litre was already in the repository from Meatly's 2025 press release (`full_review_2026-11-19.md`).
- Acoustic retention (`retention.py`, `rt_acoustic_cap`): the device held 66 x 10^6 cells/mL at 8 L a day. At 1.0 ng that
  is a volume fraction of 0.064, inside `rt_settle_phi_max` (0.12), so the limit does not move. The heat report (60 °C at 5 W in a
  1 L system) supports the note that larger units are hard. The largest unit sold still passes 1,000 L a day: a 20 m³ tank at
  8 VVD would need about 160 of them.
- Productivity: "742 kg a day from a 20,000 L tank" is the 3 ng figure (unmeasured) times 20,000 L. At 1 ng it is about 250 kg, at 2 ng about 490 kg.

## 6. Limits of the source

One run; no replicates. Cell weight assumed. Medium recipe secret. Rates read from figures. Company authors and funding.
