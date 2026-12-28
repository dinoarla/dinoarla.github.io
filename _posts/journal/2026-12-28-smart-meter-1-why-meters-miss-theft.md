---
title: "Why a conventional meter cannot see theft"
author_id: dino-arla
date: 2026-12-28 18:00:00 +0700
description: "PLN serves more than 89 million customers, and part of its losses happen at the meter. Part 1 of a short series on a smart meter designed to detect theft by comparing the customer with the network."
categories: grid-distribution
tags: [smart-meter, non-technical-losses, electricity-theft, metering]
series: smart-meter
part: 1
thumbnail: assets/img/journal/covers/smart-meter-1.jpg
lang: en
---

Indonesia reached an electrification ratio of **99.74%** by October 2023, with more than **89.1 million customers** [1], [2]. Delivering electricity to all of them means energy is lost along the way, and not all of the loss is physics.

## Two kinds of loss

Distribution losses are the difference between the energy that enters a distribution network and the energy that is billed [2], [3]:

- **Technical losses** come from the network itself: cable length, and transformers that run overloaded or underloaded.
- **Non-technical losses** come from people and processes: inaccurate meters, and electricity taken by connecting directly to a cable without going through a meter.

The second kind is the one a better meter can help with. It is also the one that a typical meter, by design, cannot see.

## What PLN's meters can and cannot do

PLN serves customers through two systems [2]:

- **Postpaid.** The customer pays at the end of the month. Most postpaid meters are read **manually**: someone visits each meter and records the reading [4]. Larger three-phase customers (above 6,600 VA) use **automatic meter reading (AMR)**, where a modem, usually over 2G because of coverage, sends the readings.
- **Prepaid.** The customer buys a token, enters it, and uses electricity until the credit runs out.

All of these share one limitation. **Each meter only knows about itself.** It measures what flows through it. Energy that bypasses the meter never reaches it, so the meter has nothing to report. A meter can also be physically moved, and nothing in the system notices.

The conventional distribution network has a second gap. The distribution substation, where 20 kV is stepped down to 220 V and split into many feeders, usually **has no kWh meter of its own**. So there is no independent measurement of how much energy entered each low-voltage area. The substation and the customer meters downstream are never compared [2].

## The idea

If you know how much energy entered a low-voltage area, and how much all the customer meters in that area recorded, the difference is the loss in that area. Part of it is technical and fairly predictable. A large or growing gap points to where energy is being taken without being measured.

That is the design that Muhamad Hidayah Sidiq, Sutan Hafif Fadliqaf, Qashtalani Haramaini and I proposed at IEEE ICT-PEP 2024 [2]. The proposal has three parts:

- **customer meters** that measure accurately and report in near real time;
- a **meter and local server at the distribution substation**;
- a comparison between the two, area by area.

Part 2 describes the hardware and the architecture. It is a design paper: it sets out the components and how they connect, and leaves a field trial for later work. I will be clear about that as we go.

## References

- [1] Ministry of Energy and Mineral Resources of Indonesia, "Paparkan Capaian 2023, Menteri ESDM Klaim Peningkatan Rasio Elektrifikasi," 2023. [Online](https://www.esdm.go.id/en/berita-unit/directorate-general-of-electricity/paparkan-capaian-2023-menteri-esdm-klaim-peningkatan-rasio-elektrifikasi)
- [2] M. H. Sidiq, D. Arla, S. H. Fadliqaf and Q. Haramaini, "Anti Theft Power Smart Metering System," in _2024 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2024, pp. 287–290. [doi:10.1109/ICT-PEP63827.2024.10732892](https://doi.org/10.1109/ICT-PEP63827.2024.10732892)
- [3] S. Visalatchi et al., "Smart Energy Metering and Power Theft Control," in _2017 IEEE International Conference for Convergence in Technology (I2CT)_, IEEE, 2017.
- [4] N. S. Zivic, O. Ur-Rehman and C. Ruland, "Evolution of Smart Metering Systems," in _2015 23rd Telecommunications Forum (TELFOR)_, IEEE, 2015.
