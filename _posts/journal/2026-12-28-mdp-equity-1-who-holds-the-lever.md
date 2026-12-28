---
title: "A fair energy transition depends on who holds the lever"
author_id: dino-arla
date: 2026-12-28 18:30:00 +0700
description: "In the US the government can build generation; in Indonesia it mostly steers private investors. Part 1 of a series on modelling equitable renewable-energy budgets as a sequential decision problem."
categories: energy-transition
tags: [energy-equity, markov-decision-process, renewable-energy, policy]
series: mdp-equity
part: 1
thumbnail: assets/img/journal/covers/mdp-equity-1.jpg
lang: en
---

The energy transition is usually described as a technical challenge: adding wind and solar to grids designed for fossil plants. It is also a social one. The burdens of an unreliable or expensive grid do not fall evenly.

- In the United States, households in poverty spend **more than twice** the average share of income on energy [2].
- After major storms, communities that rank lower on the CDC social vulnerability index **wait significantly longer** for power to return [3], [4].
- Renewable investment has surged while grid funding has lagged, leaving thousands of gigawatts of projects **waiting to connect** [1].

Yet most planning tools optimise cost and reliability, and treat equity as something to check afterwards. In a paper accepted at IEEE IEEM 2026 [5], Riya Kinnarkar (University of Pennsylvania), Mansur M. Arief (KFUPM), Yan Pratama Akhra (ITS) and I asked what happens if equity is written **into the planner's objective** from the start.

## The lever is different in different economies

The central observation of the paper is simple. The tools a public planner actually has **depend on the kind of economy**.

- **In a mature economy such as the US**, a public planner can largely **build**: finance and construct generation directly under a capital budget.
- **In an emerging economy such as Indonesia**, most renewable capacity is built by **private developers** and independent power producers that sell to the state utility, PLN. The government's lever is not construction but **incentives and quotas** that steer where private capital goes [5], [6], [7].

A planning model, and the policy lessons drawn from it, may not survive that change. A rule that works when the planner builds may fail when the planner can only incentivise. To test that, you need the same model and the same solvers applied to both settings.

## Writing it as a Markov decision process

Budget allocation is **sequential**. Each decision changes the budget, the capacity in each region, and therefore what makes sense next. Demand is **uncertain**. Those two features make a **Markov decision process (MDP)** a natural framework [8], [9]. An MDP has:

- **State:** the remaining budget, and for each region its demand, renewable and non-renewable supply, population, and whether it is a priority group (low-income in the US, low-access in West Java).
- **Actions:** in the US case, add or remove renewable or non-renewable capacity in one region, or do nothing. In the West Java case, the actions change (Part 3).
- **Transitions:** capacity and budget update deterministically. Demand in every region is **redrawn from a normal distribution at each step**, so the planner commits capacity before it knows the demand and must be robust to fluctuation.
- **Reward:** a weighted sum of three goals: **cost** (a small negative weight on spending), **equity** (population-weighted coverage served in priority regions) and **decarbonisation** (population-weighted renewable coverage).

Two details of the reward matter. Rewarding **coverage served**, rather than penalising shortfall, keeps the objective positive without changing which policy wins. And charging the budget when money is spent, rather than rewarding unspent budget, stops the model from learning to "do nothing and keep the cash" [5].

## The plan for this series

1. **Who holds the lever** (this article)
2. **Six policies, eight US cities**: what wins when the planner builds
3. **West Java**: when the planner incentivises, and a heuristic that fails badly

## References

- [1] International Energy Agency, "Electricity Grids and Secure Energy Transitions," Special Report, Paris, 2023.
- [2] Pearl Certification and Elevate, "Understanding the gap: America's community-based disparities in energy efficiency," _BPA Journal_, Feb. 2024.
- [3] C. Ji and S. C. Ganz, "Power outages leave poor communities in the dark longer," _Governing_, Feb. 2024.
- [4] N. Coleman et al., "Energy inequality in climate hazards: empirical evidence of social and spatial disparities in managed and hazard-induced power outages," _Sustainable Cities and Society_, vol. 92, p. 104491, 2023. [doi:10.1016/j.scs.2023.104491](https://doi.org/10.1016/j.scs.2023.104491)
- [5] R. Kinnarkar, M. M. Arief, Y. P. Akhra and D. Arla, "Comparing Socially-Equitable Renewable Energy Budget Allocation MDP Policies in Mature and Emerging Economies," accepted at _2026 IEEE International Conference on Industrial Engineering and Engineering Management (IEEM)_; preprint arXiv:2607.10201, 2026. [doi:10.48550/arXiv.2607.10201](https://doi.org/10.48550/arXiv.2607.10201)
- [6] J. Gao, G. Hua and B. Huo, "Green finance policies for mitigating energy accessibility inadequacies in China," _IEEE Transactions on Engineering Management_, vol. 72, pp. 2381–2391, 2025.
- [7] J. Xie and B. Lin, "Government guidance funds and total factor productivity in renewable energy enterprises," _IEEE Transactions on Engineering Management_, vol. 73, pp. 962–973, 2026.
- [8] R. Bellman, _Dynamic Programming_. Princeton University Press, 1957.
- [9] C. B. Browne et al., "A Survey of Monte Carlo Tree Search Methods," _IEEE Transactions on Computational Intelligence and AI in Games_, vol. 4, no. 1, pp. 1–43, 2012. [doi:10.1109/TCIAIG.2012.2186810](https://doi.org/10.1109/TCIAIG.2012.2186810)
