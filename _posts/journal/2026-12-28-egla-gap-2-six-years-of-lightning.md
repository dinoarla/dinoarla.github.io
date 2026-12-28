---
title: "Six years of lightning: this corridor is not the textbook"
author_id: reza-wahyu-firdaus
date: 2026-12-28 14:30:00 +0700
description: "17,506 negative strokes recorded between 2020 and 2025 give a median current of 17.12 kA, 45% below the IEEE reference. Part 2: what the data says, how we estimated it, and its limits."
categories: grid-distribution
tags: [lightning, lightning-location-system, log-normal, statistics, egla]
series: egla-gap
part: 2
thumbnail: assets/img/journal/covers/egla-gap-2.jpg
lang: en
---

Every lightning design calculation starts with one question: **how strong is a typical stroke, and how often is it much stronger?** International guides answer with a standard distribution. IEEE Std 1243, for example, uses a median peak current of **31.1 kA** [2]. In this part I look at whether that answer fits the Parakan–Kadipaten corridor. It does not.

## Why a log-normal distribution

Peak currents of negative cloud-to-ground strokes are almost always modelled as **log-normal**: the logarithm of the current follows a normal distribution [3], [4]. The usual explanation is that a return stroke is the product of many multiplicative steps in how the leader channel forms. Multiply enough random factors together and their logarithm tends towards a normal distribution.

A log-normal model needs two numbers: the median Ĩ (or the log-space mean μ = ln Ĩ) and the log-space spread σ. If you know both, you know how likely any given current is.

## What the corridor data looks like

The Vaisala FALLS system recorded **17,506 negative strokes** around the line between 2020 and 2025 [1]. There was one practical limitation, and I want to state it up front. The product we had access to gives **annual summary statistics** for each year (mean, minimum and maximum current), not the individual stroke records.

With only a mean per year, we used the **method of moments**. For a log-normal distribution the mean is E[I] = exp(μ + σ²/2). Rearranged:

> μ = ln(mean current) − σ²/2

To use it we needed σ. Without individual strokes we could not estimate it from our own data, so we **fixed σ = 0.601**, the value CIGRE gives in its lightning parameter brochure [5]. We then combined the six years into one pooled estimate, weighting each year by its number of strokes.

{% include figure.liquid path="assets/img/journal/egla/yearly-median.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Median peak current per year on the corridor, estimated from the annual means with σ = 0.601, against the IEEE Std 1243 median. Redrawn from Table IV of [1]." %}

The result:

- The pooled log-space mean is **μ = 2.840**, which corresponds to a **median of 17.12 kA**. I recomputed this from the yearly values in the paper as a check: 2.8406, or 17.13 kA.
- That is **45.0% below** the IEEE Std 1243 reference of 31.1 kA, and about **31.5% below** the CIGRE tropical baseline of roughly 25 kA [1].
- Yearly medians range from **15.23 kA (2021) to 19.22 kA (2025)**. Every year sits well below the global reference.
- The paper reports that all 15 pairwise Kolmogorov–Smirnov comparisons between years pass at α = 0.05, which supports pooling the six years into one model.

## What the difference means in practice

A lower median does not mean the line is safe. It means the **shape of the risk** is different from what a generic design assumes.

{% include figure.liquid path="assets/img/journal/egla/exceedance.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Probability that a stroke exceeds a given peak current: corridor model (μ = 2.840, σ = 0.601) against the IEEE Std 1243 reference (31.1 kA, σ = 0.484). Redrawn from the parameters reported in [1]." %}

Read the chart across at any current. Under the corridor model:

- about **16%** of strokes exceed 31.1 kA, where the IEEE curve says 50%;
- about **4%** exceed 50 kA, against 16% for IEEE;
- above 100 kA both curves are close to zero, yet the corridor still produced a **−219 kA** stroke in 2023.

The biggest gap between the two curves is in the **20–60 kA band**. On 70 kV construction, that band carries most of the backflashover risk [1]. A design calibrated on global statistics therefore misjudges this corridor exactly where it matters most. The extreme tail is a separate issue: rare events still happen, so the design has to be checked against the worst stroke actually recorded. Part 4 does that.

## Limits of this estimate

Two limits are worth keeping in mind.

- **σ is borrowed, not measured.** The median comes from our data, but the spread comes from CIGRE. If the true spread on this corridor is wider, the tail is heavier than the chart shows.
- **Annual summaries hide detail.** With individual stroke records we could fit the distribution directly, test its shape, and put proper confidence intervals on both parameters. That is the first thing I would want for a follow-up study.

Even with these limits, the main conclusion holds: the corridor's lightning is clearly different from the textbook reference, and a design should start from the local data.

## References

- [1] R. W. Firdaus, D. Arla and M. M. Arief, "Particle Swarm Optimization of Air Gap Distance for Externally Gapped Line Arrester (EGLA) on High Isokeraunic 70 kV Transmission Line Based on Field-Measured Lightning Data," in _2026 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2026. [doi:10.1109/ICT-PEP71341.2026.11761588](https://doi.org/10.1109/ICT-PEP71341.2026.11761588)
- [2] IEEE Std 1243-1997, "IEEE Guide for Improving the Lightning Performance of Transmission Lines," 1997.
- [3] N. N. Slyunyaev, E. A. Mareev and A. A. Zhidkov, "Statistical distributions of lightning peak currents: Why do they appear to be lognormal?," _Journal of Geophysical Research: Atmospheres_, vol. 123, no. 10, pp. 5070–5083, 2018. [doi:10.1029/2017JD028248](https://doi.org/10.1029/2017JD028248)
- [4] V. A. Rakov and M. A. Uman, _Lightning: Physics and Effects_. Cambridge University Press, 2003.
- [5] CIGRE Working Group C4.407, "Lightning Parameters for Engineering Applications," CIGRE Technical Brochure 549, Paris, 2013.
