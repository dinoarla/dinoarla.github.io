---
title: "Inside the AQORTA station: sensors, a microcontroller and the sun"
author_id: dino-arla
date: 2026-12-28 19:00:00 +0700
description: "Four low-cost sensors, an 8-bit microcontroller, an Ethernet chip and a 12 V solar supply on a 2.5 m pole. Part 2 of the AQORTA series: the hardware, part by part."
categories: data-ai
tags: [air-quality, iot, embedded-systems, solar-power, patent]
series: aqorta
part: 2
thumbnail: assets/img/journal/covers/aqorta-2.jpg
lang: en
---

Part 1 explained why live air-quality data matters. This part opens the station. The patent describes the hardware in **eight parts**: the solar power system, the microcontroller, the network interface, four sensor interfaces, and the data link to the web server [1].

{% include figure.liquid path="assets/img/journal/aqorta/system.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The AQORTA telemetry system: a 12 V solar panel and battery with a charge controller, the ATmega328P microcontroller, four sensors, the ENC28J60 network chip, and data transmission to a web server and the user interface. Figure from the patent [1]." %}

## The sensors

Each parameter has its own low-cost sensor [1]:

| Parameter | Sensor |
| --------- | ------ |
| Carbon monoxide (CO) | MQ7 |
| Ozone (O₃) | MQ131 |
| Noise | KY-038 |
| Temperature and humidity | DHT11 |

This combination is what sets AQORTA apart from the earlier systems the patent compares it with. Most of those measured only CO, or CO plus noise. AQORTA covers **two pollutant gases, noise and weather conditions** in one station [1], [2].

## The brain and the network link

At the centre is an **AVR ATmega328P**, an 8-bit microcontroller (the same family used in Arduino boards). It runs at 16 MHz from an external crystal with 22 pF capacitors, within the 8–16 MHz range given in its datasheet [1].

Two practical design choices make the board easy to work with:

- A **USB-to-serial converter** connects the microcontroller to a laptop for communication and programming.
- A **USBasploader bootloader** lets the board be programmed directly over USB from the Arduino IDE, with no separate in-system programmer [1].

For the internet connection, the station uses a **Microchip ENC28J60** Ethernet controller wired to the microcontroller. It sends each reading to the web server [1].

## Power from the sun

The station has to work outdoors, away from mains power, so it runs on its own **solar power system** [1]:

- a **solar panel** and a **12 V DC battery** (aki), managed by a **solar charge controller**, which regulates the charging current from the panel to the battery and the supply from the battery to the load;
- an **LM2596 regulator** to bring the 12 V down to the **5 V** the microcontroller needs.

Over a full day, the hardware consumed **78.49 Wh** in testing [1]. That is an average of about 3.3 W, a modest load for a small panel and battery.

## The housing

The patent designs the station for a **traffic-light junction**, so it has to survive weather and traffic [1]:

- a pole with a total height of **2.5 m**;
- a solar panel tilted at **45°**, with an adjustable angle;
- the microcontroller, sensors, battery, charge controller and other parts inside a **0.4 × 0.3 m** panel box, with a display and a power-source indicator on the front.

{% include figure.liquid path="assets/img/journal/aqorta/station.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="Dimensions of the station housing: (a) front view with the 2.5 m pole, panel box and solar panel; (b) side view showing the 45° panel tilt. Figure from the patent [1]." %}

Every part here is cheap and widely available. That is deliberate: a city would need many stations, not one, to map air quality street by street. Part 3 covers the software that turns these readings into something people can use, and how accurate the readings were.

## References

- [1] F. Hadary, D. Arla, S. Rezeki, D. Jati and R. M. Rustamaji, "AQORTA (Air Quality and Noise Real Time Data Acquisition): Sistem Telemetri Kualitas Udara dan Kebisingan Terintegrasi Solar Power System," Indonesian Patent IDP000108127, granted 2026. [Patent description (PDF)](/assets/pdf/dino-arla-deskripsi-paten-aqorta.pdf)
- [2] S. Brienza, A. Galli, G. Anastasi and P. Bruschi, "A Low-Cost Sensing System for Cooperative Air Quality Monitoring in Urban Areas," _Sensors_, vol. 15, no. 6, pp. 12242–12259, 2015. [doi:10.3390/s150612242](https://doi.org/10.3390/s150612242)
