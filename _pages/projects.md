---
og_image: https://dinoarla.com/assets/img/og/projects.jpg
layout: default
title: Projects
permalink: /projects/
nav: false
nav_order: 2
display_categories: [machine learning & AI, automation, web development]
horizontal: false
description: "Deployed systems and prototypes in energy analytics, automation, and data intelligence."
---

<!-- pages/projects.md -->
<div class="projects" id="proj-container">
<div class="header-bar-v2">
    <p class="header-eyebrow">Work</p>
    <h1>Projects</h1>
    <h2>Deployed systems and prototypes in energy analytics, automation, and data intelligence.</h2>
  </div>

{% if site.enable_project_categories and page.display_categories %}
  <!-- Display categorized projects -->
  {% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}">
    <h2 class="category">{{ category }}</h2>
  </a>
  {% assign categorized_projects = site.projects | where: "category", category %}
  {% assign sorted_projects = categorized_projects | sort: "importance" %}
  <!-- Generate cards for each project -->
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

<!-- Display projects without categories -->

{% assign sorted_projects = site.projects | sort: "importance" %}

  <!-- Generate cards for each project -->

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

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
