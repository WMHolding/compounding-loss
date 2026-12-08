# Pre-registration

**Draft of 2026-12-08. Nothing has been run.** This file will be frozen and tagged `prereg` before the main runs. Later changes will be listed at the end with their dates.

## Claim under test

arXiv 2607.08032 predicts that end-task error grows faster than linearly with the number of irreversible compactions. Error cannot exceed 100%, so a constant chance of loss per pass already gives a concave curve. We therefore test for a rising chance of loss per pass (the hazard).

## Arms

- **A, closed.** A note of 20 details is rewritten 12 times, with filler that contains no facts.
- **B, streaming.** A full store receives four new details per pass for 12 passes.
- **C, young store.** The same new details enter a freshly written store of equal size.
- **D, reversible.** A verbatim archive with retrieval, as a control.

## Metrics

Survival of each detail is scored by rule, with no judge model. The primary quantity is the Weibull shape k in arm A, where k above 1 is a rising hazard. The second is the slope of first-pass loss on store age in arm B, relative to arm C.

## Models and sample

Qwen3-1.7B as the main model and Qwen3-4B as a replication, both run locally. Arm A uses 20 stores at two pressure levels, and arm B uses 20 stores.

## Analysis

Discrete-time survival with a complementary log-log link. Intervals are 95% and resample whole stores with a fixed seed. A power simulation will set the equivalence margin before this file is frozen.

## What would count against the prediction

k at or below 1 in arm A together with a store-age slope inside the equivalence margin in arm B.

## Pilot gate

Loss per pass must lie between 3% and 25%. If no memory cap achieves this, the study stops and reports that. Pilot stores are not reused.

## Evidence seen before the design was fixed

We reanalysed public CompactBench results while reviewing the literature. No method there showed a rising hazard. That reanalysis is exploratory and is described in docs/literature.md.
