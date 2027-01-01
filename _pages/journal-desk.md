---
layout: default
permalink: /journal/write/desk/
title: Writing desk
description: "Write and send an article to Lustrous."
nav: false
sitemap: false
noindex: true
---

<div class="post lxd">
<div class="header-bar-v2">
  <p class="header-eyebrow"><span class="lx-mark">lustrous</span></p>
  <h1>Writing desk</h1>
  <h2>Write your article here. Save drafts, send it when it is ready.</h2>
</div>

<div class="lxa-gate lxd-gate" hidden>
  <p>Sign in with Google to start writing. It is free and takes a minute.</p>
  <button type="button" class="lx-btn" data-lx-join>Sign in to write</button>
  <p class="lxd-back"><a href="{{ '/journal/write/' | relative_url }}">How writing for Lustrous works</a></p>
</div>
<div id="lx-desk" data-lang="en"></div>
</div>

<script>
  window.LX_TOPICS = [{% for t in site.data.topics %}{ "slug": {{ t.slug | jsonify }}, "name": {{ t.name | jsonify }}, "name_id": {{ t.name_id | jsonify }} }{% unless forloop.last %},{% endunless %}{% endfor %}];
</script>
{% include lustrous_members.liquid %}
<script src="{{ '/assets/js/lustrous-md.js' | relative_url | bust_file_cache }}" defer></script>
<script src="{{ '/assets/js/lustrous-desk.js' | relative_url | bust_file_cache }}" defer></script>
