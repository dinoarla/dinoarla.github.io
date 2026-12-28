---
title: "Reading the scorecard honestly: what F1 = 0.92 does and does not mean"
author_id: dino-arla
date: 2026-12-28 12:00:00 +0700
description: Part 5 of the series. The headline numbers look excellent, but they are averaged over both classes. Broken down for the theft class alone, the model finds 1 in 5 thefts, and two out of three customers it flags are real cases, almost ten times better than picking at random.
categories: statistics
tags: [electricity-theft, model-evaluation, confusion-matrix, imbalanced-data]
series: theft-detection
part: 5
thumbnail: assets/img/journal/theft-detection/confusion-matrix.jpg
lang: en
---

On the untouched hold-out set of 1.43 million inspections, the Gradient Boosting model scores an **accuracy of 0.935, a recall of 0.935, a precision of 0.920 and an F1-score of 0.919**, with a ROC-AUC of 0.852 [1]. Those are the numbers in the paper's abstract, and they are correct.

They are also **weighted averages over both classes**. Because 93% of inspections are normal, the normal class dominates every one of them. To know how good the model is at the job we care about, finding theft, we have to look inside.

## The confusion matrix

{% include figure.liquid path="assets/img/journal/theft-detection/confusion-matrix.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Confusion matrix on the hold-out set. Rows: true class (0 normal, 1 fraud). Columns: predicted class. Figure from [1], © IEEE." %}

Out of 1,432,302 hold-out inspections:

|                   | Predicted normal | Predicted fraud |
| ----------------- | ---------------- | --------------- |
| **Actual normal** | 1,322,218        | 9,751           |
| **Actual fraud**  | 80,500           | 19,833          |

From these four numbers we can compute the scores **for the theft class alone**:

- **Precision for theft: 67%.** The model flags 29,584 customers (19,833 + 9,751). Two out of three of them really were stealing.
- **Recall for theft: 20%.** There were 100,333 actual thefts. The model caught 19,833 of them, about one in five. Four in five were missed.
- **False alarm rate: 0.7%.** Only 9,751 of 1.33 million honest customers were wrongly flagged.
- **F1 for theft: about 0.31**, the balance of that 67% precision and 20% recall.

## So is the model good or not?

Both stories are true, and a field team needs both.

The model is **conservative**. It flags a customer only when it is fairly sure, so it misses most thefts. Used as a complete filter, it would let 80% of the cases through.

But look at what happens to the customers it does flag. Without a model, picking customers to inspect at random would find a violation about **7%** of the time, which is the base rate. Inspecting the model's list finds one **67%** of the time. That is about **9.6 times** the hit rate of random selection. In concrete terms: inspecting the 29,584 flagged customers turns up 19,833 thefts, while inspecting the same number of randomly chosen customers would turn up about 2,000.

## The curves agree

The ROC and precision-recall curves tell the same story in a different form. The micro-average ROC-AUC is **0.98**, but that figure is carried by the abundant normal class. The macro-average, which weights both classes equally, is a more modest **0.87**. The precision-recall curve shows the same thing from the operations side. For the few highest-confidence cases precision briefly touches 1.0, then holds around 0.7 to 0.8 for the first 10 to 20% of thefts, and falls steadily as the threshold is lowered to catch more. The average precision is **0.45**, against a no-skill level of about 0.07, the base rate.

{% include figure.liquid path="assets/img/journal/theft-detection/precision-recall.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Precision-recall curve on the hold-out set. Figure from [1], © IEEE." %}

That falling curve is the most useful picture for operations. The decision threshold is a dial. Turn it up and the list gets shorter and more accurate. Turn it down and it catches more thefts at the cost of more wasted visits. Where to set it depends on how many inspections a team can do in a month, not on the model.

## The lesson beyond this paper

If you take one thing from this article, let it be this: **on imbalanced data, always report the minority class on its own.** Accuracy, and F1 or precision averaged over classes, can look excellent while the class you care about is handled modestly. Kappa (0.27 here), MCC (0.32), class-level precision and recall, and the confusion matrix itself are what make a result trustworthy.

_A note for careful readers: the confusion matrix totals 100,333 fraud cases in the hold-out set, 72 more than the 100,261 in the dataset table in Part 2. The difference is too small to change any figure above. All class-level numbers here are computed from the matrix._

## References

- [1] D. Arla and A. Choiruddin, "Machine Learning-based Electricity Theft Detection Considering Customer Consumption Pattern and Geographical Condition," in _2025 International Conference on Data Science and Its Applications (ICoDSA)_, IEEE, 2025, pp. 534–539. [doi:10.1109/ICoDSA67155.2025.11157579](https://doi.org/10.1109/ICoDSA67155.2025.11157579)
