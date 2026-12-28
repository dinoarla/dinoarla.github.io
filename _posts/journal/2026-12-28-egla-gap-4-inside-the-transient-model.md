---
title: "Inside the transient model: the first microsecond of a −219 kA strike"
author_id: reza-wahyu-firdaus
date: 2026-12-28 15:30:00 +0700
description: "An 819 kV surge arrives at the tower; the insulator sees about 210 kV. Part 4: how the EMTP model of the EGLA is built, and what it shows at the installed and the optimised gap."
categories: grid-distribution
tags: [emtp, lightning, egla, transients, leader-progression-model]
series: egla-gap
part: 4
thumbnail: assets/img/journal/covers/egla-gap-4.jpg
lang: en
---

A lightning surge on a transmission tower develops in microseconds. You cannot measure it on every candidate design, so you simulate it. In this part I describe the Electromagnetic Transients Program (EMTP) model we built for the Parakan–Kadipaten EGLA, and what it shows under the strongest stroke ever recorded on the corridor.

## Five sub-models

The model couples five parts, solved together at a time step of **0.01 μs**. That is fine enough to resolve current steepness of 30 kA/μs, the kind seen in the field data [1].

{% include figure.liquid path="assets/img/journal/egla/emtp-circuit.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The EGLA circuit in EMTP: the air gap (AG) modelled with the CIGRE leader progression model at d = 0.34 m, the ZnO series varistor unit, and the lightning source injecting −219 kA (839.48 kV). Figure from [1], © IEEE." %}

1. **The stroke.** A CIGRE concave current source, more realistic for a return stroke than the classic double-exponential [2]. Worst case: **−219 kA**, the largest negative stroke on the corridor (tower T.15-A, 2023), with a 3 μs front and a maximum steepness of 90 kA/μs.
2. **The air gap.** The **CIGRE leader progression model** [3], [4]. It does not simply switch on at a fixed voltage. It follows the physics of breakdown: corona inception, a leader channel growing across the gap at a speed that depends on the applied voltage, then the final jump. When the leader bridges the gap, breakdown occurs and the gap conducts.
3. **The varistor.** A zinc-oxide element with a strongly non-linear current–voltage curve (reference voltage 72 kV rms). It draws practically nothing at operating voltage and conducts heavily under an impulse [5].
4. **The tower.** A 27.35 m tower represented with the Sargent–Darveniza surge impedance [6], and a footing resistance that falls as the soil ionises at high current [7].
5. **The line.** Four frequency-dependent J. Marti line segments, so reflections from neighbouring spans are included [8].

Several simplifications are conservative and standard for this kind of study. Corona attenuation on the line is ignored, a single-phase equivalent is used, and the conical tower approximation carries about ±5–10% uncertainty. They affect the absolute numbers somewhat, but much less the comparison between two gaps, which is what the study is about [1].

## What happens at −219 kA

{% include figure.liquid path="assets/img/journal/egla/scopeview.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="EMTP traces at the installed 340 mm gap under the −219 kA stroke. Top: voltage at the measurement node m2 (−209.6 kV at 11.99 μs). Below: the source current, the applied surge (−816.2 kV) and the voltage drop across the varistor branch (−606.5 kV). Figure from [1], © IEEE." %}

The sequence takes little more than a microsecond:

1. The surge hits the tower and the voltage across the gap rises steeply.
2. The leader crosses the gap. Breakdown occurs about **1.17–1.21 μs** after the surge starts, depending on the gap and the stroke.
3. The varistor conducts and takes up most of the surge voltage.
4. The voltage left across the insulator string is held at about **209 kV**.

We ran this at both gaps and at two stroke sizes: the −219 kA worst case and a typical-magnitude stroke of −15.23 kA [1]:

| Gap | Stroke | Breakdown time | Surge | Across insulator |
| --- | ------ | -------------- | ----- | ---------------- |
| 340 mm (installed) | −219 kA | 1.190 μs | 817.2 kV | 209.69 kV |
| 340 mm (installed) | −15.23 kA | 1.210 μs | 797.4 kV | 208.47 kV |
| 299.2 mm (optimised) | −219 kA | 1.167 μs | 819.3 kV | 209.82 kV |
| 299.2 mm (optimised) | −15.23 kA | 1.170 μs | 802.1 kV | 208.76 kV |

{% include figure.liquid path="assets/img/journal/egla/voltage-margin.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Peak voltages for the worst recorded stroke at the optimised gap: the surge reaching the tower, the insulator's 610 kV withstand, and the voltage the insulator actually sees with the EGLA in place. Redrawn from Tables V and VI of [1]." %}

Three things stand out.

- **In all four cases the gap breaks down fully** and hands the surge to the varistor. This is also a check that the leader progression model is implemented correctly.
- **The insulator voltage drops by almost a factor of four**, from about 800 kV to about 210 kV. Against the 610 kV withstand, that is a margin of **610 / 209.82 ≈ 2.91**, even under the strongest stroke recorded in six years.
- **No backflashover occurs in any case.** The flat 610 kV value is itself conservative here: on the insulator's volt–time curve, its strength at about 1.2 μs is well above 610 kV [1].

Now compare the two gaps. The insulator voltage differs by **0.06%**, and the breakdown time by **0.02–0.04 μs**, which is two to four simulation time steps. That difference is at the resolution of the model. Part 5 explains what we can and cannot conclude from that.

## References

- [1] R. W. Firdaus, D. Arla and M. M. Arief, "Particle Swarm Optimization of Air Gap Distance for Externally Gapped Line Arrester (EGLA) on High Isokeraunic 70 kV Transmission Line Based on Field-Measured Lightning Data," in _2026 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2026. [doi:10.1109/ICT-PEP71341.2026.11761588](https://doi.org/10.1109/ICT-PEP71341.2026.11761588)
- [2] CIGRE Working Group 33.01, "Guide to Procedures for Estimating the Lightning Performance of Transmission Lines," CIGRE Technical Brochure 63, Paris, 1991.
- [3] CIGRE Working Group 33.07, "Guidelines for the Evaluation of the Dielectric Strength of External Insulation," CIGRE, Paris, 1992.
- [4] Z. A. Datsios, P. N. Mikropoulos and T. E. Tsovilis, "Implementation of leader development models in ATP-EMTP using a type-94 circuit component," in _Proc. International Conference on Lightning Protection (ICLP)_, Shanghai, 2014, pp. 735–740. [doi:10.1109/ICLP.2014.6973265](https://doi.org/10.1109/ICLP.2014.6973265)
- [5] IEEE Std C62.22-2009, "IEEE Guide for the Application of Metal-Oxide Surge Arresters for Alternating-Current Systems," 2009.
- [6] M. A. Sargent and M. Darveniza, "Tower surge impedance," _IEEE Transactions on Power Apparatus and Systems_, vol. PAS-88, no. 5, pp. 680–687, 1969. [doi:10.1109/TPAS.1969.292382](https://doi.org/10.1109/TPAS.1969.292382)
- [7] A. C. Liew and M. Darveniza, "Dynamic model of impulse characteristics of concentrated earths," _Proceedings of the IEE_, vol. 121, no. 2, pp. 123–135, 1974. [doi:10.1049/piee.1974.0021](https://doi.org/10.1049/piee.1974.0021)
- [8] J. R. Marti, "Accurate modelling of frequency-dependent transmission lines in electromagnetic transient simulations," _IEEE Transactions on Power Apparatus and Systems_, vol. PAS-101, no. 1, pp. 147–157, 1982. [doi:10.1109/TPAS.1982.317332](https://doi.org/10.1109/TPAS.1982.317332)
