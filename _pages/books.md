---
og_image: https://dinoarla.com/assets/img/og/books.jpg
layout: default
title: Bookshelf
permalink: /books/
nav: false
description: Books I have read, each with a short summary, and the book I co-wrote.
shelves:
  - key: leadership
    label: Leadership & Change
    short: Leadership
    color: "#2563eb"
  - key: technology
    label: Technology & Data
    short: Technology
    color: "#0d9488"
  - key: money
    label: Money & Business
    short: Business
    color: "#d97706"
  - key: thinking
    label: Thinking & Communication
    short: Thinking
    color: "#7c3aed"
  - key: history
    label: History & Ideas
    short: History
    color: "#b45309"
---

<div class="post">
  <header class="post-header">
    <div class="header-bar-v2">
      <p class="header-eyebrow">Library</p>
      <h1>Bookshelf</h1>
      <h2>Books I have read, each with a short summary.</h2>
    </div>
  </header>

  <div class="bookshelf" id="books-container">
    {% assign mine = site.data.books | where: 'shelf', 'mine' %}
    {% for b in mine %}
    <article class="bk-mine">
      <a class="bk-cover" href="{{ b.url }}" target="_blank" rel="noopener"><img src="{{ '/assets/img/books/' | append: b.cover | relative_url }}" alt="Cover of {{ b.title | escape }}" width="360" height="540"></a>
      <div class="bk-mine-body">
        <p class="bk-mine-kicker">My book &middot; {{ b.year }}</p>
        <h2>{{ b.title }}</h2>
        <p class="bk-author">{{ b.author }}</p>
        <p class="bk-sum">{{ b.summary }}</p>
        <p class="bk-meta">{{ b.publisher }} &middot; {{ b.pages }} pages &middot; ISBN {{ b.isbn }}</p>
        <a class="bk-mine-cta" href="{{ b.url }}" target="_blank" rel="noopener">Get the e-book &rarr;</a>
      </div>
    </article>
    {% endfor %}
    {% for s in page.shelves %}
      {% assign shelf_books = site.data.books | where: 'shelf', s.key %}
      {% if shelf_books.size > 0 %}
      <section class="bk-shelf" data-cat="{{ s.key }}" data-label="{{ s.label }}" data-short="{{ s.short | default: s.label }}" style="--c:{{ s.color }}">
        <h2 class="bk-shelf-title">{{ s.label }} <span>{{ shelf_books.size }}</span></h2>
        <div class="bk-grid">
          {% for b in shelf_books %}
          <article class="bk">
            <div class="bk-cover">
              {% if b.cover and b.cover != '' %}
              <img src="{{ '/assets/img/books/' | append: b.cover | relative_url }}" alt="Cover of {{ b.title | escape }}" loading="lazy" width="360" height="540">
              {% else %}
              <div class="bk-typeset" aria-hidden="true">
                <span class="bk-t">{{ b.title | split: ':' | first | split: '(' | first }}</span>
                <span class="bk-a">{{ b.author | split: ' & ' | first | split: ',' | first }}</span>
              </div>
              {% endif %}
            </div>
            <div class="bk-body">
              <h3>{{ b.title }}</h3>
              <p class="bk-author">{{ b.author }}</p>
              <p class="bk-sum">{{ b.summary }}</p>
            </div>
          </article>
          {% endfor %}
        </div>
      </section>
      {% endif %}
    {% endfor %}
  </div>
</div>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
