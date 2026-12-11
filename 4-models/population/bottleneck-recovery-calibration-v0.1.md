# Conditional bottleneck recovery calibration v0.1

Parent PDP-03-002. Inputs O-05 through O-09. This is a model specification, not a fitted model.

Separate endpoints: (1) demographic persistence and growth; (2) genetic fitness and retained variation; (3) diversification and reproductive isolation. No endpoint implies the next.

## Scenario baseline

For positive census endpoints of the same unit, descriptive annual compound growth g = (N_t/N_0)^(1/t)-1. The kestrel counts in O-06 are not directly commensurate. Do not fit an intrinsic rate from them; releases, age structure and detection are confounders.

For a scenario-only founder pair and constant annual net growth of 3%, N(t)=2(1.03)^t. This is a deterministic arithmetic envelope, not a forecast. Incorporate carrying capacity, age at maturity, sex ratio, stochastic birth/death, environmental covariance, density dependence and dispersal before estimating persistence.

## Genetic constraints

BC-6 remains binding: a diploid founder pair supplies at most four autosomal copies per locus. Track actual alleles and haplotypes, recessive load, inbreeding, drift, mutation and recombination separately. HC-3 is a stipulated starting condition, not a measured ancient genome. Do not presume low load or purging from modern recovery alone. For sensitivity, vary initial load and relatedness, including adverse cases. No immigration unless modeled and independently justified.

## Validation contract

Extract annual census and breeding histories with units, uncertainty, intervention timing, actual pedigree contributions and generation lengths. Freeze training and holdout cohorts before fitting. Compare no-intervention and intervention-aware variants. Report extinction probability only under explicit parameter distributions; include unsuccessful cases and missingness. Test predictions against independent trajectories and report calibration error and uncertainty. Apply parameters to PDP only within justified ranges. Never infer universal viability, historical occurrence, or kind-wide diversification from single-species recovery.
