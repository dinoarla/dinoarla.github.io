---
layout: default
permalink: /journal/admin/
title: Lustrous dashboard
description: "Lustrous editor dashboard."
nav: false
sitemap: false
noindex: true
---

<div class="post lxa">
<div class="header-bar-v2">
  <p class="header-eyebrow"><span class="lx-mark">lustrous</span></p>
  <h1>Dashboard</h1>
  <h2>Members, comments and reports.</h2>
</div>

<div class="lxa-gate" hidden>
  <p>This page is for the Lustrous editor. Sign in with the admin Google account.</p>
  <button type="button" class="lx-btn" data-lx-join>Sign in</button>
</div>
<div class="lxa-denied" hidden>
  <p>This account does not have editor access.</p>
</div>
<div id="lx-admin"></div>
</div>

{% include lustrous_members.liquid %}
<script src="{{ '/assets/js/lustrous-admin.js' | relative_url }}" defer></script>
