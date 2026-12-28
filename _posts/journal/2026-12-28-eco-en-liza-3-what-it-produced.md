---
title: "What the prototype produced, and what comes next"
author_id: dino-arla
date: 2026-12-28 17:30:00 +0700
description: "Five hours of measurements: an average of 361 W and 2.03 kWh, enough to light 70 LED lamps. Part 3 of the Eco En Liza series: results, savings, and how the design can improve."
categories: power-generation
tags: [micro-hydro, waste-energy, field-test, diesel-power-plant]
series: eco-en-liza
part: 3
thumbnail: assets/img/journal/covers/eco-en-liza-3.jpg
lang: en
---

We built Eco En Liza on site at the Siantan Diesel Power Plant, on the existing coolant discharge line. The waterway, wheel, pulleys and generator went in without major changes to how the plant runs. Coolant that used to flow straight into the waste tank now passes through the wheel channel first and then returns to the disposal system [1].

{% include figure.liquid path="assets/img/journal/eco-en-liza/prototype.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The installed Eco En Liza prototype at PLTD Siantan: waterway with gate valves, undershot wheel and the pulley train to the generator. Figure from [1], © IEEE." %}

## How fast did it actually turn?

We measured each pulley with an SKF TKRT 10 laser tachometer, using a reflective sticker on each pulley. We measured for one minute per pulley and recorded the maximum stable value [1].

{% include figure.liquid path="assets/img/journal/eco-en-liza/pulleys.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Design and measured speed at each pulley. Redrawn from Table V of [1]." %}

Every stage ran below design, as expected. The wheel itself turned at **11 rpm** instead of 12, and the losses compounded down the chain. The generator pulley reached **1,868 rpm** against a theoretical 3,600 rpm, mainly because of belt slip, friction and belt elasticity. The margin built in at the design stage did its job: 1,868 rpm is close to the generator's nominal **2,000 rpm**, and it was enough for stable generation.

## Electrical output

The generator fed the plant's lighting: **70 LED lamps of 3 W each**. We measured voltage and current with a 20 MHz Yokogawa two-channel oscilloscope, every hour, over a continuous five-hour test [1].

{% include figure.liquid path="assets/img/journal/eco-en-liza/output.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Measured electrical output at each hour of the five-hour test, with voltage and current, at a power factor of 0.88. Redrawn from Table VI of [1]." %}

The results were steady:

- an average electrical output of **361 W**, between 352 and 370 W across the five readings;
- a voltage of about **110 V** and current of **2.40–2.50 A**, at a power factor of **0.88**;
- a total of **2.03 kWh** recorded over the five hours.

That was enough to supply all 70 lamps on its own [1].

## Why it matters

In absolute terms, a few hundred watts is small. For a plant, though, it is a small, steady supply that can replace some of what its own auxiliary meters would otherwise draw. Using Eco En Liza for the lighting cut the plant's **auxiliary energy consumption by about 0.6% per month** [1]. Waste-to-energy studies make the same point at larger scale: recovering streams that already exist is one of the cheapest sources of clean energy [2], [3].

The design is also deliberately simple: flat stainless-steel blades, standard pulleys and belts, and a gate valve. A maintenance team can build and repair it with ordinary tools.

## What can improve

The measurements point to clear next steps.

- **Transmission losses.** Losing almost half the design speed across four belt stages is the biggest inefficiency. Better belt tensioning, better pulley materials, or gears or chains instead of belts would bring the output closer to design [1].
- **A full energy balance.** The simple kinetic estimate in Part 1 (40.9 W) used only the channel's average surface velocity, with zero head. The measured output is well above that, so the discharge clearly carries more energy than that simple estimate captures. Measuring the pressure at the pipe outlet and the torque on the wheel shaft would give a complete picture of where the energy comes from and how efficiently each stage converts it.
- **Scale.** Siantan is one plant with one discharge line. Plants with several engines, or several sites, could each recover similar amounts. Combining Eco En Liza with other small renewable sources, such as rooftop solar for the same auxiliary loads, is a natural extension [1].

The broader lesson is not about this particular wheel. Power plants are full of energy that is produced, moved and then thrown away. Looking at those streams as resources is a habit worth building.

## References

- [1] D. Arla, C. W. Sanjaya, M. H. Sidiq, Q. Haramaini and S. H. Fadliqaf, "Eco En Liza (Utilization of Diesel Engine Coolant Waste Energy as a Source of Electricity for Micro Hydroelectric Power Plants)," in _2025 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2025. [doi:10.1109/ICT-PEP67281.2025.11232224](https://doi.org/10.1109/ICT-PEP67281.2025.11232224)
- [2] M. A. Alao, O. M. Popoola and T. R. Ayodele, "Waste-to-energy nexus: An overview of technologies and implementation for sustainable development," _Cleaner Energy Systems_, vol. 3, p. 100034, 2022. [doi:10.1016/j.cles.2022.100034](https://doi.org/10.1016/j.cles.2022.100034)
- [3] B. Baran, M. S. Mamis and B. B. Alagoz, "Utilization of energy from waste plants for microgrids," in _2016 4th International Istanbul Smart Grid Congress and Fair (ICSG)_, IEEE, 2016, pp. 1–5. [doi:10.1109/SGCF.2016.7492431](https://doi.org/10.1109/SGCF.2016.7492431)
