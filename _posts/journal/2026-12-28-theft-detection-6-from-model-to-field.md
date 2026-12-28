---
title: "From model to field: using it, its limits, and what comes next"
author_id: dino-arla
date: 2026-12-28 13:00:00 +0700
description: Part 6 of the series. How a ranking model fits into how P2TL teams already work, the four limits I would want any reader to know about, and where the research goes from here.
categories: data-ai
tags: [electricity-theft, p2tl, operations, spatial-statistics]
series: theft-detection
part: 6
thumbnail: assets/img/journal/theft-detection/feature-importance.jpg
lang: en
---

The previous five parts were about building and measuring the model. This last one is about the question every field supervisor will ask first: _what do I do with it on Monday morning?_

## Use it as a ranking, not a verdict

A model like this should never declare anyone a thief. It **ranks** customers by how likely an inspection is to find a violation. The decision to visit, and what the inspection finds, stays with people.

Used that way, the Part 5 results translate directly into planning:

- **Start from the top of the list.** Customers the model is most confident about are the most productive visits. At the default threshold, two out of three flagged customers had a violation, against 7% for inspections in general.
- **Set the threshold by capacity.** If a unit can inspect a fixed number of customers per month, take that many from the top of the ranking. A shorter list is more accurate. A longer list finds more theft but wastes more visits.
- **Keep some random inspections.** A model only learns from cases that were inspected. Spending a small share of visits on randomly chosen customers keeps the data honest and lets the model see patterns that current targeting misses.

Because the inputs are things PLN already records (tariff, contracted power, DLPD flags, transformer history and location), this works **without smart meters**. That is the main practical contribution: it fits the infrastructure most of Indonesia actually has [1].

## Four limits worth knowing

**1. It misses most thefts.** At the default threshold the model finds about one in five. It is a tool for picking better targets, not for catching everything.

**2. The labels come from past targeting.** Every record is an inspection someone chose to do. If teams have historically visited some areas or tariff groups more often, the model inherits that focus. The 7% fraud share is the hit rate of past inspections, not the true theft rate in West Java. This is called **selection bias**, and it is the limit I would most like to address in future work.

**3. Importance is not causation.** As Part 3 explained, the model leans on tariff, poverty rate and the southern coastal zone. That does not mean poverty causes theft, and it must never become a reason to treat poorer areas with suspicion.

**4. One province, one period.** The data covers West Java from 2019 to 2023. Patterns elsewhere in Indonesia, or after new metering programs, may differ, so the model needs revalidating before use outside that setting.

## What comes next

The map in Part 3 showed that theft clusters in space. The natural next step is to model that clustering directly rather than squeezing it into a few features. My co-author's research offers the tools: **spatial point process models** with Adaptive Lasso and Dantzig selector variable selection [2], **space-time ETAS models** originally built for earthquake aftershocks [3], and **Cox and self-exciting spatio-temporal processes** applied to crime risk [4]. The idea is to treat each confirmed theft like an event on a map and ask whether one case raises the chance of more cases nearby in the following months, much as one earthquake raises the chance of aftershocks.

## Thank you for reading

This series is based on one conference paper, and it is a first step, not a finished system. If you work on losses, metering or enforcement, I would like to hear what matches your experience and what does not. You can find me on the [writers page](/journal/authors/dino-arla/), and if you have field knowledge of your own to share, [Lustrous is open to you](/journal/write/).

## References

- [1] D. Arla and A. Choiruddin, "Machine Learning-based Electricity Theft Detection Considering Customer Consumption Pattern and Geographical Condition," in _2025 International Conference on Data Science and Its Applications (ICoDSA)_, IEEE, 2025, pp. 534–539. [doi:10.1109/ICoDSA67155.2025.11157579](https://doi.org/10.1109/ICoDSA67155.2025.11157579)
- [2] A. Choiruddin, J.-F. Coeurjolly and F. Letué, "Adaptive lasso and Dantzig selector for spatial point processes intensity estimation," 2021.
- [3] A. Choiruddin, A. A. Rahman and C. Andreas, "Algorithms for Fitting the Space-Time ETAS Model to Earthquake Catalog Data: A Comparative Study," _Journal of Agricultural, Biological and Environmental Statistics_, 2024. [doi:10.1007/s13253-024-00650-w](https://doi.org/10.1007/s13253-024-00650-w)
- [4] I. Escudero, J. M. Angulo, J. Mateu and A. Choiruddin, "Crime risk assessment through Cox and self-exciting spatio-temporal point processes," _Stochastic Environmental Research and Risk Assessment_, vol. 39, no. 1, pp. 181–203, 2025. [doi:10.1007/s00477-024-02857-2](https://doi.org/10.1007/s00477-024-02857-2)
