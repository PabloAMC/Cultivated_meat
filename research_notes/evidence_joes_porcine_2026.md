# Zhao, Zhou et al. 2026 (Research Square preprint): porcine cells in serum-free suspension, 2,000 L semi-continuous run

Research date: 2026-12-30. Evidence pass only; no input changed.

Paper: Li H., Zhu H., Wu Z. et al., "Spontaneously immortalized porcine cells support scalable cultured pork production in
serum-free suspension", Research Square preprint, posted 2026-11-04, doi:10.21203/rs.3.rs-11402436/v1 (CC BY 4.0).
Read in full (main text, figures 5 and 6, Supplementary Tables 1-4; the extended-data document was not opened).
Strength: **a preprint, not peer reviewed; nine of the authors work for the company that owns the cell line and the medium
(declared).** The 50 L runs are three runs per mode with raw daily data. The 2,000 L run is one run with a summary table only.
The medium (DP19421812 and CD02C-based media) is not named by composition, and its price is $9.41 a litre.

## What the paper measured

| item | value | where |
|---|---|---|
| Doubling time after adaptation | 18-26 h; seed train from 3 L to 200 L, mean 20.7 ± 3.9 h | text, Fig. 1c, Extended Data Fig. 8 |
| 50 L fed-batch (3 runs) | peak 9.8-11.3 million cells/mL on day 5-7; 935 g wet; 33.85 L medium; dry medium / wet biomass 0.96 | text, Fig. 5, Supp. Table 3 |
| 12.5 L perfusion in a rocking bag with a cell-retention membrane (3 runs) | 5.1-6.0 x 10^7 cells/mL on day 12 at 2 vessel volumes a day; 1,028 g wet; 256 L medium; ratio 3.54 | same |
| 50 L semi-continuous (3 runs) | ten daily harvests at about 6 x 10^6 cells/mL, half the tank each time; 6,585 g wet; 287 L medium; ratio 0.77 | same |
| 2,000 L semi-continuous | maximum 14.2 x 10^6 cells/mL; harvests on days 18, 20, 22; 2,925 L medium (61.02 kg dry); **97.18 kg wet**; "estimation of dry biomass 12.57 ± 0.88 kg"; ratio 0.63; yield 3.32% w/v | Fig. 6c |
| Composition | protein 59.6 and fat 10.2 g per 100 g dry | Fig. 6e |
| Cost of goods, 2,000 L (from the percentages in Fig. 6f) | about $632 a kilo: nutrients 45% ($283.23 at $9.41 a litre), single-use consumables 45%, utilities 5%, labour 5% | text, Fig. 6f |
| "Large-scale" scenario | medium at $0.63 a litre (taken from Pasitka 2024), same litres a kilo: $18.96 a kilo for medium; the figure implies about $29 in all, **with no plant charge** | text, Fig. 6f |

## Derived from the raw 50 L data (Supp. Table 3; my arithmetic, reproducible)

1. **Cell size and mass.** Cells counted at 19.7 µm mean diameter in the semi-continuous runs (4.0 pL, 4.2 ng at 1.036 g/mL)
   and 17.5 µm in perfusion (2.8 pL, 2.9 ng). Harvested cells in the semi-continuous runs: feed volume x pre-harvest density
   gives 1.58 and 1.67 x 10^12 cells (runs 1 and 2) for the 6,585 g, about **4 ng a cell**, which agrees with the diameter.
   Both routes put the pellet at about the cell's own volume. This is above the model's 3 ng bound (`cr_mass_measured_max_pg`)
   and its 2 ng central (`sc_mass_selected_pg`, range 1-3 ng). The diameter comes from an automated counter (about 1 µm
   resolution), and the pellet is centrifuged and washed, so interstitial water is in it. Not weighed per cell.
2. **Density in perfusion.** 5-6 x 10^7 cells/mL at 2.8 pL is a volume fraction of 14-17%, or about **150-170 g/L** of cells,
   in a 12.5 L rocking bag. The low-lactate example holds 168 g/L in a 20 m³ tank. The model's `vm_x_meat_shown` is 27 g/L
   (range 27-68). The bag is not a stirred 20 m³ tank, so this does not show 168 g/L at scale.
   At 2,000 L the maximum was 14.2 x 10^6 cells/mL, or about 40-60 g/L at 2.8-4 ng.
   That is above 27 g/L in a vessel of 1 m³ or more.
3. **Glucose.** Mass balance over each day's growth in runs 1 and 2: 3.15 and 3.73 mol of glucose per 10^12 cells, about
   0.8-0.9 mol a kilo at 4 ng. The model's `sc_glc_measured` is 0.84 mol/kg (range 0.67-3.6), so this agrees.
4. **Lactate.** Net lactate over the same days: 0.012 and -0.036 mol per mol of glucose, i.e. about zero. Lactate stayed
   0.2-1.7 mM in the semi-continuous runs and under 1.5 g/L even at the end of the perfusion, where glucose had run out.
   The model's range for the low-lactate example is 0.39-0.6 mol/mol, and its engineered value 0.279 (0.06-0.28).
   The measurement is noisy (a difference of two readings of 0.2-1.7 mM). The medium is rich in glutamate.
