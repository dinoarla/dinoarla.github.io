---
title: "Inside the anti-theft smart meter: chips, GPS and a server at the substation"
author_id: dino-arla
date: 2026-12-28 18:15:00 +0700
description: "A 32-bit microcontroller, a metering IC, a GPRS module with GPS, and a local server at the substation. Part 2: how the proposed meter works, and what has to happen before it can be deployed."
categories: grid-distribution
tags: [smart-meter, embedded-systems, gprs, non-technical-losses]
series: smart-meter
part: 2
thumbnail: assets/img/journal/covers/smart-meter-2.jpg
lang: en
---

Part 1 described the gap: customer meters only see themselves, and the substation feeding them has no meter at all. This part walks through the design we proposed to close that gap [1].

{% include figure.liquid path="assets/img/journal/smart-meter/architecture.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The proposed architecture: customer meters report over GPRS to a local server with its own kWh meter at the distribution substation, which compares the two and passes data on. Diagram based on [1]." %}

## 1. The brain: a 32-bit microcontroller

The meter is built around an **STM32F103C8T6**, a 32-bit ARM microcontroller in a 48-pin package that fits on a compact board [1]. Compared with common 8-bit chips it has a faster clock, more memory and more input/output, which leaves room for communication and protection tasks alongside metering [2].

Two features are useful for a meter in particular:

- a **low-power mode** at 1.8 V, so the chip can keep standby functions running when the line goes down;
- an **internal real-time clock**, so every reading can be time-stamped without an extra clock chip.

## 2. The measurement: a dedicated metering IC

The actual measuring is done by an **STPM10**, a metering IC from STMicroelectronics designed for high-accuracy single-phase energy measurement [3]. It measures line voltage and current and computes **active and reactive energy, RMS values and frequency**. Current is sensed with a shunt and voltage with a resistor divider.

The chip computes active power by combining the voltage and current signals in a way that cancels the oscillating part of instantaneous power. What remains is the average value V·I·cos φ / 2, in peak terms [1], [3]. The microcontroller reads the results over **SPI**. A three-phase customer needs **three STPM10s** on the same bus, with the microcontroller selecting each one in turn [1].

## 3. The link: GPRS with GPS

To report its readings, the meter uses an **Ai Thinker A9** module. It sends data over GSM/GPRS on four bands (800/900/1800/1900 MHz) and is driven by AT commands over a serial interface [1], [4]. 2G remains the practical choice because 4G coverage is still patchy in parts of Indonesia [1].

The module also has **GPS**, and that matters for theft. The meter records its location when it is installed. If the meter is later moved, for example taken to another building, its position changes and the system raises an **alarm** [1].

## 4. Protection: an automatic breaker

The meter needs to disconnect when something goes wrong: overvoltage, overcurrent or usage beyond a limit. Besides a standard miniature circuit breaker, the design uses a **TRIAC** as an electronic switch. It switches fast, does not arc, and can be triggered by a small gate current from the control circuit [1], [5].

## 5. The substation: a local server with its own meter

This is the part that turns a better meter into an anti-theft system. At each **distribution substation**, the design places a **kWh meter and a local server**. The server [1]:

- collects data from every customer meter in its area, which cuts the volume sent to the main server;
- measures the energy entering the area, and compares it with the sum of customer readings;
- uses its own GPS and GPRS for location and communication.

That differs from earlier GSM meter-reading systems, where each meter reports straight to a central server and nothing is measured at the substation [6]. The local server makes the comparison between energy in and energy billed possible, area by area, in near real time. As a side benefit, the grid can notify customers through the same link before planned maintenance.

## What has to happen next

To be clear about the status: the paper proposes and specifies the system. It does not yet report a field trial, so it makes **no claim about how much theft it detects**. Before deployment, the obvious steps are:

- **build and calibrate a prototype** against a reference meter, to confirm the accuracy the metering IC promises in practice;
- **pilot it in one substation area**, and compare the area's energy balance with inspection results;
- **set alarm thresholds** that separate normal technical losses from suspicious gaps;
- **test communication and security** at scale, including tamper resistance and data integrity.

The core idea is simple and, I think, durable. You catch theft more easily when the network can **check itself**: compare what went in with what was billed, in the same place and at the same time. The data-driven side of that, deciding which customers to inspect, is the subject of a separate series on this journal.

## References

- [1] M. H. Sidiq, D. Arla, S. H. Fadliqaf and Q. Haramaini, "Anti Theft Power Smart Metering System," in _2024 International Conference on Technology and Policy in Energy and Electric Power (ICT-PEP)_, IEEE, 2024, pp. 287–290. [doi:10.1109/ICT-PEP63827.2024.10732892](https://doi.org/10.1109/ICT-PEP63827.2024.10732892)
- [2] G. Gridling and B. Weiss, _Introduction to Microcontrollers_. Vienna University of Technology, 2007.
- [3] STMicroelectronics, "STPM10: Programmable single phase energy metering IC with tamper detection," datasheet, 2011.
- [4] Ai-Thinker Inc., "GPRS Series Module User Manual, Version 1.7," Shenzhen, 2019.
- [5] ON Semiconductor, "Thyristor Theory and Design Considerations," handbook, 2006.
- [6] R. Tan Hean Gay et al., "Automatic Power Meter Reading System Using GSM Network," in _Proc. 8th International Power Engineering Conference (IPEC 2007)_, IEEE, Singapore, 2007, pp. 465–469.
