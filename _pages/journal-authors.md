---
og_image: https://dinoarla.com/assets/img/og/journal-writers.jpg
layout: default
permalink: /journal/authors/
title: Writers
description: The engineers, researchers and friends who write Energy Atlas Journal.
nav: false
---

<div class="post">
<div class="header-bar-v2">
  <p class="header-eyebrow">Energy Atlas Journal</p>
  <h1>Writers</h1>
  <h2>The engineers, researchers and friends behind the journal.</h2>
</div>

<div class="atl-writers-intro">
  <p>Energy Atlas Journal is written by people who work on energy every day: at power plants, on the grid, in control rooms, in research labs. Each writer brings a different corner of the field. Get to know them.</p>
</div>

{% assign editors = site.authors | where: 'slug', 'dino-arla' %}
{% assign others = site.authors | where_exp: 'a', 'a.slug != "dino-arla"' | sort: 'name' %}
<div class="atl-writers">
  {% for a in editors %}{% include author_tile.liquid a=a %}{% endfor %}
  {% for a in others %}{% include author_tile.liquid a=a %}{% endfor %}
  <a class="atl-writer is-join" href="{{ '/journal/write/' | relative_url }}">
    <span class="atl-avatar is-initials is-plus" style="width:72px;height:72px" aria-hidden="true">+</span>
    <span class="atl-writer-name">Your name here</span>
    <span class="atl-writer-role">Share what you know about energy. Write with us &rarr;</span>
  </a>
</div>
</div>
