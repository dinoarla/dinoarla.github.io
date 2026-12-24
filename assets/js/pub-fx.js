// Timeline enhancements for Publications, Innovation (#pub-container) and
// Activity (#act-container): stats strip, single-line-diagram rail that fills
// on scroll, generated covers for placeholder previews, scroll reveal.
// Plain DOM, no dependencies.
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $$ = function (r, s) { return [].slice.call(r.querySelectorAll(s)); };

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }

  // ── stats strip ────────────────────────────────────────────────────────────
  function statsStrip(stats) {
    var bar = el("div", "pfx-bar");
    var strip = el("div", "pfx-stats");
    stats.forEach(function (s) {
      var d = el("div", "pfx-stat");
      var v = el("b", null, s.txt || (reduce ? s.n : 0));
      if (!s.txt) v.setAttribute("data-n", s.n);
      var lab = el("span", s.c ? "dot" : null, s.l);
      if (s.c) lab.style.setProperty("--dot", s.c);
      d.appendChild(v); d.appendChild(lab); strip.appendChild(d);
    });
    bar.appendChild(strip);
    if (!reduce) {
      var nums = $$(strip, "b[data-n]"), t0 = null;
      var tick = function (t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / 900), e = 1 - Math.pow(1 - k, 3);
        nums.forEach(function (b) { b.textContent = Math.round(e * +b.getAttribute("data-n")); });
        if (k < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }
    return bar;
  }
  function yearSpan(heads) {
    var yv = heads.map(function (h) { return parseInt(h.textContent, 10); }).filter(function (y) { return y > 1900; });
    return yv.length ? Math.min.apply(null, yv) + "–" + Math.max.apply(null, yv) : "";
  }

  // ── rail + reveal ──────────────────────────────────────────────────────────
  function timeline(root, first, nodes, items) {
    root.classList.add("pfx");
    var rail = el("div", "pfx-rail", "<i></i>");
    root.appendChild(rail);
    var fill = rail.firstChild, railTop = 0, railH = 0, ticking = false;

    function measure() {
      var r = root.getBoundingClientRect();
      var a = first.getBoundingClientRect();
      var last = items[items.length - 1].getBoundingClientRect();
      railTop = a.top - r.top + a.height / 2;
      railH = Math.max(0, last.top - r.top + 30 - railTop);
      rail.style.top = railTop + "px";
      rail.style.height = railH + "px";
    }
    function update() {
      ticking = false;
      var r = root.getBoundingClientRect();
      var line = window.innerHeight * 0.62;
      fill.style.height = Math.max(0, Math.min(railH, line - (r.top + railTop))) + "px";
      nodes.forEach(function (n) {
        var on = n.getBoundingClientRect().top + 16 < line;
        if (on !== n.classList.contains("on")) n.classList.toggle("on", on);
      });
    }
    function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
    function onResize() { measure(); onScroll(); }

    measure(); update();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onResize);
    window.addEventListener("load", onResize);
    if (window.ResizeObserver) new ResizeObserver(onResize).observe(root);

    if (!reduce && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting) { e.target.classList.add("pfx-in"); io.unobserve(e.target); }
        });
      }, { rootMargin: "0px 0px -8% 0px" });
      items.forEach(function (li) {
        if (li.getBoundingClientRect().top > window.innerHeight) { li.classList.add("pfx-hide"); io.observe(li); }
      });
    }
  }

  // ── Publications / Innovation ──────────────────────────────────────────────
  var pub = document.getElementById("pub-container");
  if (pub) (function (root) {
    var items = $$(root, "ol.bibliography > li");
    var years = $$(root, "h2.bibliography");
    if (!items.length) return;
    var badgeOf = function (li) { var b = li.querySelector("abbr.badge"); return b ? b.textContent.trim() : ""; };
    var colorOf = function (li) { var b = li.querySelector("abbr.badge"); return b ? getComputedStyle(b).backgroundColor : ""; };

    var counts = {}, order = [], people = {};
    items.forEach(function (li) {
      var t = badgeOf(li) || "Other";
      if (!counts[t]) { counts[t] = { n: 0, c: colorOf(li) }; order.push(t); }
      counts[t].n++;
      var code = li.querySelector(".bibtex code");
      var m = code && code.textContent.match(/author\s*=\s*\{([^}]*)\}/);
      if (m) m[1].split(/\s+and\s+/).forEach(function (a) {
        a = a.replace(/\s+/g, " ").trim();
        if (a && !/^Arla,/.test(a)) people[a.toLowerCase()] = 1;
      });
    });
    var single = order.length === 1, stats = [];
    stats.push({ n: items.length, l: single ? (order[0] === "PLN Innovation" ? "Innovations" : order[0]) : "Total works" });
    if (!single) {
      order.sort(function (a, b) { return counts[b].n - counts[a].n; });
      order.forEach(function (t) { stats.push({ n: counts[t].n, l: t, c: counts[t].c }); });
    }
    var nP = Object.keys(people).length;
    if (nP) stats.push({ n: nP, l: "Collaborators" });
    var ys = yearSpan(years);
    if (ys) stats.push({ txt: ys, l: "Active years" });
    if (years[0]) root.insertBefore(statsStrip(stats), years[0]);

    // generated covers for placeholder previews
    var LABELS = { haramaini2026zonal: "Zonal Pricing" };
    var labelFor = function (id, title) {
      if (LABELS[id]) return LABELS[id];
      var p = title.match(/\(([A-Z][A-Z0-9-]{2,})\)/);
      if (p) return p[1];
      var words = title.replace(/[:,()]/g, " ").split(/\s+/);
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        if (/^(?:[A-Za-z]*[a-z][A-Z][A-Za-z0-9]*|[A-Z]{3,}[0-9]*)$/.test(w) && w !== "IEEE") return w;
      }
      var head = title.split(":")[0].trim();
      return head.length <= 18 ? head : words.slice(0, 2).join(" ");
    };
    items.forEach(function (li) {
      var img = li.querySelector("img.preview");
      if (!img || !/pub-placeholder/.test(img.getAttribute("src") || "")) return;
      var body = li.querySelector(".row > div[id]");
      var title = body ? body.querySelector(".title").textContent.trim() : "";
      var year = (li.closest("ol").previousElementSibling || {}).textContent || "";
      var cov = el("div", "pfx-cover");
      cov.style.setProperty("--c", colorOf(li) || "var(--global-theme-color)");
      cov.appendChild(el("span", "k", labelFor(body ? body.id : "", title)));
      if (year) cov.appendChild(el("span", "s", year.trim()));
      cov.setAttribute("aria-hidden", "true");
      var fig = img.closest("figure") || img;
      fig.parentNode.replaceChild(cov, fig);
    });

    if (years.length) timeline(root, years[0], years.concat(items), items);
  })(pub);

  // ── Activity ───────────────────────────────────────────────────────────────
  var act = document.getElementById("act-container");
  if (act) (function (root) {
    var items = $$(root, "li.act");
    var years = $$(root, "h2.news-archive-year");
    var months = $$(root, "h3.news-archive-heading");
    if (!items.length || !years.length) return;
    var KINDS = [
      ["training", "Training & certs"], ["talk", "Talks & teaching"],
      ["paper", "Papers"], ["award", "Awards"], ["milestone", "Milestones"]
    ];
    var stats = [{ n: items.length, l: "Activities" }];
    KINDS.forEach(function (k) {
      var n = $$(root, "li.act-" + k[0]).length;
      if (n) stats.push({ n: n, l: k[1], c: "var(--act-" + k[0] + ")" });
    });
    var ys = yearSpan(years);
    if (ys) stats.push({ txt: ys, l: "Years" });
    root.insertBefore(statsStrip(stats), years[0]);
    timeline(root, years[0], years.concat(months, items), items);
  })(act);
})();