5. **Ammonia tolerance.** In the three fed-batch runs the ammonium rose to 6-6.7 mM on day 5 while density still rose
   (run 3: 6.4 to 11.3 x 10^6 cells/mL from day 4 to 5, a doubling time of about 20 h), and reached 7.7-11.4 mM on day 7
   with viability 89-94% (86% on day 6 in run 1). The paper says run 1 declined as ammonium built up. So growth was not
   visibly cut at 6-7 mM for this line, with osmolality normal (292-332 mOsm/kg). The model's central tolerance is 4 mM
   (range 2-8): this sits in the upper half. One line, a few days, serum-free.
6. **Ammonia yield.** Cannot be derived from the semi-continuous data: the ammonium in the culture barely differs
   from the fresh medium's (about 1-2 mM), so the net production is inside the noise. In fed-batch the rise of about 9 mM in
   30 L over 0.94 kg gives roughly 0.3 mol a kilo (upper bound: the feed carries ammonium and glutamine). Not a measurement
   of the yield at density in perfusion.

## What the paper's headline numbers mean in the model's unit

The paper's medium use is 2,925 L / 97.18 kg = **30.1 L a kilo**, and its ratio 0.63 kg of dry medium a kilo. The model's
`media_intensity` is 30.5 L/kg, so the two look equal. **They are equal only if the paper's "wet biomass" is cells at about
70% water, as the model's kilo is.** The paper's own dry-biomass estimate says it is not: 12.57 kg dry in 97.18 kg wet is
12.9% dry, which would make the kilo of the model's unit 12.57 / 0.30 = 41.9 kg and the medium use **about 70 L a kilo**
(1.46 kg dry medium; $657 a kilo of medium at $9.41, $44 at $0.63, $14 at the model's $0.2).
But the counts above say the pellet is almost all cells, and cells are normally 20-30% dry. The two cannot both hold.
The method for the dry estimate is not stated. **The model-unit medium use is therefore 30-70 L a kilo; this note does not
choose.** The model's own medium use at the reference points is 38.8 L/kg (low-lactate example) and 108 L/kg (published cells).

## What it would do to the model (computed, nothing applied)

`scenarios.explore_kwargs` of the low-lactate example ($48.68 a kilo, limit: what the column can strip), one trait at a time:

| change | cost, $ a kilo |
|---|---:|
| ammonia tolerance 6 mM (8 gives the same: another limit binds) | 43.96 |
| doubling time 21 h, not 36 h | 42.48 |
| cell mass 3 ng, not 2 ng | 47.94 |
| lactate yield 0.05 mol/mol | 48.68 (no change) |
| ammonia 6 mM, doubling 21 h, lactate 0.05 | 30.16 |
| the same with 3 ng | 29.86 |

These are sensitivities, not scenarios. They take a single company's line at face value, at the paper's medium
($9.41 a litre), where growth may be faster than in the $0.20 a litre medium the example assumes.

## Judgement on use

- **Not applied.** One preprint by the company, one 2,000 L run, a unit ambiguity of a factor 2.3 in medium use, and derived
  values (cell mass, density, yields) that the authors do not state.
- **Where it is strong:** a measured 20.7 h doubling over a seed train up to 200 L in serum-free suspension (the model's
  best published value is 20 h from a snippet, `cr_td_select_meat`), and a clean, raw-data case that perfusion to
  5-6 x 10^7 cells/mL of 17.5 µm cells works at 12.5 L.
- **Where it is weak for the model:** the density is in a rocking bag, the medium is $9.41 a litre, the 2,000 L run has no
  plant cost, no capital and no utilities beyond a percentage bar, and the extended data and the medium composition are not
  public. The "$18.96 a kilo" and "$9.48 a kilo" figures in the discussion are medium only, at a price taken from another study.
- **Dates:** the 50 L data are from 2024-10 to 2025-11, so the 2,000 L run is not a new measurement of the 50 L process.

## Candidate input changes, if a second source agrees

1. `sc_nh3_limit` (4, range 2-8): median up to 5-6, from item 5, if another meat line shows growth at 6 mM.
2. `sc_td_central` (36 h, range 26-43) and `sc_td_fast` (30 h): the 21 h is serum-free, rich-medium; wait for a run in a
   medium near $0.2 a litre.
3. `sc_mass_selected_pg` (2,000, range 1,000-3,000) and `cr_mass_measured_max_pg` (3,000): the 2.9-4.2 ng of item 1 would
   exceed the bound. Needs a weighed, counted measurement, not a pellet.
4. `vm_x_meat_shown` (27 g/L, a vessel of 1 m³ or more): the 2,000 L maximum of 14.2 x 10^6 cells/mL suggests 40-60 g/L.
   It moves the page's caps and `downside.py`, so it needs the full test run.
5. The measurement that would settle the unit: dry mass and cell count per gram of washed pellet from this line.

Open follow-up for the authors: the dry-biomass method, the cell count of the 2,000 L harvests, the medium composition, the
ammonium and lactate curves of the 2,000 L run (Extended Data Fig. 8c), and the working volume of the semi-continuous
50 L runs (the sheets give 51 L culture volume; the harvest was about half the tank a day).
