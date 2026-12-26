---
og_image: https://dinoarla.com/assets/img/og/projects.jpg
layout: default
title: Proyek
permalink: /id/projects/
lang: id
nav: false
display_categories: [machine learning & AI, automation, web development]
horizontal: false
description: "Sistem terdeployment dan prototipe di bidang analitik energi, otomasi, dan kecerdasan data."
---

<div class="projects">
<div class="header-bar-v2">
    <p class="header-eyebrow">Karya</p>
    <h1>Proyek</h1>
    <h2>Sistem terdeployment dan prototipe di bidang analitik energi, otomasi, dan kecerdasan data.</h2>
  </div>

{% if site.enable_project_categories and page.display_categories %}
  {% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}">
    <h2 class="category">{{ category }}</h2>
  </a>
  {% assign categorized_projects = site.projects | where: "category", category %}
  {% assign sorted_projects = categorized_projects | sort: "importance" %}
  {% if page.horizontal %}
  <div class="container">
    <div class="row row-cols-1 row-cols-md-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="row row-cols-1 row-cols-md-3">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
  {% endfor %}

{% else %}

{% assign sorted_projects = site.projects | sort: "importance" %}

{% if page.horizontal %}
  <div class="container">
    <div class="row row-cols-1 row-cols-md-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="row row-cols-1 row-cols-md-3">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
{% endif %}
</div>
