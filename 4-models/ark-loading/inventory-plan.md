# Candidate Inventory Plan (PDP-05-001)

**Purpose.** Replace the screening model's flat per-animal allowances
with inventories built from actual taxa, so the next screening round
argues from a manifest instead of from averages. Until an inventory
exists, its kind count is a scenario variable, not a finding.

**Status.** Plan only. No inventory in this file is built yet, and no
number in it is citable as a programme result.

## Build order

1. **Mammalian family baseline.** Start from the PDP-02 frozen baseline
   (Mammal Diversity Database v2.5: 27 orders, 169 families; see
   `registry/KINDS.md`), apply the aquatic and recently extinct scope
   fields, and carry each family as one candidate unit at family-level
   width. Record, per unit: representative juvenile mass range
   (BC-4, A-03a), seven-pair eligibility as stated in the text, torpor
   capability (A-03c, OP-05), and diet class (A-03b).
2. **Other classes.** Birds, reptiles, and amphibians at the same
   fields, using the body-plan candidates in `registry/KINDS.md` as the
   coarse partition and family-level partitions where PDP-02 has them.
   Extinct groups are included as units where the partition requires
   them; an inventory of only living taxa understates the manifest and
   is not acceptable as the programme's inventory.
3. **Narrower resolutions.** Where PDP-02 classifies a genus or
   species-complex partition as a live candidate, carry that partition
   as an alternative manifest so widths can be screened against each
   other. Candidate partitions are not identity claims.
4. **Carriage rule.** Apply the OP-06 rule (aquatic exclusion; insects
   and other groups with fodder only where the core's preserved stock
   is not required for them) explicitly per group, and record where the
   rule is doing work.

## Rules for every inventory

- **The seven-pair fraction p is computed from the manifest** (the
  share of units the text assigns seven pairs), per inventory. It is
  never carried over from another inventory or from the v0.1
  illustrative value.
- **Body-size distribution replaces the flat allowance.** Enclosure
  volume and floor per unit come from the unit's juvenile size class,
  so a manifest of mostly small taxa and a manifest with large taxa
  screen differently, as they should.
- **Every field is tagged** OBS, INF, AUX, or PDP under the charter
  Rule 3 firewall. A field taken from a conventional source is an
  observation or an inference from that source, not a PDP commitment.
- **Feed and water use the manifest's mass distribution**, with feed
  and water reduction factors kept separate, and the zero-reduction
  case always reported (AH-001 discipline).

## Open modelling work the inventory feeds

Storage density and fodder volume; replenishment (rain, stored water);
payload, buoyancy, and stability at manifest mass; ventilation; waste
handling (A-03e); staffing and care labour; enclosure geometry by
taxon; welfare constraints. Each becomes a screening term only when it
has stated inputs; none is folded in silently.

## Gates

- No external capacity estimate (Ark Encounter, Woodmorappe, or any
  other) is cited in an inventory or a screening round until OP-09
  closes.
- No inventory result changes the founder population or the chronology.
  If an inventory appears to require either, that is a programme
  revision question for the owner under charter Rule 2, surfaced
  explicitly, never absorbed.
- Inventories are versioned; the screening script records which
  inventory version produced a result.
