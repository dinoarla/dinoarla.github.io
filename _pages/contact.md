---
og_image: https://dinoarla.com/assets/img/og/contact.jpg
layout: default
permalink: /contact/
title: Contact
title_id: Kontak
nav: true
nav_order: 5
description: Get in touch, book a time to meet, or find me across my other projects.
---

<div class="post contact-page" id="contact-container">
  <div class="header-bar-v2">
    <p class="header-eyebrow">Get in touch</p>
    <h1>Contact</h1>
    <h2>Book a time to meet, send me an email, or find me across the other things I run.</h2>
  </div>

  <div class="ct-hero">
    <div class="ct-mail">
      <span class="ct-label"><i class="fa-solid fa-envelope"></i> Email is best</span>
      <a class="ct-addr" href="mailto:{{ site.data.socials.email }}">{{ site.data.socials.email }}</a>
      <div class="ct-actions">
        <a class="ct-btn ct-primary" href="mailto:{{ site.data.socials.email }}">Write an email</a>
        <button class="ct-btn ct-copy" type="button" data-copy="{{ site.data.socials.email }}">Copy address</button>
      </div>
      <p class="ct-clock">
        <span class="ct-dot" aria-hidden="true"></span>
        <span>Based in West Java, Indonesia &middot; <b id="ct-time">WIB</b> (UTC+7)</span>
      </p>
      <div class="ct-topics">
        <span class="ct-topics-h">Happy to talk about</span>
        <span>Electricity theft detection</span>
        <span>Energy forecasting</span>
        <span>Machine learning for utilities</span>
        <span>Research collaboration</span>
      </div>
    </div>

    <div class="ct-profiles">
      <a class="ct-tile" style="--c: #0a66c2" href="https://www.linkedin.com/in/{{ site.data.socials.linkedin_username }}" target="_blank" rel="noopener">
        <i class="fa-brands fa-linkedin"></i><span><b>LinkedIn</b><small>Work &amp; updates</small></span>
      </a>
      <a class="ct-tile" style="--c: #4285f4" href="https://scholar.google.com/citations?user={{ site.data.socials.scholar_userid }}" target="_blank" rel="noopener">
        <i class="ai ai-google-scholar"></i><span><b>Google Scholar</b><small>Publications &amp; citations</small></span>
      </a>
      <a class="ct-tile" style="--c: #00ccbb" href="https://www.researchgate.net/profile/{{ site.data.socials.research_gate_profile }}" target="_blank" rel="noopener">
        <i class="ai ai-researchgate"></i><span><b>ResearchGate</b><small>Papers &amp; preprints</small></span>
      </a>
      <a class="ct-tile" style="--c: #6e5494" href="https://github.com/{{ site.data.socials.github_username }}" target="_blank" rel="noopener">
        <i class="fa-brands fa-github"></i><span><b>GitHub</b><small>Code &amp; experiments</small></span>
      </a>
      <a class="ct-tile" style="--c: #ff0000" href="https://www.youtube.com/@{{ site.data.socials.youtube_id }}" target="_blank" rel="noopener">
        <i class="fa-brands fa-youtube"></i><span><b>YouTube</b><small>Talks &amp; videos</small></span>
      </a>
    </div>
  </div>

  <section class="ct-book">
    <div class="ct-book-head">
      <div>
        <p class="ct-label"><i class="fa-solid fa-calendar-days"></i> Book a time</p>
        <h2>Pick a slot that works for you</h2>
      </div>
      <ol class="ct-steps">
        <li>Choose a date</li>
        <li>Pick a time</li>
        <li>Get an invite</li>
      </ol>
    </div>
    <div
      class="calendly-inline-widget"
      data-url="https://calendly.com/dinoarla?hide_gdpr_banner=1&primary_color=0076df"
      style="min-width: 300px; height: 700px;"
    ></div>
  </section>
  <script type="text/javascript" src="https://assets.calendly.com/assets/external/widget.js" async></script>

  <h2 class="ct-h">Things I run</h2>
  <div class="ct-apps">
    <a class="ct-app" style="--c: #1a73e8" href="https://cockpit.dinoarla.com/" target="_blank" rel="noopener">
      <img src="https://www.google.com/s2/favicons?sz=64&domain_url=https://cockpit.dinoarla.com" alt="" loading="lazy">
      <span><b>Cockpit</b><small>My personal dashboard</small></span>
    </a>
    <a class="ct-app" style="--c: #0f9960" href="https://teknopatih.com/" target="_blank" rel="noopener">
      <img src="https://www.google.com/s2/favicons?sz=64&domain_url=https://teknopatih.com" alt="" loading="lazy">
      <span><b>TEKNOPATIH (AIT)</b><small>AI-driven data decision company</small></span>
    </a>
    <a class="ct-app" style="--c: #c99a06" href="https://bannana.id/" target="_blank" rel="noopener">
      <img src="https://www.google.com/s2/favicons?sz=64&domain_url=https://bannana.id" alt="" loading="lazy">
      <span><b>Bannana.id</b><small>Mobile marketing &amp; free link-in-bio page</small></span>
    </a>
    <a class="ct-app" style="--c: #7c5cbf" href="https://bannana.id/vospera" target="_blank" rel="noopener">
      <img src="https://www.google.com/s2/favicons?sz=64&domain_url=https://bannana.id" alt="" loading="lazy">
      <span><b>VOSPERA Academy</b><small>Free financial-literacy community</small></span>
    </a>
  </div>
</div>

<script src="{{ '/assets/js/pub-fx.js' | relative_url }}" defer></script>
