---
layout: default
permalink: /id/journal/write/desk/
title: Meja tulis
description: "Tulis dan kirim artikel ke Lustrous."
nav: false
sitemap: false
noindex: true
lang: id
---

<div class="post lxd">
<div class="header-bar-v2">
  <p class="header-eyebrow"><span class="lx-mark">lustrous</span></p>
  <h1>Meja tulis</h1>
  <h2>Tulis artikel Anda di sini. Simpan sebagai draf, kirim saat sudah siap.</h2>
</div>

<div class="lxa-gate lxd-gate" hidden>
  <p>Masuk dengan Google untuk mulai menulis. Gratis dan hanya sebentar.</p>
  <button type="button" class="lx-btn" data-lx-join>Masuk untuk menulis</button>
  <p class="lxd-back"><a href="{{ '/id/journal/write/' | relative_url }}">Cara menulis untuk Lustrous</a></p>
</div>
<div id="lx-desk" data-lang="id"></div>
</div>

<script>
  window.LX_TOPICS = [{% for t in site.data.topics %}{ "slug": {{ t.slug | jsonify }}, "name": {{ t.name | jsonify }}, "name_id": {{ t.name_id | jsonify }} }{% unless forloop.last %},{% endunless %}{% endfor %}];
</script>
{% include lustrous_members.liquid lang='id' %}
<script src="{{ '/assets/js/lustrous-md.js' | relative_url | bust_file_cache }}" defer></script>
<script src="{{ '/assets/js/lustrous-desk.js' | relative_url | bust_file_cache }}" defer></script>
