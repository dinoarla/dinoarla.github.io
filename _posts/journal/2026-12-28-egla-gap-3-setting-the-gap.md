---
title: "Setting the gap: from a manufacturer's manual to a constrained optimisation"
author_id: reza-wahyu-firdaus
date: 2026-12-28 15:00:00 +0700
description: "The 340 mm gap came from voltage-level rules alone. Part 3: how we turned gap selection into an optimisation problem with physical constraints, why we used particle swarm optimisation, and how it converged."
categories: grid-distribution
tags: [particle-swarm-optimization, optimisation, egla, insulation-coordination]
series: egla-gap
part: 3
thumbnail: assets/img/journal/covers/egla-gap-3.jpg
lang: en
---

The air gap is the one dimension of an EGLA that the utility actually chooses. Too small, and the gap may spark over during ordinary switching surges, putting the varistor to work when it should be resting. Too large, and a lightning surge may flash over the insulator string before the gap breaks down, which defeats the purpose of the arrester. In this part I explain how the existing 340 mm was chosen, and how we reformulated the choice.

## How the 340 mm was chosen

The manufacturer's manual derives a permissible gap range from three system-level inputs: a maximum system voltage, a temporary overvoltage factor (1.4 for grounded systems) and a safety factor of 1.2–1.4 [2]. From these it computes a critical flashover voltage V50% of 750 kV, a reduced flashover value of 600 kV, a corona inception gradient of 590.6 kV/m and a minimum power-frequency flashover voltage of 165.1 kV rms. A nominal value is then picked from the permissible range [1].

None of these inputs describes the site. They say nothing about ground flash density, the stroke current distribution from Part 2, or how the tower responds to a surge. The procedure is reasonable, but the gap it produces has **no probabilistic link to the lightning the line actually experiences**.

## The problem, written down

We wrote gap selection as a constrained minimisation [1]:

- **Decision variable:** the gap d, between 250 and 500 mm.
- **Objective:** the expected backflashover rate, BFR(d). This is the annual number of strokes to the line multiplied by the probability that a stroke exceeds the critical current I<sub>BF</sub>(d), the smallest current that pushes the insulator voltage past its volt–time withstand. That probability comes from the corridor model in Part 2.
- **Constraints:**
  - **g₁, no sparkover on switching surges:** the gap's sparkover voltage must exceed 125% of the peak power-frequency phase voltage, 1.25 × 70√2/√3 ≈ **71.4 kV** (IEC 60099-8 [3]).
  - **g₂, insulator safe under the worst stroke:** the voltage across the insulator string at −219 kA must stay below its withstand (IEC 60071-2 [4]).
  - **g₃, physical range:** 250 mm ≤ d ≤ 500 mm, set by the IEC minimum clearance and the crossarm geometry.

There is one detail worth stressing. The voltage that matters for backflashover is the voltage **across the insulator string**, crossarm minus conductor. It is not the arrester's internal residual voltage.

### Constraint g₁ never binds

For the sparkover voltage we used a Peek-type formula for rod–plane gaps, V<sub>SO</sub>(d) = 530·d + 366·√d (kV, with d in metres) [5]. Across the allowed range this gives:

| Gap d | Sparkover V<sub>SO</sub> | Margin over 71.4 kV |
| ----- | ------------------------ | ------------------- |
| 250 mm | 315.5 kV | 4.4× |
| 299.2 mm | 358.8 kV | 5.0× |
| 500 mm | 523.8 kV | 7.3× |

I checked these by hand from the formula, and they match the paper. Equality with 71.4 kV would only occur near **25 mm**, ten times smaller than the physical lower bound. So on this corridor, switching-surge immunity is never what limits the gap. The real question is the lightning side.

## Why particle swarm optimisation

The objective has no closed form. Every candidate gap needs a full electromagnetic transient (EMTP) simulation, described in Part 4, to find I<sub>BF</sub>(d). That rules out gradient methods.

We used **particle swarm optimisation (PSO)** [6]. It moves a population of candidate solutions, the particles, through the search space. Each particle is pulled towards the best point it has found itself and the best point found by the whole swarm. Our settings:

- **30 particles**, up to **100 iterations**;
- inertia weight decreasing linearly from **0.9 to 0.4** [7], and acceleration coefficients c₁ = c₂ = 2.0;
- velocity limited to 25 mm per iteration, with boundary reflection to enforce g₃;
- other constraints handled with a quadratic penalty [8], so infeasible gaps can never become the swarm's best;
- **20 independent runs** with different random seeds, to measure how much the answer depends on chance.

There is a fair objection, and the paper states it openly. With **one variable** in a bounded range, a simple 1 mm sweep needs roughly ten times fewer simulations than the swarm. We kept PSO for two reasons. First, the same formulation carries over unchanged to the real design problem, where gap, arrester placement and footing treatment are chosen together and enumeration stops being feasible. Second, agreement between the swarm and a sweep is an independent check that the constraint handling and the EMTP coupling behave as intended.

## What the swarm did

Across the 20 runs, the swarm converged to

> **d\* = 299.2 ± 2.8 mm**

The spread of the particles collapsed from about **72.7 mm** at the start to **0.305 mm** at the end, a 99.6% reduction. It fell below 1 mm at **iteration ≈ 49**, the same point at which the stagnation criterion triggered.

So the optimiser behaves well and gives the same answer every time. Whether that answer is better than 340 mm in any way that matters is another question, and it needs the transient model. That is Part 4.

## References

- [1] R. W. Firdaus, D. Arla and M. M. Arief, "Particle Swarm Optimization of Air Gap Distance for Externally Gapped Line Arrester (EGLA) on High Isokeraunic 70 kV Transmission Line Based on Field-Measured Lightning Data," in _2026 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2026. [doi:10.1109/ICT-PEP71341.2026.11761588](https://doi.org/10.1109/ICT-PEP71341.2026.11761588)
- [2] JSC Polymer-Apparat, "Externally Gapped Line Arresters PA-LA-L112-132: Technical Manual," St. Petersburg, 2025.
- [3] IEC 60099-8, "Surge Arresters, Part 8: Externally Gapped Line Surge Arresters (EGLA) for AC Systems above 1 kV," 2017.
- [4] IEC 60071-2, "Insulation Co-ordination, Part 2: Application Guidelines," 2023.
- [5] CIGRE Working Group 33.07, "Guidelines for the Evaluation of the Dielectric Strength of External Insulation," CIGRE, Paris, 1992.
- [6] J. Kennedy and R. Eberhart, "Particle swarm optimization," in _Proc. IEEE International Conference on Neural Networks_, Perth, 1995, pp. 1942–1948. [doi:10.1109/ICNN.1995.488968](https://doi.org/10.1109/ICNN.1995.488968)
- [7] Y. Shi and R. C. Eberhart, "A modified particle swarm optimizer," in _Proc. IEEE International Conference on Evolutionary Computation_, Anchorage, 1998, pp. 69–73. [doi:10.1109/ICEC.1998.699146](https://doi.org/10.1109/ICEC.1998.699146)
- [8] T. P. Runarsson and X. Yao, "Stochastic ranking for constrained evolutionary optimization," _IEEE Transactions on Evolutionary Computation_, vol. 4, no. 3, pp. 284–294, 2000. [doi:10.1109/4235.873238](https://doi.org/10.1109/4235.873238)
