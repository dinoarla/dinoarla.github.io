---
title: "What 6.7 million inspection records look like"
author_id: dino-arla
date: 2026-12-28 09:00:00 +0700
description: Part 2 of the series. Where the data came from, how it was anonymized, and why a third of it had to go before any model was trained.
categories: data-ai
tags: [electricity-theft, data-quality, p2tl, machine-learning]
series: theft-detection
part: 2
thumbnail: assets/img/journal/theft-detection/workflow.jpg
lang: en
---

A model is only as honest as the data under it. Before talking about algorithms, it is worth looking at what we actually had to work with [1].

## One row = one visit

The raw material is the record of PLN West Java's **Electricity Usage Enforcement Program** (P2TL): every on-site inspection between 2019 and 2023, **6,775,634 rows** in total. Each row describes one visit and carries:

- a customer ID, **permanently anonymized with SHA-256 hashing**, so no row can be traced back to a person;
- the **tariff category** (household, social, business, industry, government, temporary service);
- the **contracted power** class, from low-voltage single phase up to high voltage;
- the **feeder or substation** the customer is connected to;
- the outcome: **Fraud** or **Normal**.

We enriched this core with two more sources. The first is PLN's watchlist of noteworthy customers, known internally as **DLPD**: flags for patterns such as usage above 720 hours or below 40 hours a month, zero consumption, a reversed meter stand, prepaid tokens never or rarely bought, or tamper events in the meter log. The second is district-level **geography and poverty rates** from Statistics Indonesia (BPS) and the 2025 West Java Regional Government Work Plan. Part 3 covers those in detail.

All handling followed PLN's internal data governance and Indonesia's **Law No. 27 of 2022 on Personal Data Protection**.

{% include figure.liquid path="assets/img/journal/theft-detection/workflow.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The end-to-end workflow, from field inspection to model selection. Figure from [1], © IEEE." %}

## Cleaning: from 6.8 million to 4.6 million

Field data is messy, and that is not a criticism of the people who collect it. Records are typed in under time pressure, systems change over five years, and the same customer can be visited more than once. Before training anything we:

1. removed duplicate entries and records missing essential identifiers;
2. filled missing district poverty rates with district means, and small geographic gaps with nearest-neighbor medians;
3. one-hot encoded nominal variables (tariff, service type, DLPD codes, geographic zone);
4. filtered impossible values, such as placeholder numbers or transformer fraud rates above 100%;
5. standardized continuous features to zero mean and unit variance;
6. merged or dropped features correlated above 0.95 with another, to avoid counting the same signal twice.

What survived was **4,607,238 valid observations**, about 68% of the original. Losing a third of the rows sounds painful. Training on them would have been worse.

## The number that shapes everything: 7%

Of those 4.6 million inspections, **322,507 found a violation**. That is **7.0%**. The other 93% were normal.

{% include figure.liquid path="assets/img/journal/theft-detection/class-distribution.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Class balance in the training and test sets: 93% normal, 7% fraud in both. Figure from [1], © IEEE." %}

We split the data 70/30, **stratified** so both parts keep that same 7% share:

| Split    | Normal    | Fraud   | Total     |
| -------- | --------- | ------- | --------- |
| Training | 2,952,690 | 222,246 | 3,174,936 |
| Testing  | 1,332,041 | 100,261 | 1,432,302 |
| Total    | 4,284,731 | 322,507 | 4,607,238 |

Keep the 7% in mind. A "model" that simply answers _normal_ for every customer would already be right 93% of the time. That one fact explains most of what looks surprising in Parts 4 and 5.

One more caution, which I will come back to in Part 6: these are **inspected** customers, not all customers. Inspection teams do not pick houses at random, so 7% is the hit rate of past targeting, not the true theft rate in West Java.

## References

- [1] D. Arla and A. Choiruddin, "Machine Learning-based Electricity Theft Detection Considering Customer Consumption Pattern and Geographical Condition," in _2025 International Conference on Data Science and Its Applications (ICoDSA)_, IEEE, 2025, pp. 534–539. [doi:10.1109/ICoDSA67155.2025.11157579](https://doi.org/10.1109/ICoDSA67155.2025.11157579)
- [2] Republic of Indonesia, _Law No. 27 of 2022 on Personal Data Protection_ (UU Pelindungan Data Pribadi), 2022.
