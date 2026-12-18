# GFI APAC's report on continuous bioprocessing (December 2026), against this model

Source: Ryall, J. and Ravikumar, M. (2026). *Continuous bioprocessing for cultivated meat: when it makes sense, what it takes,
and where the gains are.* Good Food Institute Asia Pacific, Singapore. doi:10.62468/WUZA4274. Read in full (PDF dated
14 December 2026), with its "medium and output calculator"
(https://gfi-apac.org/continuous-bioprocessing-for-cultivated-meat/). The report draws on interviews with producers and
equipment suppliers and on the published literature. It is grey literature, not peer reviewed.

## What the calculator does

It covers processes without cell retention (draw-and-fill and continuous harvest) and gives four outputs: the density, the
litres discharged per kilo, the vessel's yearly output and the medium cost per kilo. It leaves out capital, labour,
downstream processing and losses. Its own page calls it an educational tool, not a cost model.

## Where it agrees with this model

- **Medium per kilo.** The least liquid discharged per kilo is the waste made per kilo divided by the level tolerated
  (its Equation in Box 2 and Appendix D). The operating mode cannot lower it; only less waste, more tolerance or removing waste
  some other way can. This model sets the litres the same way (`floor_physics.explore`, `medium_terms`).
- **Draw-and-fill output.** Its productivity relative to continuous harvest, 87% at a 25% draw and 54% at 75%, is
  f / ln(1 / (1 - f)), the formula in `floor_physics.output_per_m3` and `explore` for fill-and-draw.
- **Pasitka 2024's kilo.** It works out about 10 ng per reported cell (1,733 g over 173 x 10^9 cells) and calls this "an
  experimental reporting conversion, not a measured intrinsic viable-cell mass". This model stopped using Pasitka as its anchor
  for the same reason (CHANGELOG.md, 2026-11-14).
- **The scale of retention devices.** ATF systems specified for vessels up to 5,000 L; inclined settlers at 3,000 L in CHO
  production; acoustic separators rated for medium withdrawal up to 1,000 L a day (its section 2, table of components). These
  agree with `vm_perf_max_m3` (4 m³) and `rt_acoustic_cap` (1 m³ a day per unit).
- **Where continuous culture saves money.** Its second key finding is that the main potential gain is capital efficiency. In
  this model perfusion is cheaper than fed-batch at every tank size up to 100 m³, like for like
  (CHANGELOG.md, 2026-11-21).

## What it adds

1. **Cells that change over long campaigns** (its section 7.2). An unmodelled risk; added to TODO.md. Its one industrial
   example is Quorn's mycoprotein, a filamentous fungus, whose campaigns of about 1,000 hours were limited in part by
   highly branched mutants. That is an analogy, not a measurement on animal cells.
2. **Space-time yield** (its section 4): biomass harvested per litre of working volume per day of a campaign, before downstream
   recovery. This model now reports `metrics["sty"]`: kg of wet cells harvested per m³ of working volume per calendar day
   (`scenarios.measures_table`, RESULTS.md). On the report's basis (campaign days only, before harvest losses) the model's
   figures are 1.2 to 1.4 times higher.
3. **A perfused seed tank (N-1).** In one CHO process, perfusing the 3,000 L N-1 vessel raised the seeding density and cut
   production time by about 20% (its section 2.3). It would shorten batch cycles a little; not added.
4. **Waste levels in Pasitka's run.** From the reported totals and about 110 L of medium, it infers average outlet levels of
   about 2.1 mM ammonium and 13.2 mM lactate, against the study's targets of 3 and 30 mM. These are operating levels, not
   tolerances. They agree with `research_notes/ammonia_tolerance_and_filter_life.md` (meat-cell processes hold 2-3 mM) and do
   not move `sc_nh3_limit` (4 mM) or `sc_lac_limit` (35 mM).
