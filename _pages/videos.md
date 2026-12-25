---
og_image: https://dinoarla.com/assets/img/og/talks.jpg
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
  <div class="talks-page" id="talks-container">
    {% for video in videos %}
      {% assign yr = video.date | date: '%Y' %}
      <article class="tk{% if forloop.first %} tk-lead{% endif %}" id="{{ video.slug }}">
        <a
          class="tk-player"
          href="https://www.youtube.com/watch?v={{ video.youtube_id }}"
          target="_blank"
          rel="noopener"
          data-yt="{{ video.youtube_id }}"
          aria-label="Play: {{ video.title }}"
        >
          <img
            src="https://img.youtube.com/vi/{{ video.youtube_id }}/maxresdefault.jpg"
            alt=""
            loading="{% if forloop.first %}eager{% else %}lazy{% endif %}"
          >
          <span class="tk-play" aria-hidden="true"></span>
          {% if forloop.first %}<span class="tk-badge">Latest</span>{% endif %}
        </a>
        <div class="tk-body">
          <p class="tk-meta">
            {% if video.event %}<span>{{ video.event }}</span>{% endif %}
            <time datetime="{{ video.date | date: '%Y-%m-%d' }}">{{ video.date | date: '%B %-d, %Y' }}</time>
          </p>
          <h3>{{ video.title }}</h3>
          {% if video.description %}<p class="tk-desc">{{ video.description }}</p>{% endif %}
          <a class="tk-yt" href="https://www.youtube.com/watch?v={{ video.youtube_id }}" target="_blank" rel="noopener">Watch on YouTube</a>
        </div>
      </article>
    {% endfor %}
  </div>
</div>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
