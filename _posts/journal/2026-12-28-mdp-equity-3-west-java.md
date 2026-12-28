---
title: "West Java: when chasing the market abandons the underserved"
author_id: dino-arla
date: 2026-12-28 18:50:00 +0700
description: "A heuristic that is merely weak in the US becomes worse than random in West Java, leaving every low-access region unserved. Part 3: the incentive-based case and what it means for policy design."
categories: energy-transition
tags: [energy-equity, west-java, renewable-energy, incentive-design]
series: mdp-equity
part: 3
thumbnail: assets/img/journal/covers/mdp-equity-3.jpg
lang: en
---

In the US case of Part 2, the planner built generation directly. In West Java it does not. Most renewable capacity there is built by **private developers and IPPs** that sell to PLN. The government steers that investment with **incentives and quotas** [1]. We kept the same MDP structure and the same solver code, and changed only what the planner can do.

## How the West Java model differs

The actions change from "what to build" to **"where to direct an incentive or a quota"** [1]:

- **issue an on-grid incentive**, which private capital then turns into capacity;
- **fund an off-grid project directly** in remote regencies such as **Sukabumi, Garut and Tasikmalaya**, where extending the grid is expensive;
- **release on-grid quota.** On-grid deployment in each region is capped by a PLN quota, set under local regulations after net-metering, and the quota follows a multi-year cycle [2].

The reward keeps the same coverage-served structure, now for **low-access** regions, and adds a **leverage** term. It credits extra private capital drawn into regions the market would ignore, and penalises **deadweight** subsidies to places that were attractive anyway [3], [4].

| Parameter | Value |
| --------- | ----- |
| Initial incentive budget | IDR 1,000 bn |
| Cost of incentive / off-grid project / quota release | IDR 40 / 90 / 5 bn |
| Capacity per incentive / off-grid project | 20 / 18 GW |
| Quota released per action | 20 GW |
| Maximum private leverage | 3.0 × incentive |
| Reward weights (cost, access, renewables) | −0.02, 180, 70 |
| Leverage / deadweight weight | +25 / −20 |
| Horizon / discount | 20 decisions / 0.95 |

## Results

| Policy | Reward | Renewable share | Low-access population unserved | Private leverage |
| ------ | ------ | --------------- | ------------------------------ | ---------------- |
| **Value Iteration** | **3549 ± 40** | 52.4% | **0.00M** | 479 |
| MCTS | 3511 ± 56 | 55.6% | 0.04M | **498** |
| Equity-Greedy | 3421 ± 55 | 49.7% | 0.00M | 425 |
| Equity-MCTS | 3406 ± 60 | 54.1% | 0.22M | 468 |
| Random | 2068 ± 289 | 46.4% | 2.95M | 264 |
| **Market-Greedy** | **1411 ± 40** | 34.7% | **6.26M** | 68 |

Value iteration again comes out on top. It earns the best reward, **fully closes the access gap**, and draws in a high level of private capital. The other principled policies cluster just behind [1].

The striking row is **Market-Greedy**. It goes from weakest-but-acceptable in the US to the **worst policy of all** in West Java, **below random**. It leaves **6.26 million** people in low-access regions unserved, which is **every** low-access region in the model, and draws in the least private capital [1].

## Why the same rule fails here

The mechanism is the paper's central message. When the planner **builds**, the largest raw deficits and the priority group happened to coincide, so chasing the biggest, easiest win also served the underserved. When the planner **incentivises**, deployment runs through private developers, and they avoid poor and remote regions. "Chase the attractive market" and "serve the underserved" **pull apart** [1].

So **a policy's error is not a property of the policy alone**. It depends on how the economy connects the planner's lever to the equity goal. You cannot see that risk by studying either country alone.

## Two ways to be robust

The cross-deployment experiments add a further point [1]. Each policy's bias, towards equity or towards the market, was moved from one case to the other:

- an **equity bias** was safe in both cases, even in a simple greedy policy;
- a **market bias** collapsed in West Java when the policy was greedy, but **lookahead rescued it**. A market-biased MCTS planner scored 3,531, with only 0.03M left unserved, because planning several steps ahead sees past the short-sighted target.

The dangerous combination is a **short-sighted policy with a mis-targeted bias**.

## What this means for incentive design

For an emerging economy like Indonesia, the paper draws two practical conclusions [1]:

1. **Reward the right thing.** Incentive schemes should reward **crowding private capital into underserved regions**, not raw capacity added. Capacity alone flows to where it was going to go anyway.
2. **Plan, even a little.** Targeting rules should be paired with at least **short-horizon planning** rather than applied one decision at a time.

## Limits

The conclusions come from a **structural comparison** of policies in stylised models. The US data are synthetic but plausible, and the West Java model simplifies a complex regulatory process into a few action types. The paper does not forecast actual outcomes for either place. It shows which kinds of policy are robust and which can fail badly when the lever changes. Natural next steps are richer regional data and hybrid exact and learned solvers that scale to more regions [1].

I find the result useful well beyond energy modelling. Before borrowing a policy idea that worked elsewhere, ask **who holds the lever there, and who holds it here**.

## References

- [1] R. Kinnarkar, M. M. Arief, Y. P. Akhra and D. Arla, "Comparing Socially-Equitable Renewable Energy Budget Allocation MDP Policies in Mature and Emerging Economies," accepted at _2026 IEEE International Conference on Industrial Engineering and Engineering Management (IEEM)_; preprint arXiv:2607.10201, 2026. [doi:10.48550/arXiv.2607.10201](https://doi.org/10.48550/arXiv.2607.10201)
- [2] W. Chen, R. Zhu and J. Chen, "Impact of unit carbon quota mechanism on clean energy investment strategies: A biform game analysis," _IEEE Transactions on Engineering Management_, vol. 73, pp. 2924–2938, 2026.
- [3] J. Gao, G. Hua and B. Huo, "Green finance policies for mitigating energy accessibility inadequacies in China," _IEEE Transactions on Engineering Management_, vol. 72, pp. 2381–2391, 2025.
- [4] J. Xie and B. Lin, "Government guidance funds and total factor productivity in renewable energy enterprises," _IEEE Transactions on Engineering Management_, vol. 73, pp. 962–973, 2026.
