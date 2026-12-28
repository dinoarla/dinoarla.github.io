---
og_image: https://dinoarla.com/assets/img/og/journal-write.jpg
layout: default
permalink: /journal/write/
title: Write with us
description: "Write for Lustrous: practical knowledge on energy, electricity, statistics and data."
nav: false
---

<div class="post atl-write">
<div class="header-bar-v2">
  <p class="header-eyebrow"><span class="lx-mark">lustrous</span></p>
  <h1>Write with us</h1>
  <h2>Share what you know about energy, with your name on it.</h2>
</div>

<div class="atl-write-hero">
  <p class="atl-write-lead">Know something about energy that others should know? Write it down here. A concept explained simply, a method, field lessons, a project that worked (or didn't), a career story. Your article stays online for anyone who needs it.</p>
  <p class="atl-write-cta">
    <a class="atl-btn" href="{{ '/contributor/' | relative_url }}"><i class="fa-solid fa-pen-nib"></i> Open the writing desk</a>
    <a class="atl-btn is-ghost" href="{{ '/journal/authors/' | relative_url }}">Meet the writers</a>
  </p>
</div>

<h2>How it works</h2>
<ol class="atl-steps">
  <li><strong>Sign in with GitHub.</strong> Open the <a href="{{ '/contributor/' | relative_url }}">writing desk</a> and sign in with a free GitHub account. The first time, it asks to make a copy of the site for you. Say yes.</li>
  <li><strong>Add your profile once.</strong> Under <em>Writers</em>, create your profile: name, role, photo and a short bio.</li>
  <li><strong>Write your article.</strong> Under <em>Articles</em>, pick yourself as the author, choose a topic and write. Drafts are saved; come back any time, from any device.</li>
  <li><strong>Send it for review.</strong> Set the status to <em>In review</em>. The editor reads every article, may suggest edits, and publishes it. It goes live on dinoarla.com within a few minutes.</li>
</ol>

<h2>What we publish</h2>
<div class="atl-topics">
  {% for t in site.data.topics %}
    <span class="atl-topic"><i class="fa-solid {{ t.icon }}"></i> {{ t.name }}</span>
  {% endfor %}
</div>

<h2>Guidelines</h2>
<ul class="atl-rules">
  <li><strong>600 to 1,500 words</strong> is a good length. One idea per article.</li>
  <li><strong>English or Bahasa Indonesia.</strong> Write in the language you think in.</li>
  <li><strong>Your own work and your own words.</strong> Credit sources and link to them. Use photos you took or have the right to share.</li>
  <li><strong>No internal or confidential data.</strong> No customer data, internal figures, documents or anything your employer has not made public.</li>
  <li><strong>Teach, don't sell.</strong> No advertising, no politics, no attacks on people or companies.</li>
</ul>

<p class="atl-note"><i class="fa-solid fa-circle-info"></i> Views in each article are the author's own and do not represent PLN or any employer. The editor may decline or shorten an article to keep the collection useful.</p>

</div>
