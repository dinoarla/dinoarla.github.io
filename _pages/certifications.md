---
og_image: https://dinoarla.com/assets/img/og/certifications.jpg
layout: default
permalink: /certifications/
title: Certifications
lang: en
nav: false
nav_order: 4.5
description: "Certifications and training credentials from PT PLN (Persero), professional certification bodies, and online courses."
---

<!-- _pages/certifications.md -->

<div class="header-bar-v2">
  <p class="header-eyebrow">Professional Training and Certification</p>
  <h1>Certifications</h1>
  <h2>{{ site.data.certificates.size }} certifications and training credentials from PT PLN (Persero), professional certification bodies, and online learning platforms.</h2>
</div>

<div class="cert-wall" id="cert-container">
  {% assign category_order = "Professional Competency Certification|Metering and Revenue Protection|Risk, Fraud and Data Governance|Data, AI and Research Skills|Power Systems Planning and Asset Management|Energy Transition and Sustainability|Management and Professional Development|PLN Pre-Service Programme|Online Courses" | split: "|" %}
  {% assign cat_slugs = "competency|metering|risk|data-ai|power-systems|energy-transition|management|pre-service|online" | split: "|" %}
  {% assign cat_icons = "f559|f625|f3ed|f5dc|f0e7|f06c|f0b1|f19d|f109" | split: "|" %}
  {% assign cat_colors = "#b7791f|#1a73e8|#d14343|#7c5cbf|#c99a06|#0f9960|#c2650a|#0b7285|#d6336c" | split: "|" %}
  {% assign grouped = site.data.certificates | group_by: "category" %}
  {% for category_name in category_order %}
    {% assign group = grouped | where: "name", category_name | first %}
    {% if group %}
      {% assign ci = forloop.index0 %}
      <section class="cert-sec{% if ci == 0 %} cert-featured{% endif %}" data-cat="{{ cat_slugs[ci] }}" data-label="{{ category_name }}" style="--c: {{ cat_colors[ci] }}">
        <h2 class="cert-cat" id="{{ cat_slugs[ci] }}">
          <span class="ico" aria-hidden="true" data-i="&#x{{ cat_icons[ci] }};"></span>
          <span class="t">{{ category_name }}</span>
          <span class="n">{{ group.items.size }}</span>
        </h2>
        <div class="cert-grid">
          {% assign items = group.items | sort: "date" | reverse %}
          {% for cert in items %}
            {% assign g = cert.grade | default: "" %}
            {% assign g1 = g | slice: 0, 1 %}
            <a class="cert-card" href="{{ cert.url }}" target="_blank" rel="noopener" data-year="{{ cert.date | date: '%Y' }}">
              <span class="cert-top">
                <span class="cert-issuer">{{ cert.issuer }}</span>
                <time datetime="{{ cert.date | date: '%Y-%m-%d' }}">{{ cert.date | date: "%b %Y" }}</time>
              </span>
              <span class="cert-title">{{ cert.title | replace: "Certificate of Competency - ", "" }}</span>
              <span class="cert-foot">
                {% if g contains "Competent" %}
                  <span class="cert-grade g-k">{{ g }}</span>
                {% elsif g1 == "A" %}
                  {% if g contains "100" %}<span class="cert-grade g-a">Perfect score</span>{% else %}<span class="cert-grade g-a">Grade A</span>{% endif %}
                {% endif %}
                <span class="cert-view">View certificate</span>
              </span>
            </a>
          {% endfor %}
        </div>
      </section>
    {% endif %}
  {% endfor %}
</div>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
