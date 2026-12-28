---
layout: default
permalink: /journal/series/
title: Series
description: "Lustrous series: each research paper explained in a few short articles, from the data to the conclusions."
og_image: https://dinoarla.com/assets/img/og/series/index.jpg
nav: false
---

<div class="post ss">
  <div class="header-bar-v2">
    <p class="header-eyebrow"><span class="lx-mark">lustrous</span></p>
    <h1>Series</h1>
    <h2>Each paper, explained in a few short reads.</h2>
  </div>
  {% assign sp = site.pages | where: 'layout', 'series' | sort: 'title' %}
  <div class="ss-grid">
    {% for s in sp %}
      {% assign parts = site.posts | where: 'series', s.series_key | sort: 'part' %}
      {% assign first = parts | first %}
      {% if first %}
        {% include author_lookup.liquid post=first %}
        <a class="ss-card" href="{{ s.url | relative_url }}">
          <span class="ss-thumb">{% if first.thumbnail %}<img src="{{ first.thumbnail | relative_url }}" alt="" loading="lazy">{% endif %}</span>
          <span class="ss-body">
            <span class="ss-part">{{ parts.size }} parts · {{ author_doc.name }}</span>
            <span class="ss-title">{{ site.data.series[s.series_key].title }}</span>
            <span class="ss-sum">{{ s.description }}</span>
          </span>
        </a>
      {% endif %}
    {% endfor %}
  </div>
</div>
