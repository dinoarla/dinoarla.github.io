---
layout: default
permalink: /innovation/
title: Innovation
lang: en
nav: false
nav_order: 1.5
---

<!-- _pages/innovation.md -->

<div class="publications" id="pub-container">

  <div class="header-bar-v2">
    <p class="header-eyebrow">Research</p>
    <h1>Innovation</h1>
    <h2>Applied innovations and internal tools developed at PT PLN (Persero), with measurable real-world impact.</h2>
  </div>

  <div class="pub-toolbar">
    <div class="pub-view-toggle">
      <button id="pub-list-btn" class="active" onclick="setPubView('list')" title="List View">
        <i class="fa-solid fa-list"></i>
      </button>
      <button id="pub-grid-btn" onclick="setPubView('grid')" title="Grid View">
        <i class="fa-solid fa-grip"></i>
      </button>
    </div>
  </div>

{% bibliography --query @*[abbr=PLN Innovation]* %}

</div>

<script>
  function setPubView(mode) {
    var container = document.getElementById('pub-container');
    var listBtn = document.getElementById('pub-list-btn');
    var gridBtn = document.getElementById('pub-grid-btn');
    if (mode === 'grid') {
      container.classList.add('pub-grid-view');
      listBtn.classList.remove('active');
      gridBtn.classList.add('active');
    } else {
      container.classList.remove('pub-grid-view');
      listBtn.classList.add('active');
      gridBtn.classList.remove('active');
    }
    try { localStorage.setItem('pubView', mode); } catch(e) {}
  }
  document.addEventListener('DOMContentLoaded', function () {
    try {
      var saved = localStorage.getItem('pubView');
      if (saved === 'grid') setPubView('grid');
    } catch(e) {}
  });
</script>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
