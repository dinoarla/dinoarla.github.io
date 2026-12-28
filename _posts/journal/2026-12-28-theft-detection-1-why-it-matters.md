---
title: "Electricity theft without smart meters: why it is hard to catch"
author_id: dino-arla
date: 2026-12-28 08:00:00 +0700
description: Most theft-detection research assumes smart meters with hourly readings. Much of Indonesia does not have them. Part 1 of a series on what 6.7 million field inspections can tell us instead.
categories: data-ai
tags: [electricity-theft, non-technical-losses, p2tl, machine-learning]
series: theft-detection
part: 1
thumbnail: assets/img/journal/theft-detection/fraud-rate-map.jpg
lang: en
---

Every utility loses some of the energy it delivers. Part of that loss is physics: current heating up conductors and transformers. The other part is people. Meters that are bypassed, tampered with or connected illegally produce what utilities call **non-technical losses (NTL)**: energy that is consumed but never billed. Electricity theft is a persistent problem worldwide and hits developing countries hardest, where it undermines both the efficiency and the finances of the power system [2].

## The textbook answer needs data we do not have

Read the research literature on theft detection and a pattern appears quickly. Most methods start from **smart meter data**: consumption recorded every 15 or 30 minutes, for months. With a time series like that, a model can learn what a normal household looks like at 7 p.m. on a weekday and flag the meter whose curve suddenly flattens. Deep learning models built this way report impressive numbers. A CNN-LSTM model, for example, reached 97% accuracy on a real smart grid dataset [4], and a broad survey confirmed that neural networks do well on this task when the data is rich enough [5].

The catch is in that last phrase. In large parts of Indonesia, and in many developing countries, most customers do not have interval meters. There is no 15-minute curve to learn from [3].

## What PLN has instead: inspections

What PLN does have is a large, structured field program. Under the **Electricity Usage Enforcement Program** (P2TL), inspection teams visit customers, check the meter and the connection, and record the outcome: violation found, or normal. Between 2019 and 2023, this program produced **more than 6.7 million inspection records** in West Java alone.

These records are valuable precisely because each one is a verified outcome. Someone stood in front of that meter and checked. But they do not contain meter readings, so the usual smart-meter methods cannot use them.

## The question behind this series

That gap is what my co-author Achmad Choiruddin and I set out to address in our paper at IEEE ICoDSA 2025 [1]:

> Can we predict which customers are most likely to be stealing electricity using only what an inspection program already records about them (tariff, contracted power, watchlist flags) plus where they are located?

Over the next five parts I will walk through how we approached it, using the numbers from the paper:

1. **Why it is hard to catch** (this article)
2. **What 6.7 million inspection records look like**: the data, and how it shrank to 4.6 million usable rows
3. **Location matters**: transformer fraud rates, geographic zones and poverty
4. **Fifteen models, one fair test**: how we compared them, and why we did not use synthetic data
5. **Reading the scorecard honestly**: what F1 = 0.92 does and does not mean
6. **From model to field**: how this can guide inspections, and what is still missing

Each part takes a few minutes to read. If you work in distribution, metering or loss reduction, I would like to hear where this matches your experience in the field and where it does not.

## References

- [1] D. Arla and A. Choiruddin, "Machine Learning-based Electricity Theft Detection Considering Customer Consumption Pattern and Geographical Condition," in _2025 International Conference on Data Science and Its Applications (ICoDSA)_, IEEE, 2025, pp. 534–539. [doi:10.1109/ICoDSA67155.2025.11157579](https://doi.org/10.1109/ICoDSA67155.2025.11157579)
- [2] Z. Yan and H. Wen, "Performance Analysis of Electricity Theft Detection for the Smart Grid: An Overview," _IEEE Transactions on Instrumentation and Measurement_, vol. 71, 2022. [doi:10.1109/TIM.2021.3127649](https://doi.org/10.1109/TIM.2021.3127649)
- [3] L. M. R. Raggi, F. C. L. Trindade, V. C. Cunha and W. Freitas, "Non-Technical Loss Identification by Using Data Analytics and Customer Smart Meters," _IEEE Transactions on Power Delivery_, vol. 35, no. 6, pp. 2700–2710, 2020. [doi:10.1109/TPWRD.2020.2974132](https://doi.org/10.1109/TPWRD.2020.2974132)
- [4] M. N. Hasan, R. N. Toma, A.-A. Nahid, M. M. M. Islam and J.-M. Kim, "Electricity Theft Detection in Smart Grid Systems: A CNN-LSTM Based Approach," _Energies_, vol. 12, no. 17, p. 3310, 2019. [doi:10.3390/en12173310](https://doi.org/10.3390/en12173310)
- [5] P. Glauner, J. A. Meira, P. Valtchev, R. State and F. Bettinger, "The Challenge of Non-Technical Loss Detection Using Artificial Intelligence: A Survey," _International Journal of Computational Intelligence Systems_, vol. 10, no. 1, p. 760, 2017. [doi:10.2991/ijcis.2017.10.1.51](https://doi.org/10.2991/ijcis.2017.10.1.51)
