---
og_image: https://dinoarla.com/assets/img/og/publications.jpg
layout: default
permalink: /id/publications/
title: Publikasi
lang: id
nav: false
description: "Riset peer-reviewed di bidang machine learning dan analitik smart grid."
---

<div class="publications" id="pub-container">

  <div class="header-bar-v2">
    <p class="header-eyebrow">Riset</p>
    <h1>Publikasi</h1>
    <h2>Riset peer-reviewed di bidang machine learning dan analitik smart grid.</h2>
  </div>

{% bibliography --query @*[abbr!=PLN Innovation]* %}

</div>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
