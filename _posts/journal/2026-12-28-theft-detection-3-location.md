---
title: "Location matters: transformer fraud rates, coastlines and poverty"
author_id: dino-arla
date: 2026-12-28 10:00:00 +0700
description: Part 3 of the series. Without meter readings, where a customer is becomes one of the strongest clues. How we turned location into features, and what the model ended up relying on.
categories: statistics
tags: [electricity-theft, geospatial, feature-engineering, p2tl]
series: theft-detection
part: 3
thumbnail: assets/img/journal/theft-detection/fraud-rate-map.jpg
lang: en
---

Anyone who has worked in P2TL knows that theft is not spread evenly. Some feeders keep coming back on the target list, year after year. Research says the same thing: electricity theft tends to **cluster** in particular socio-economic areas and infrastructure zones [2], [3], [4]. When there is no consumption curve to analyse, that spatial pattern is one of the few signals left. This part explains how we turned it into numbers [1].

## Transformer fraud rate

The first geographic feature works at the level of the distribution transformer (feeder). For each one we computed its historical **transformer fraud rate (TFR)**:

$$
\text{TFR} = \frac{\text{confirmed violations at the transformer}}{\text{inspections at the transformer}} \times 100\%
$$

We then grouped it into three bands: **low (0–10%)**, **medium (10–30%)** and **high (30–100%)**. Plotting the bands across West Java gives the map below.

{% include figure.liquid path="assets/img/journal/theft-detection/fraud-rate-map.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Transformer fraud rate across West Java: green 0-10%, yellow 10-30%, red 30-100%. Figure from [1], © IEEE." %}

The pattern is hard to miss. The red points are dense in the south-east, around Tasikmalaya, Ciamis, Banjar and Pangandaran, while the area around Bekasi, Depok and Bandung is mostly green.

## Geographic zone and poverty

Two more features describe the wider area a customer lives in:

- **Geographic zone**: each customer belongs to one of four zones of West Java, namely highlands, lowlands, the northern coast or the southern coast. Zones differ in infrastructure, enforcement intensity and how easy they are to reach.
- **District poverty rate**: the share of residents below the poverty line in the customer's district or municipality, from Statistics Indonesia, grouped into five bands from under 6% to over 11%.

## What the model actually used

After training (Part 4), we can ask the best model which inputs mattered most. Here is its feature importance plot. The labels are the original Indonesian variable names: `tarif` is tariff, `pr` is poverty rate, `kondisi_wilayah_selatan` is the southern coastal zone, `daya` is contracted power, and `tfr` is the transformer fraud rate.

{% include figure.liquid path="assets/img/journal/theft-detection/feature-importance.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Feature importance of the Gradient Boosting model. Figure from [1], © IEEE." %}

Three things stand out:

1. **Tariff category dominates**, with an importance of about 0.5, roughly three times the next feature. Who the customer is (household, business, social and so on) carries the most information.
2. **Two of the next three features are geographic**: the district poverty rate and being in the southern coastal zone. Location is not a side detail.
3. **Transformer fraud rate matters, but less than expected**, sitting below contracted power and the DLPD flags.

A word of caution on reading this plot. Importance tells us what the model _leans on_ to separate the two classes. It does not tell us that poverty _causes_ theft. Poorer districts may also differ in enforcement history, infrastructure age or how inspections were targeted, and any of those could carry the signal. That is a question for a causal study, not for a classifier.

## References

- [1] D. Arla and A. Choiruddin, "Machine Learning-based Electricity Theft Detection Considering Customer Consumption Pattern and Geographical Condition," in _2025 International Conference on Data Science and Its Applications (ICoDSA)_, IEEE, 2025, pp. 534–539. [doi:10.1109/ICoDSA67155.2025.11157579](https://doi.org/10.1109/ICoDSA67155.2025.11157579)
- [2] R. K. Ahir and B. Chakraborty, "Pattern-based and context-aware electricity theft detection in smart grid," _Sustainable Energy, Grids and Networks_, vol. 32, p. 100833, 2022. [doi:10.1016/j.segan.2022.100833](https://doi.org/10.1016/j.segan.2022.100833)
- [3] H. M. Rouzbahani, H. Karimipour and L. Lei, "An Ensemble Deep Convolutional Neural Network Model for Electricity Theft Detection in Smart Grids," 2021.
- [4] W. Liao, Z. Yang, K. Liu, B. Zhang, X. Chen and R. Song, "Electricity Theft Detection Using Euclidean and Graph Convolutional Neural Networks," _IEEE Transactions on Power Systems_, 2022. [doi:10.1109/TPWRS.2022.3196403](https://doi.org/10.1109/TPWRS.2022.3196403)
