---
layout: default
title: Videos
permalink: /videos/
nav: true
nav_order: 2.5
description: Talks, presentations, and other recordings.
---

<div class="post">
  <header class="post-header">
    <div class="header-bar-v2">
      <p class="header-eyebrow">Media</p>
      <h1>Videos</h1>
      <h2>Talks, presentations, and other recordings.</h2>
    </div>
  </header>

  {% assign videos = site.data.videos | sort: 'date' | reverse %}
  {% for video in videos %}
    {% assign embed_url = video.youtube_id | prepend: "https://www.youtube.com/embed/" %}
    <div class="row mt-4" id="{{ video.slug }}">
      <div class="col-sm-7">
        {%
          include video.liquid
          path=embed_url
          class="img-fluid rounded z-depth-1"
          title=video.title
          width="100%"
          height="315"
        %}
      </div>
      <div class="col-sm-5 mt-3 mt-sm-0">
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
