---
title: "Designing a slow wheel for a fast generator"
author_id: dino-arla
date: 2026-12-28 17:00:00 +0700
description: "The wheel turns at 12 rpm; the generator wants 2,000. Part 2 of the Eco En Liza series: choosing an undershot wheel, sizing its blades, and bridging the speed gap with four pulley stages."
categories: power-generation
tags: [micro-hydro, water-wheel, mechanical-design, waste-energy]
series: eco-en-liza
part: 2
thumbnail: assets/img/journal/covers/eco-en-liza-2.jpg
lang: en
---

Part 1 established what the discharge offers: about 125 litres per second, moving at 0.81 m/s, with no height to fall. This part covers the machine we built to capture it. The design problem has two halves: catching slow, shallow water, and turning that slow rotation into the speed a generator needs.

{% include figure.liquid path="assets/img/journal/eco-en-liza/chain.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The conversion chain in Eco En Liza, with the key design and measured values from [1]." %}

## Why an undershot wheel

Water wheels come in three classic types [1]:

- **Overshot.** Water falls onto the top of the wheel, and its weight turns it. High efficiency, but it needs head.
- **Breastshot.** Water meets the wheel near its middle and uses both weight and speed. It needs some head.
- **Undershot.** Flowing water pushes on the blades at the bottom of the wheel. Lower efficiency, but simple, cheap, portable, and it needs **no head at all**.

With a horizontal, zero-head discharge, the choice was straightforward: **undershot** [1], [2].

## Sizing the wheel

The wheel had to fit the existing discharge. The drain pipe is 26 inches (650 mm) at the inlet and narrows to 500 mm at the outlet. We built a waterway to match, with a screw-driven **gate valve** to regulate the flow and an **overflow channel** that bypasses the wheel during maintenance [1].

- **Width.** The waterway is 500 mm wide, so the wheel is **470 mm**, leaving 15 mm of clearance on each side.
- **Diameter.** **1.4 m**, with 40 mm between the blade tips and the channel floor. That lets more blade area meet the flow while avoiding friction with the floor.
- **Blades.** The number of blades follows from the wheel diameter and the blade spacing. With an empirical constant k = 0.13 and a blade angle of 25°, the spacing comes to 0.433 m, so N = π × 1.4 / 0.433 ≈ 10.2. We used **10 flat blades** of **304 stainless steel**, because the wheel sits permanently in coolant that may be corrosive [1], [3].

{% include figure.liquid path="assets/img/journal/eco-en-liza/design.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Final design: inlet pipe, gate valves, waterway and the undershot wheel with flat blades. Figure from [1], © IEEE." %}

## From 12 rpm to 2,000 rpm

Installed in the waterway, the wheel turns at about **12 rpm**. The generator, rated **400 W**, needs about **2,000 rpm**. That is a ratio of roughly 1 : 167. A direct coupling is out of the question, so we used **four pulley stages** with V-belts [1], [4]:

| Stage | Pulleys | Speed in | Speed out (design) |
| ----- | ------- | -------- | ------------------ |
| 1 | 60 cm → 12 cm | 12 rpm | 60 rpm |
| 2 | 60 cm → 8 cm | 60 rpm | 450 rpm |
| 3 | 40 cm → 5 cm | 450 rpm | 3,600 rpm |

Pulleys that share an axle turn at the same speed, so each stage multiplies the last. On paper the generator pulley reaches **3,600 rpm**, well above the 2,000 rpm needed. That overshoot was deliberate. V-belts slip, stretch and lose energy to friction, so real speeds always come in below design. Building in a margin meant the generator would still reach a workable speed after those losses.

Part 3 shows how much of that margin survived in practice, and what the prototype produced.

## References

- [1] D. Arla, C. W. Sanjaya, M. H. Sidiq, Q. Haramaini and S. H. Fadliqaf, "Eco En Liza (Utilization of Diesel Engine Coolant Waste Energy as a Source of Electricity for Micro Hydroelectric Power Plants)," in _2025 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2025. [doi:10.1109/ICT-PEP67281.2025.11232224](https://doi.org/10.1109/ICT-PEP67281.2025.11232224)
- [2] M. Alatas, M. T. S. Budiastuti, T. Gunawan and P. Setyono, "The Potential of Micro-hydro Power Cascade in Irrigation Channel of Kalibawang, Indonesia," _International Journal on Advanced Science, Engineering and Information Technology_, vol. 11, no. 5, p. 1736, 2021. [doi:10.18517/ijaseit.11.5.12593](https://doi.org/10.18517/ijaseit.11.5.12593)
- [3] O. A. Nugroho, C. B. Krishna Sampurno and R. C. Erianda Putri, "Optimasi Kincir Air Tipe Undershot: Pengaruh Jumlah Sudu dan Ketinggian Menggunakan Pendekatan Eksperimental," _Machine: Jurnal Teknik Mesin_, vol. 10, no. 1, pp. 14–20, 2024. [doi:10.33019/jm.v10i1.3932](https://doi.org/10.33019/jm.v10i1.3932)
- [4] D. H. Siahaan, "Pengujian Sudu Rata Prototipe Turbin Air Terapung pada Aliran Sungai," Universitas Sumatera Utara, Medan, 2009.
