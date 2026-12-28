---
title: "From sensor to smartphone: AQORTA's software and how accurate it was"
author_id: dino-arla
date: 2026-12-28 19:05:00 +0700
description: "A MySQL database, a web dashboard, an Android app and a map, plus test errors of 1–3 ppm for CO and 1–6 dB for noise. Part 3 of the AQORTA series: the software, the accuracy tests and the limits."
categories: data-ai
tags: [air-quality, iot, dashboard, sensor-accuracy, patent]
series: aqorta
part: 3
thumbnail: assets/img/journal/covers/aqorta-3.jpg
lang: en
---

A sensor station is only useful if its data reaches someone. Part 2 covered the hardware. This part follows a reading from the sensor to a phone screen, and then looks at how close those readings came to proper instruments.

## Two layers of software

The patent splits the software into two parts [1].

**On the microcontroller.** The firmware is written in the **Arduino IDE** using five libraries: Ethernet, MQ7, MQ131, KY038 and DHT11. The program follows the usual three stages: **initialisation, setup and loop**. In the loop it reads every sensor and sends the values to the server.

**On the user side.** Every reading is stored in a **MySQL database** on a web server. From there it reaches people through two interfaces:

- a **website**, developed with Sublime Text and tested on a local XAMPP (Apache) server, so no paid hosting was needed during development;
- an **Android app** built with the **Ionic Cordova** framework, which turns web technology into a mobile app.

{% include figure.liquid path="assets/img/journal/aqorta/software.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="How the software fits together: Arduino libraries and IDE for the station firmware, and the website and Android interfaces that read from the server. Figure from the patent [1]." %}

Both interfaces show the data **in real time** as **gauges, charts, tables** and a **Google Maps** view that places each station on the map [1].

{% include figure.liquid path="assets/img/journal/aqorta/dashboard.jpg" class="img-fluid rounded z-depth-1" zoomable=true caption="The AQORTA dashboard on laptop, tablet and phone: live gauges for temperature, humidity and CO, with history charts. Figure from the patent [1]." %}

This is the part that answers the problem from Part 1. People no longer have to go to a fixed ISPU display. The information comes to them.

## How accurate were the sensors?

Low-cost sensors are only worth deploying if their readings are close enough to reference instruments. In testing, AQORTA's readings were compared with a measuring instrument for each parameter [1]:

| Sensor | Parameter | Smallest error | Largest error |
| ------ | --------- | -------------- | ------------- |
| MQ7 | CO | 1 ppm | 3 ppm |
| KY-038 | Noise | 1 dB | 6 dB |
| DHT11 | Temperature | 0.1 °C | 0.8 °C |
| DHT11 | Humidity | 1% | 1% |

**Ozone was not compared.** An ozone meter was too expensive for the project, so the MQ131 readings have no reference check yet [1].

Overall, the hardware and software both worked as designed, and the station ran on its own solar supply at **78.49 Wh per day** [1].

## Reading these results honestly

These numbers are promising for a low-cost system, but they need context.

- **The comparison was a test, not a long deployment.** Low-cost gas sensors, including the MQ series, drift with age, temperature and humidity. The research literature on low-cost sensing stresses regular recalibration against reference stations [2].
- **Noise error of up to 6 dB is significant.** A 6 dB difference is a large change in sound level. The KY-038 is a basic sound sensor. A calibrated microphone module would be the natural upgrade if noise limits are to be enforced.
- **Ozone still needs validation.** Until the MQ131 is checked against a reference, ozone readings should be treated as indicative only.

None of this weakens the core idea. It sets out what a city deployment would need: a network of stations, **periodic calibration** against an official ISPU station, and clear labels on which readings are indicative and which are validated.

## What AQORTA shows

What I value most in AQORTA is the combination of features, not any single part. Solar power removes the need for mains wiring. Several pollutants and noise come from one box. An internet link feeds a database instead of a single display, and the readings reach the public's phones. Each of these exists elsewhere. Putting them together in a cheap, self-powered station is what made it patentable, and useful.

## References

- [1] F. Hadary, D. Arla, S. Rezeki, D. Jati and R. M. Rustamaji, "AQORTA (Air Quality and Noise Real Time Data Acquisition): Sistem Telemetri Kualitas Udara dan Kebisingan Terintegrasi Solar Power System," Indonesian Patent IDP000108127, granted 2026. [Patent description (PDF)](/assets/pdf/dino-arla-deskripsi-paten-aqorta.pdf)
- [2] P. Kumar et al., "The rise of low-cost sensing for managing air pollution in cities," _Environment International_, vol. 75, pp. 199–205, 2015. [doi:10.1016/j.envint.2014.11.019](https://doi.org/10.1016/j.envint.2014.11.019)
