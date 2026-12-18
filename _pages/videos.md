---
layout: default
title: Talks & Presentations
permalink: /videos/
nav: false
nav_order: 2.5
description: Recordings of talks, presentations, and other appearances.
---

<div class="post">
  <header class="post-header">
    <div class="header-bar-v2">
      <p class="header-eyebrow">Media</p>
      <h1>Talks & Presentations</h1>
      <h2>Recordings of talks, presentations, and other appearances.</h2>
    </div>
  </header>

  {% assign videos = site.data.videos | sort: 'date' | reverse %}
  {% for video in videos %}
    {% assign embed_url = video.youtube_id | prepend: "https://www.youtube.com/embed/" %}
    <div class="row mt-4" id="{{ video.slug }}">
      <div class="col-sm-8">
        <div class="video-embed">
          {% include video.liquid path=embed_url class="video-embed-frame" title=video.title %}
        </div>
      </div>
      <div class="col-sm-4 mt-3 mt-sm-0">
        <h3>{{ video.title }}</h3>
        {% if video.event %}
          <p class="text-muted">{{ video.event }}</p>
        {% endif %}
        <p>{{ video.date | date: '%B %-d, %Y' }}</p>
        {% if video.description %}
          <p>{{ video.description }}</p>
        {% endif %}
      </div>
    </div>
  {% endfor %}
</div>
