---
og_image: https://dinoarla.com/assets/img/og/publications.jpg
layout: default
permalink: /publications/
title: Publications
title_id: Publikasi
permalink_id: /id/publications/
lang: en
nav: true
nav_order: 1
description: "Peer-reviewed research in machine learning and smart grid analytics."
---

<!-- _pages/publications.md -->

<div class="publications" id="pub-container">

  <div class="header-bar-v2">
    <p class="header-eyebrow">Research</p>
    <h1>Publications</h1>
    <h2>Peer-reviewed research in machine learning and smart grid analytics.</h2>
  </div>

{% bibliography --query @*[abbr!=PLN Innovation]* %}

</div>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
