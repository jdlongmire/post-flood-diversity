# Ark Loading Screening v0.1 (model claims)

**Package:** PDP-05-001 (Ark Preservation Screening), under PDP-05.
**Generator:** `6-analysis/scripts/ark_screening.py`; generated output at
`6-analysis/results/ark-screening-v0.1.md`. This file interprets the
output. Where the two disagree, the script output governs.

**Status of every number here:** model claim, computed from unvalidated
illustrative inputs registered in the 2026-12-01 work package request.
Conditional feasibility only. Nothing here is engineering feasibility,
and nothing here is historical evidence (charter Rule 1, MC-1).

## Inputs (all unvalidated, all scenario-level)

- Hull 300 x 50 x 30 cubits (BC-2), three decks; 18-inch cubit.
- Enclosure allowance 20 ft3 and 3 ft2 per animal; 2 effective tiers;
  45 percent of volume and of floor allocated to animals.
- Seven-pair fraction p carried as a sensitivity variable
  (0, 0.12, 0.24, 0.5, 1.0). The value 0.24 is illustrative only and is
  not extrapolated across inventories (see `inventory-plan.md`).
- Provisioning illustration: 30,000 animals, 10 kg mean mass, feed at
  2 percent of body mass per day, water at 60 mL per kg per day,
  370 days.

## What the screen shows

1. **The floor constraint binds before the volume constraint.** At the
   registered inputs the hull screen admits 30,375 animals
   (floor-limited) against 34,171 (volume-limited). Aggregate volume is
   not the binding term, which is one reason aggregate volume alone is
   not an engineering feasibility argument.
2. **The seven-pair fraction, not the kind count alone, decides the
   upper scenarios.** At p = 0.24, kind counts up to 6,000 fit the
   screen and 7,000 exceeds it. At p = 0.5, even 4,000 kinds exceeds it.
   At p = 0, all registered scenarios up to 15,000 kinds fit. Any future
   claim about a kind count is therefore incomplete unless it states
   its p and defends it from an inventory, not from convenience.
3. **The DFM candidate range sits inside the screened range.** The
   proposed DFM inputs (CC-2: 4,000-5,000 kinds post-Flood) fit the
   screen at p up to 0.24 and fail at p = 0.5. This is a statement about
   the screen, not about the DFM figures, which remain unreconciled
   with PDP chronology (OP-08) and unadopted.
4. **Provisioning is the larger open term.** At the illustrative herd,
   ordinary physiology requires 2,220 tonnes of feed and 6,660 m3 of
   water over 370 days. An 80 percent reduction on both factors
   (444 tonnes, 1,332 m3) is available only as the AH-001 conditional
   sensitivity case; AH-001 is PROPOSED, has no discriminator at
   present, and may not be used as a silent constant. The
   zero-reduction case stands as the baseline in every report.
5. **Nothing in this screen touches the genetic burden.** Expanded kind
   counts reduce required post-Flood speciation per unit (CC-1), but
   they do not change the four-copy limit at any locus (BC-6), and they
   do not resolve within-lineage or human bottlenecks. Those burdens
   belong to PDP-03 and are tested under the preregistered criteria
   F-C6, not here.

## Failure conditions registered for this screen

- F-C5: if no registered scenario fits capacity and provisioning under
  registered auxiliaries, feasibility would require species-level
  embarkation (ruled out by BC-3) or an unregistered grant, and that
  counts against the programme as specified.
- The screen as run does not trigger F-C5: scenarios fit at low p. The
  honest statement is narrower: fit is conditional on p, on the
  allocation fractions, and on per-animal allowances that no inventory
  has yet justified.

## What this screen does not do

- It does not model storage density, replenishment, payload, buoyancy,
  stability, ventilation, waste handling, staffing, body-size
  distribution, enclosure geometry by taxon, or animal welfare. Those
  are the next modelling round, scoped in `inventory-plan.md`.
- It does not cite Ark Encounter, Woodmorappe, or any published
  capacity estimate. Those figures are gated behind the OP-09 source
  audit.
- It does not resolve kind width. Body-plan, family-level, and
  genus/species-complex partitions remain competing candidates
  (PDP-02); the screen takes kind counts as scenario variables.
- It does not promote the programme. PDP remains at PDP-0.
