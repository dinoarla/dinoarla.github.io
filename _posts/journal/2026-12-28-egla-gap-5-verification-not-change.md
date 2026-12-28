---
title: "Verification, not change: what the EGLA study does and does not show"
author_id: reza-wahyu-firdaus
date: 2026-12-28 16:00:00 +0700
description: "The optimiser found 299.2 mm, but the installed 340 mm performs the same within model resolution. Part 5: why we claim no reduction in backflashover rate, why the result is still useful, and what comes next."
categories: grid-distribution
tags: [egla, lightning, research-methods, transmission-line, asset-management]
series: egla-gap
part: 5
thumbnail: assets/img/journal/covers/egla-gap-5.jpg
lang: en
---

There is a version of this study that would have been easy to write up. The optimiser returns 299.2 mm, the installed gap is 340 mm, so you recommend moving the electrode about 40 mm closer and claim a lower backflashover rate. We did not write it that way, and in this last part I explain why.

## Why we claim no reduction

Part 4 showed that, at both gaps and under both stroke sizes, the gap breaks down, the varistor conducts and the insulator stays near 209 kV against a 610 kV withstand. **No backflashover occurs at any recorded stroke magnitude, at either gap.**

That has a direct consequence for the objective from Part 3. The backflashover rate depends on the probability that a stroke exceeds the critical current I<sub>BF</sub>(d). If even the largest stroke seen in six years does not reach that current at either gap, the model cannot resolve a difference in that probability between them. Any number we put on "BFR reduction" would come from extrapolation, not from the data or the simulation.

The direct differences between the gaps are also tiny: **0.06%** in peak insulator voltage and **0.02–0.04 μs** in breakdown time, which is two to four simulation steps. Both are at the resolution of the model [1]. Calling that an improvement would be overclaiming.

So the published conclusion is:

> **Verification rather than change.** The installed 340 mm configuration is feasible, keeps a **2.91× margin** under the worst recorded stroke, and sits inside a broad admissible region rather than at a fragile point chosen by a voltage-only procedure [1].

## Why that is still a useful result

For the people who maintain this line, this is not a negative finding.

- **A number now has a basis.** Before, 340 mm was a manufacturer's nominal value with no link to local lightning. Now there is a traceable argument, from measured strokes through a physics-based transient model, that it protects the insulator across the entire observed current range, not only at typical magnitudes.
- **The design is not on a knife edge.** Both gaps we tested, 340 mm and 299.2 mm, meet every constraint with comfortable and almost identical margins. A few millimetres of installation tolerance are therefore not a concern for insulation coordination.
- **The method transfers; the number does not.** Another corridor will have a different stroke distribution, tower, footing and span layout. What carries over is the chain: local LLS data, then a site-specific current model, then constrained optimisation with EMTP in the loop. That is the part worth reusing.

## The limits, stated plainly

The paper lists three, and I agree with all of them [1]:

1. **BFR is formulated but not quantified**, for the reason above.
2. **There is no field validation yet.** The corridor has had EGLAs only since 2023. To separate the arrester's effect from year-to-year changes in lightning activity we need a longer outage record than exists today.
3. **Parameter uncertainty is not propagated.** The log-normal spread σ is taken from CIGRE rather than estimated, because the lightning data came as annual summaries (Part 2) [4]. The conical tower model also carries ±5–10% uncertainty.

## What comes next

These limits also point to the next steps:

- **An EMTP model with measured tower footing resistance** and a full multi-span line, so that the backflashover rate becomes computable rather than just bounded.
- **The varistor's energy duty** as a physical lower bound on the gap. A smaller gap sparks over more often, and every operation adds energy to the varistor.
- **Individual stroke records** from the lightning location system, so the current distribution can be fitted directly with proper confidence intervals.
- **Several variables at once:** gap, which towers get arresters [2], and where footing treatment pays off [3]. In that problem enumeration really stops being feasible, and the swarm formulation from Part 3 does useful work.

If you run lines through high-lightning terrain and have outage records before and after arrester installation, I would be glad to compare notes. That is the kind of data that would turn verification into measurement.

## References

- [1] R. W. Firdaus, D. Arla and M. M. Arief, "Particle Swarm Optimization of Air Gap Distance for Externally Gapped Line Arrester (EGLA) on High Isokeraunic 70 kV Transmission Line Based on Field-Measured Lightning Data," in _2026 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2026. [doi:10.1109/ICT-PEP71341.2026.11761588](https://doi.org/10.1109/ICT-PEP71341.2026.11761588)
- [2] M. Khodsuz and M. Mirzaie, "Externally gapped line arresters placement effect on transmission line lightning performance including the frequency response of the grounding system," _IET Generation, Transmission & Distribution_, vol. 17, no. 20, pp. 4543–4557, 2023. [doi:10.1049/gtd2.13009](https://doi.org/10.1049/gtd2.13009)
- [3] P. M. De Oliveira-De Jesus, J. C. Amaya, A. L. Acevedo and A. J. Urdaneta, "Optimization of overhead transmission lines insulation and grounding costs with respect to backflashover rate," _Electrical Engineering_, vol. 103, pp. 1711–1723, 2021. [doi:10.1007/s00202-020-01180-7](https://doi.org/10.1007/s00202-020-01180-7)
- [4] CIGRE Working Group C4.407, "Lightning Parameters for Engineering Applications," CIGRE Technical Brochure 549, Paris, 2013.
