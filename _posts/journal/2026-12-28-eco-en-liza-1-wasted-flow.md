---
title: "The water a diesel plant throws away"
author_id: dino-arla
date: 2026-12-28 16:30:00 +0700
description: "Every diesel power plant pumps cooling water through its engines and lets it go. Part 1 of a series on Eco En Liza: how we measured what that discharged water still carries."
categories: power-generation
tags: [waste-energy, micro-hydro, diesel-power-plant, energy-efficiency]
series: eco-en-liza
part: 1
thumbnail: assets/img/journal/covers/eco-en-liza-1.jpg
lang: en
---

A diesel engine turns only part of its fuel into electricity. Much of the rest becomes heat, and that heat has to go somewhere. In many diesel power plants it leaves with the **cooling water**: water is drawn in, pumped through the engines, and discharged.

The Siantan Diesel Power Plant (PLTD Siantan) in West Kalimantan uses an **open-loop** system. Raw water is drawn from the Kapuas River, circulated through the engines, and then sent, warmer, into a separate disposal channel. Nothing is recovered from it [1].

{% include figure.liquid path="assets/img/journal/eco-en-liza/site.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Water basins at the Siantan Diesel Power Plant, West Kalimantan." %}

Standing next to that channel, the question is obvious. The water is still moving. Could some of that motion be turned back into electricity, for the plant's own use?

That is the idea behind **Eco En Liza** (Efficient Coolant Energy Utilization for Lighting in Siantan), which my colleagues Caesar Wira Sanjaya, Muhamad Hidayah Sidiq, Qashtalani Haramaini, Sutan Hafif Fadliqaf and I presented at IEEE ICT-PEP 2025 [1].

## Not a river, but a pipe

Micro-hydropower is a mature technology. Most studies look at rivers or irrigation channels [2], [3]. Recovering energy from water that a plant already moves for another purpose has a growing literature too: wastewater treatment plants [4], pressure-reducing valves in water networks [5] and municipal wastewater [6]. Industrial **coolant discharge** from a diesel plant, though, has received little attention [1].

The setting is unusual in one important way. The discharge flows **horizontally**, out of a pipe and along a channel. There is no waterfall and no usable height difference. In hydropower terms the **head is zero**, so the energy available is almost entirely kinetic: the water's speed.

## Measuring the flow

Before designing anything, we measured what the discharge actually does.

**Velocity.** We used the float method: time a float over a known distance, three times at different distances [1].

| Trial | Distance | Time | Velocity |
| ----- | -------- | ---- | -------- |
| 1 | 3.00 m | 4.00 s | 0.75 m/s |
| 2 | 4.00 m | 4.70 s | 0.85 m/s |
| 3 | 5.00 m | 6.00 s | 0.83 m/s |
| | | **Average** | **0.81 m/s** |

**Discharge.** We measured the water height at several points in the channel with a stick meter, computed the cross-sectional area, and applied the continuity equation Q = A·v. With the waterway gate 45% open (29.5 of 65 cm), the three readings averaged **Q = 0.1246 m³/s**, about 125 litres every second [1].

## A first estimate of the power

For flowing water with no head, the textbook kinetic-power expression is P = ½·ρ·Q·v². With ρ = 1,000 kg/m³, Q = 0.1246 m³/s and v = 0.81 m/s, it gives about **40.9 W** [1].

This is a deliberately simple starting point. It uses only the average surface velocity in the open channel and ignores any height or pressure at the pipe outlet. It was enough to show that the discharge carries recoverable energy and to choose the right kind of machine. The real test was to build one and measure what came out.

## The rest of this series

1. **The water a diesel plant throws away** (this article)
2. **Designing a slow wheel for a fast generator**: the undershot water wheel and four-stage pulleys
3. **What the prototype produced**: five hours of measurements, and what comes next

## References

- [1] D. Arla, C. W. Sanjaya, M. H. Sidiq, Q. Haramaini and S. H. Fadliqaf, "Eco En Liza (Utilization of Diesel Engine Coolant Waste Energy as a Source of Electricity for Micro Hydroelectric Power Plants)," in _2025 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2025. [doi:10.1109/ICT-PEP67281.2025.11232224](https://doi.org/10.1109/ICT-PEP67281.2025.11232224)
- [2] S. P. Adhau, R. M. Moharil and P. G. Adhau, "Mini-hydro power generation on existing irrigation projects: Case study of Indian sites," _Renewable and Sustainable Energy Reviews_, vol. 16, no. 7, pp. 4785–4795, 2012. [doi:10.1016/j.rser.2012.03.066](https://doi.org/10.1016/j.rser.2012.03.066)
- [3] S. K. Afridi et al., "Prototype Development of an Automatic and Floating Structured Hydropower Plant," _IEEE Access_, vol. 11, pp. 109189–109200, 2023. [doi:10.1109/ACCESS.2023.3321710](https://doi.org/10.1109/ACCESS.2023.3321710)
- [4] H. Beltran et al., "Micro hydro installation analysis in a wastewater treatment plant," _Renewable Energy and Power Quality Journal_, vol. 12, no. 1, 2024. [doi:10.24084/repqj12.207](https://doi.org/10.24084/repqj12.207)
- [5] O. A. Gashteroodkhani, M. Majidi and M. Etezadi-Amoli, "Renewable Energy Power Generation using Waste Energy in Water Pressure Reducing Valves," in _2020 IEEE Texas Power and Energy Conference (TPEC)_, 2020. [doi:10.1109/TPEC48276.2020.9042495](https://doi.org/10.1109/TPEC48276.2020.9042495)
- [6] R. K. Saket, "Design, development and reliability evaluation of micro hydro power generation system based on municipal waste water," in _2008 IEEE Canada Electric Power Conference_, 2008. [doi:10.1109/EPC.2008.4763355](https://doi.org/10.1109/EPC.2008.4763355)
