---
title: "Why lightning trips 70 kV lines, and what a gapped arrester does about it"
author_id: reza-wahyu-firdaus
date: 2026-12-28 14:00:00 +0700
description: "On a mountain corridor in West Java, lightning is the main reason a 70 kV line trips. Part 1 of a series on setting the air gap of a line arrester from six years of measured lightning data."
categories: grid-distribution
tags: [lightning, transmission-line, egla, backflashover, insulation]
series: egla-gap
part: 1
thumbnail: assets/img/journal/covers/egla-gap-1.jpg
lang: en
---

In tropical countries, lightning is the single largest cause of transmission line outages. Field studies from South and Southeast Asia, South America and sub-Saharan Africa put it at more than 60% of all disturbances [2], [3]. On Indonesia's 70 kV networks the share is higher still: in our paper we cite a figure of about **69% of all interruptions**, the highest of any voltage class [1].

The reasons are structural. A 70 kV line has a relatively low insulation level, often a single earth wire, and towers that stand in open, exposed terrain. Put such a line on Java, one of the most thunderstorm-active places on Earth [4], and lightning stops being an occasional event. It becomes part of the line's normal operating conditions.

## The corridor

The line in this series is the **SUTT 70 kV Parakan–Kadipaten**, operated by PLN ULTG Cirebon. It runs through hilly, rocky country between the Parakan and Kadipaten substations. Between 2020 and 2025 the Vaisala FALLS lightning location system recorded **2,115 to 4,346 cloud-to-ground strokes per year** around it. More than 91% were negative strokes, and the strongest reached **−219 kA** in 2023 [1].

{% include figure.liquid path="assets/img/journal/egla/exposure-map.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Lightning exposure along SUTT 70 kV Parakan–Kadipaten, 2020–2025, from the Vaisala FALLS client. The northeastern section (towers T.14–T.18) is the densest. Figure from [1], © IEEE." %}

The strikes are not spread evenly. The northeastern section, towers T.14 to T.18, is the densest. Tower T.14-D alone recorded 247 strikes in 2022.

## How a strike becomes a trip: backflashover

When lightning hits the tower or the earth wire, the current has to flow down the tower to ground. On its way it raises the potential of the tower top, and with it the crossarm. The conductor hanging below the crossarm does not rise with it. So the full difference appears across the **insulator string** that separates the two.

If that voltage exceeds what the insulator can withstand (on this line, a basic insulation level, or BIL, of **610 kV**), the string flashes over from the tower side. This is called **backflashover**, and it is the dominant fault mechanism on lines like this one [1], [5].

The textbook remedies are an extra shield wire, lower tower footing resistance, or more insulation. Footing resistance is hard to bring down in rocky, high-resistivity ground, and the other two mean rebuilding the line. None of them is practical here.

## What an EGLA does

An **externally gapped line arrester (EGLA)**, standardised in IEC 60099-8 [6], takes a different approach. A zinc-oxide varistor unit hangs from the crossarm parallel to the insulator string. Its lower end does not touch the conductor: an **air gap** separates them.

{% include figure.liquid path="assets/img/journal/egla/installation.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The EGLA as installed on a Parakan–Kadipaten suspension tower: polymer-housed series varistor unit, aluminium rod electrode, and an air gap of 340 mm from the line. Figure from [1], © IEEE." %}

Under normal operation the gap insulates the arrester from the line, so the varistor carries no current and does not age. When a lightning surge arrives, the gap sparks over, the varistor conducts, and the voltage across the insulator string is clamped well below its withstand. Once the surge is gone, the gap clears again.

EGLAs have been installed on this corridor **since 2023, with a gap of 340 mm**.

## The question behind this series

That 340 mm came from the manufacturer's standard procedure. It uses system voltage, an overvoltage factor and a safety factor, but nothing about the lightning that actually hits this line [7]. So, with my co-authors Dino Arla and Mansur Arief, I asked:

> If we size the air gap from the lightning measured on this corridor, rather than from a generic procedure, do we get a different answer, and does the installed gap hold up?

Here is the plan:

1. **Why lightning trips 70 kV lines** (this article)
2. **Six years of lightning data**: what 17,506 strokes say about this corridor
3. **Setting the gap**: from the manufacturer's manual to a constrained optimisation
4. **Inside the transient model**: what happens in the first microsecond of a strike
5. **Verification, not change**: what the result means, and what is still missing

I will say now how it ends, because that matters: the study confirms the installed design rather than overturning it. Part 5 explains why that is a useful result.

## References

- [1] R. W. Firdaus, D. Arla and M. M. Arief, "Particle Swarm Optimization of Air Gap Distance for Externally Gapped Line Arrester (EGLA) on High Isokeraunic 70 kV Transmission Line Based on Field-Measured Lightning Data," in _2026 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2026. [doi:10.1109/ICT-PEP71341.2026.11761588](https://doi.org/10.1109/ICT-PEP71341.2026.11761588)
- [2] CIGRE Working Group C4.407, "Lightning Parameters for Engineering Applications," CIGRE Technical Brochure 549, Paris, 2013.
- [3] Y. Warmi and K. Michishita, "Investigation of lightning tripouts on 150-kV transmission lines in West Sumatra in Indonesia," _IEEJ Transactions on Electrical and Electronic Engineering_, vol. 11, no. 5, pp. 671–673, 2016. [doi:10.1002/tee.22286](https://doi.org/10.1002/tee.22286)
- [4] O. Pinto Jr., I. R. C. A. Pinto and K. P. Naccarato, "Negative lightning parameters in tropical regions," _Journal of Geophysical Research: Atmospheres_, vol. 118, no. 10, 2013.
- [5] PT PLN (Persero) ULTG Cirebon, "Community of Practice: Studi Implementasi EGLA SUTT 70 kV Parakan–Kadipaten," Cirebon, Nov. 2025.
- [6] IEC 60099-8, "Surge Arresters, Part 8: Externally Gapped Line Surge Arresters (EGLA) for AC Systems above 1 kV," 2017.
- [7] JSC Polymer-Apparat, "Externally Gapped Line Arresters PA-LA-L112-132: Technical Manual," St. Petersburg, 2025.
