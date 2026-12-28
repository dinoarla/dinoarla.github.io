---
title: "Six policies, eight cities: what wins when the planner builds"
author_id: dino-arla
date: 2026-12-28 18:40:00 +0700
description: "Value iteration reaches 66% renewables and cuts the underserved low-income population by 96% against a random baseline. Part 2: the policies we compared, and the US case."
categories: energy-transition
tags: [energy-equity, markov-decision-process, value-iteration, mcts]
series: mdp-equity
part: 2
thumbnail: assets/img/journal/covers/mdp-equity-2.jpg
lang: en
---

Part 1 set up the problem: a planner allocating a renewable-energy budget step by step, with equity written into the reward. This part introduces the policies we compared and the first case, where the planner **builds**.

## Six ways to decide

Every policy runs behind one **problem-agnostic interface** (valid actions, transitions, reward), so the identical solver code runs on both cases [1]. That is important for a fair comparison.

**Baselines and heuristics**

- **Random:** a valid action chosen at random. A floor to compare against.
- **Equity-Greedy:** at each step, do whatever most reduces the priority group's shortfall right now.
- **Market-Greedy:** at each step, take the cheapest, easiest win. This is the naive "chase the market" rule.

**Planners that look ahead**

- **Value Iteration:** exact dynamic programming [2], used in a receding-horizon way: plan ahead, act, then re-plan.
- **MCTS:** Monte Carlo tree search with random rollouts and UCT selection [3].
- **Equity-MCTS:** the same search, with an equity-biased rollout and tree prior.

Each policy was evaluated over **30 seeded replications**.

## Case 1: eight US cities

The first case uses **eight major US cities**: Atlanta, New York, Houston, Phoenix, Denver, Memphis, Seattle and San Antonio. They were chosen for their range of demographics, incomes and energy mixes. A city counts as low-income if at least 25% of its population is low-income. One caveat matters for reading the results: the data are **synthetic but plausible**, constructed to resemble these cities rather than taken from their utilities [1].

The planner starts with a **$3,000M budget** and makes **20 sequential decisions**:

| Parameter | Value |
| --------- | ----- |
| Add renewable / non-renewable | $180M / $120M |
| Remove renewable / non-renewable | $120M / $180M |
| Operating cost, renewable / non-renewable | $8–14 / $35–48 per MWh |
| Capacity per action | 10 GW |
| Discount factor | 0.95 |
| Reward weights (cost, equity, renewables) | −0.02, 200, 80 |

## Results

{% include figure.liquid path="assets/img/journal/mdp-equity/policy-comparison.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Policy comparison. Left (blue): the US case; right (orange): West Java. Top: average reward. Bottom: priority-group population left underserved. Error bars are one standard deviation over 30 replications. Figure from [1]." %}

| Policy | Reward | Renewable share | Low-income population underserved |
| ------ | ------ | --------------- | --------------------------------- |
| **Value Iteration** | **4319 ± 64** | 66.3% | **0.22M** |
| Equity-MCTS | 3960 ± 89 | 50.5% | 1.62M |
| MCTS | 3933 ± 86 | 43.2% | 1.29M |
| Equity-Greedy | 3921 ± 68 | 67.5% | 0.53M |
| Market-Greedy | 3344 ± 59 | 24.0% | 0.47M |
| Random | 2439 ± 353 | 45.9% | 5.61M |

Three things stand out [1].

- **Value iteration wins on both reward and equity.** It reaches **66% renewable penetration** and leaves only **0.22 million** low-income residents underserved. That is **96% fewer** than the random baseline's 5.61 million.
- **Equity and efficiency did not pull against each other here.** The policy with the best overall reward is also the most equitable. That challenges the common assumption that serving the underserved must cost efficiency. It matches evidence that well-targeted finance can widen access without hurting productivity [4], [5].
- **Market-Greedy is weak but not disastrous.** It earns the lowest reward of any non-random policy and the lowest renewable share (24%). By coincidence, it leaves few people underserved (0.47M). In this setting the largest raw deficits happen to sit in the low-income cities, so chasing the biggest gap also helps them.

That coincidence turns out to be the key to the whole paper. In the US case, chasing the market and serving the underserved point in roughly the same direction. Part 3 shows what happens when they do not.

## References

- [1] R. Kinnarkar, M. M. Arief, Y. P. Akhra and D. Arla, "Comparing Socially-Equitable Renewable Energy Budget Allocation MDP Policies in Mature and Emerging Economies," accepted at _2026 IEEE International Conference on Industrial Engineering and Engineering Management (IEEM)_; preprint arXiv:2607.10201, 2026. [doi:10.48550/arXiv.2607.10201](https://doi.org/10.48550/arXiv.2607.10201)
- [2] R. Bellman, _Dynamic Programming_. Princeton University Press, 1957.
- [3] C. B. Browne et al., "A Survey of Monte Carlo Tree Search Methods," _IEEE Transactions on Computational Intelligence and AI in Games_, vol. 4, no. 1, pp. 1–43, 2012. [doi:10.1109/TCIAIG.2012.2186810](https://doi.org/10.1109/TCIAIG.2012.2186810)
- [4] J. Gao, G. Hua and B. Huo, "Green finance policies for mitigating energy accessibility inadequacies in China," _IEEE Transactions on Engineering Management_, vol. 72, pp. 2381–2391, 2025.
- [5] J. Xie and B. Lin, "Government guidance funds and total factor productivity in renewable energy enterprises," _IEEE Transactions on Engineering Management_, vol. 73, pp. 962–973, 2026.
