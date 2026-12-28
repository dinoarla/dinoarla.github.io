---
title: "Why a city needs air-quality data in real time"
author_id: dino-arla
date: 2026-12-28 18:55:00 +0700
description: "Indonesia publishes an air pollution index, but the displays are few and often down. Part 1 of a series on AQORTA, a patented solar-powered station that measures air quality and noise and streams it live."
categories: data-ai
tags: [air-quality, iot, telemetry, noise, patent]
series: aqorta
part: 1
thumbnail: assets/img/journal/covers/aqorta-1.jpg
lang: en
---

Air quality is a public-health problem first. The patent behind this series opens with a WHO estimate: in 2012, about **7 million deaths** worldwide were linked to air pollution, with the Western Pacific and Southeast Asia the hardest hit. Respiratory and related diseases such as ischaemic heart disease, stroke, chronic obstructive pulmonary disease, acute respiratory infections and lung cancer ranked among the **ten leading causes of death** that year [1].

Indonesia has its own sources on top of the global ones [1]:

- **Land fires.** Clearing land by burning is still common, and the law allows farmers to burn up to 2 hectares with local permission. Burning is cheap, the ash acts as fertiliser, and it clears pests and competing shrubs. It also fills the air with smoke.
- **Vehicles.** Indonesia had about **121.39 million motor vehicles in 2015**, growing at around **6.4% a year**. Exhaust is one of the main sources of urban air pollution [2].

## The information gap

Indonesian regulation already requires air-quality information to reach the public. Under Government Regulation No. 41 of 1999, cities publish an **Air Pollution Standard Index (ISPU)**, and the same regulation sets limits for vehicle noise [1], [3].

In practice, the patent describes two problems [1]:

- ISPU displays **often fail** and do not show information periodically, accurately or in real time.
- The displays stand at **a few fixed locations**. To read one, you have to go there.

So the data exists, at least in principle, but it does not reach people when and where they need it.

## How others have measured air quality

The patent reviews the main alternatives, and each has a catch [1]:

- **Mobile laboratories** have been used, for example, along Beijing's roads during the 2008 Olympics, and on a busy 2.3 km² area of Somerville, Massachusetts carrying 150,000 vehicles a day. They are accurate, but expensive to buy and run, and their data is not shown to the public in real time [2].
- **Drones (UAVs)** can stream measurements live, but they need a pilot and cannot fly continuously because of battery limits.
- **SMS gateway systems** send readings by text message. They have delays, clumsy interfaces and higher running costs than internet links.
- **Internet-connected sensor stations** built around low-cost sensors and microcontrollers are the most practical option for continuous outdoor monitoring [2], [4]. Most of them, though, measure only one or two pollutants, or depend on mains or battery power.

## What AQORTA set out to do

**AQORTA** (Air Quality and Noise Real-Time Data Acquisition) is a telemetry system that combines all of these needs in one station. Its inventors are Ferry Hadary, me, Sri Rezeki, Dian Jati and R. M. Rustamaji. It was granted Indonesian patent **IDP000108127** [1], and the work also appears in a book on IoT-based air-quality measurement [5].

The station:

- measures **carbon monoxide (CO), ozone (O₃), noise, temperature and humidity**;
- runs on **solar power with a battery**, so it can stand anywhere outdoors, such as at a traffic-light junction;
- sends every reading to a **MySQL database** over the internet;
- shows the data live on a **website and an Android app**, as gauges, charts, tables and a Google Maps view.

The idea is simple: put a small, self-powered station where the pollution is, and put its readings on people's phones.

## The rest of this series

1. **Why a city needs air-quality data in real time** (this article)
2. **Inside the station**: sensors, microcontroller and solar power
3. **From sensor to smartphone**: the software, the accuracy tests and the limits

## References

- [1] F. Hadary, D. Arla, S. Rezeki, D. Jati and R. M. Rustamaji, "AQORTA (Air Quality and Noise Real Time Data Acquisition): Sistem Telemetri Kualitas Udara dan Kebisingan Terintegrasi Solar Power System," Indonesian Patent IDP000108127, granted 2026. [Patent description (PDF)](/assets/pdf/dino-arla-deskripsi-paten-aqorta.pdf)
- [2] P. Kumar et al., "The rise of low-cost sensing for managing air pollution in cities," _Environment International_, vol. 75, pp. 199–205, 2015. [doi:10.1016/j.envint.2014.11.019](https://doi.org/10.1016/j.envint.2014.11.019)
- [3] Government of the Republic of Indonesia, Government Regulation No. 41 of 1999 on Air Pollution Control (Peraturan Pemerintah No. 41 Tahun 1999 tentang Pengendalian Pencemaran Udara).
- [4] S. Brienza, A. Galli, G. Anastasi and P. Bruschi, "A Low-Cost Sensing System for Cooperative Air Quality Monitoring in Urban Areas," _Sensors_, vol. 15, no. 6, pp. 12242–12259, 2015. [doi:10.3390/s150612242](https://doi.org/10.3390/s150612242)
- [5] F. Hadary, S. Rezeki, D. Jati, D. Arla and W. Setyawan, _Inovasi Sistem Pengukuran Kualitas Udara Terintegrasi Solar Power System Berbasis Internet of Things (IoT)_. Literasi Nusantara, 2023.
