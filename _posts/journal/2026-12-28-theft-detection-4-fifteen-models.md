---
title: "Fifteen models, one fair test"
author_id: dino-arla
date: 2026-12-28 11:00:00 +0700
description: Part 4 of the series. How we compared fifteen classifiers on 3.2 million training rows, why we skipped synthetic oversampling, and why a model that always says normal is the most important row in the table.
categories: data-ai
tags: [electricity-theft, machine-learning, cross-validation, gradient-boosting]
series: theft-detection
part: 4
thumbnail: assets/img/journal/theft-detection/model-comparison.jpg
lang: en
---

There is no single best algorithm in general, only the best one for a given dataset. So instead of picking a favourite, we lined up fifteen of them and gave them the same test [1].

## The line-up

Using the open-source library **PyCaret**, we trained fifteen classifiers from very different families:

- **linear models**: Logistic Regression, Linear and Quadratic Discriminant Analysis, linear SVM;
- **instance-based**: K-Nearest Neighbors;
- **single trees and tree ensembles**: Decision Tree, Random Forest, Extra Trees, AdaBoost, Gradient Boosting, XGBoost, LightGBM, CatBoost;
- **probabilistic**: Naive Bayes;
- a **Dummy** baseline that ignores the inputs entirely and always predicts the most common class.

## The rules of the test

Every model saw the same 70% training split (3,174,936 rows) and was scored with **stratified 10-fold cross-validation**: the training data is cut into ten parts, each model trains on nine and is tested on the tenth, ten times over, and every part keeps the same 7% fraud share. The 30% hold-out set was kept untouched until the very end.

We scored each model on seven metrics: accuracy, ROC-AUC, recall, precision, F1, Cohen's kappa and the Matthews correlation coefficient (MCC). Part 5 explains why we needed all seven.

## Why no SMOTE

With only 7% fraud, a common reflex is to rebalance the data with **SMOTE**, which creates synthetic fraud cases by interpolating between real ones. We deliberately did not. Our 4.6 million records reflect the real mix of theft and non-theft that inspection teams meet in the field. Manufacturing artificial "thieves" risks teaching the model patterns that do not exist, and it makes the scores harder to interpret. Recent work has shown that strong results are possible without synthetic oversampling [2].

## The results

{% include figure.liquid path="assets/img/journal/theft-detection/model-comparison.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Cross-validated results for all fifteen classifiers on the training split. Figure from [1], © IEEE." %}

The boosted tree ensembles lead: **Gradient Boosting** has the highest accuracy and recall (0.9375) and an F1 of 0.9216, with **CatBoost**, **LightGBM** and **XGBoost** within a few thousandths. That matches earlier work, where boosting methods did well on imbalanced theft data [3]. Gradient Boosting became our model for the final test.

## Now look at the Dummy row

Here is the most instructive line in the table. The **Dummy classifier**, which knows nothing and answers _normal_ every time, scores an accuracy of **0.9300** and a weighted F1 of **0.8962**.

So the best model beats "knowing nothing" by less than one percentage point of accuracy. That is not because the model is weak. It is because accuracy is the wrong yardstick when 93% of the answers are the same.

The columns that tell the real story are **kappa** and **MCC**, which measure agreement beyond what chance and class imbalance would give. The Dummy scores exactly 0 on both. Gradient Boosting reaches a kappa of 0.29 and an MCC of 0.35: clearly better than chance, but modest. The model has learned something real about who steals. It has not learned everything.

Two oddities are worth flagging in the spirit of openness. Random Forest scores far below every other tree method here (accuracy 0.37), and the linear SVM shows an AUC of 0.0000. Both point to a problem in those particular runs, such as a failed fit or a probability output that SVM does not produce by default, rather than to how those algorithms really perform. They do not affect the choice of the top model, but they would need rerunning before anyone draws conclusions about them.

Part 5 takes the winner to the untouched hold-out set and asks the question that matters to a field team: if we follow this model, how many thefts do we actually find?

## References

- [1] D. Arla and A. Choiruddin, "Machine Learning-based Electricity Theft Detection Considering Customer Consumption Pattern and Geographical Condition," in _2025 International Conference on Data Science and Its Applications (ICoDSA)_, IEEE, 2025, pp. 534–539. [doi:10.1109/ICoDSA67155.2025.11157579](https://doi.org/10.1109/ICoDSA67155.2025.11157579)
- [2] R. K. Ahir and B. Chakraborty, "Pattern-based and context-aware electricity theft detection in smart grid," _Sustainable Energy, Grids and Networks_, vol. 32, p. 100833, 2022. [doi:10.1016/j.segan.2022.100833](https://doi.org/10.1016/j.segan.2022.100833)
- [3] S. K. Gunturi and D. Sarkar, "Ensemble machine learning models for the detection of energy theft," _Electric Power Systems Research_, vol. 192, p. 106904, 2021. [doi:10.1016/j.epsr.2020.106904](https://doi.org/10.1016/j.epsr.2020.106904)
