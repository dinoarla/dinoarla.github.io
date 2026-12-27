// Timeline enhancements for Publications, Innovation (#pub-container) and
// Activity (#act-container): stats strip, single-line-diagram rail that fills
// on scroll, generated covers for placeholder previews, scroll reveal.
// Plain DOM, no dependencies.
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $$ = function (r, s) {
    return [].slice.call(r.querySelectorAll(s));
  };

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }

  // labels built here follow the page language (<html lang>)
  var ID = (document.documentElement.lang || "").slice(0, 2) === "id";
  var I18N = {
    Innovations: "Inovasi",
    "Published works": "Karya terbit",
    "Under review": "Dalam review",
    Collaborators: "Kolaborator",
    "Active years": "Tahun aktif",
    Conference: "Konferensi",
    Journal: "Jurnal",
    Book: "Buku",
    Patent: "Paten",
    Other: "Lainnya",
    "Training & certs": "Pelatihan & sertifikat",
    "Talks & teaching": "Talks & mengajar",
    Papers: "Makalah",
    Awards: "Penghargaan",
    Milestones: "Tonggak",
    Activities: "Aktivitas",
    Years: "Tahun",
    All: "Semua",
    Credentials: "Kredensial",
    "Competency certs": "Sertifikat kompetensi",
    "Perfect scores": "Nilai sempurna",
    Issuers: "Penerbit",
    "Search credentials": "Cari kredensial",
    "No credentials match that search.": "Tidak ada kredensial yang cocok.",
    Copied: "Tersalin",
    Competency: "Kompetensi",
    Membership: "Keanggotaan",
    "Risk & Governance": "Risiko & Tata Kelola",
    "Power Systems": "Sistem Tenaga",
    "Energy Transition": "Transisi Energi",
    Management: "Manajemen",
    "Pre-Service": "Prajabatan",
    "Automation & IoT": "Otomasi & IoT",
    Online: "Daring",
    "Credentials earned per year": "Kredensial per tahun",
  };
  var T = function (s) {
    return (ID && I18N[s]) || s;
  };

  // ── stats strip ────────────────────────────────────────────────────────────
  function statsStrip(stats) {
    var bar = el("div", "pfx-bar");
    var strip = el("div", "pfx-stats");
    stats.forEach(function (s) {
      var d = el("div", "pfx-stat");
      var v = el("b", null, s.txt || (reduce ? s.n : 0));
      if (!s.txt) v.setAttribute("data-n", s.n);
      var lab = el("span", s.c ? "dot" : null, T(s.l));
      if (s.c) lab.style.setProperty("--dot", s.c);
      d.appendChild(v);
      d.appendChild(lab);
      strip.appendChild(d);
    });
    bar.appendChild(strip);
    if (!reduce) {
      var nums = $$(strip, "b[data-n]"),
        t0 = null;
      var tick = function (t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / 900),
          e = 1 - Math.pow(1 - k, 3);
        nums.forEach(function (b) {
          b.textContent = Math.round(e * +b.getAttribute("data-n"));
        });
        if (k < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }
    return bar;
  }
  function yearSpan(heads) {
    var yv = heads
      .map(function (h) {
        return parseInt(h.textContent, 10);
      })
      .filter(function (y) {
        return y > 1900;
      });
    return yv.length ? Math.min.apply(null, yv) + "–" + Math.max.apply(null, yv) : "";
  }

  // ── rail + reveal ──────────────────────────────────────────────────────────
  function timeline(root, first, nodes, items) {
    root.classList.add("pfx");
    var rail = el("div", "pfx-rail", "<i></i>");
    root.appendChild(rail);
    var fill = rail.firstChild,
      railTop = 0,
      railH = 0,
      ticking = false;

    function measure() {
      var r = root.getBoundingClientRect();
      var a = first.getBoundingClientRect();
      // ignore items inside collapsed groups (About page shows one year at a time)
      var vis = items.filter(function (x) {
        return x.offsetParent !== null;
      });
      var last = (vis.length ? vis[vis.length - 1] : items[0]).getBoundingClientRect();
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
    function onScroll() {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(update);
      }
    }
    function onResize() {
      measure();
      onScroll();
    }

    measure();
    update();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onResize);
    window.addEventListener("load", onResize);
    if (window.ResizeObserver) new ResizeObserver(onResize).observe(root);

    if (!reduce && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(
        function (es) {
          es.forEach(function (e) {
            if (e.isIntersecting) {
              e.target.classList.add("pfx-in");
              io.unobserve(e.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px" }
      );
      items.forEach(function (li) {
        if (li.getBoundingClientRect().top > window.innerHeight) {
          li.classList.add("pfx-hide");
          io.observe(li);
        }
      });
    }
  }

  // ── Publications / Innovation ──────────────────────────────────────────────
  var pub = document.getElementById("pub-container");
  if (pub)
    (function (root) {
      var items = $$(root, "ol.bibliography > li");
      var years = $$(root, "h2.bibliography");
      if (!items.length) return;
      var badgeOf = function (li) {
        var b = li.querySelector("abbr.badge");
        return b ? b.textContent.trim() : "";
      };
      var colorOf = function (li) {
        var b = li.querySelector("abbr.badge");
        return b ? getComputedStyle(b).backgroundColor : "";
      };

      var counts = {},
        order = [],
        people = {},
        nReview = 0;
      // work still under review is listed, but not counted as published
      var published = items.filter(function (li) {
        if (badgeOf(li) === "Under Review") {
          nReview++;
          return false;
        }
        return true;
      });
      published.forEach(function (li) {
        var t = badgeOf(li) || "Other";
        if (!counts[t]) {
          counts[t] = { n: 0, c: colorOf(li) };
          order.push(t);
        }
        counts[t].n++;
        var code = li.querySelector(".bibtex code");
        var m = code && code.textContent.match(/author\s*=\s*\{([^}]*)\}/);
        if (m)
          m[1].split(/\s+and\s+/).forEach(function (a) {
            a = a.replace(/\s+/g, " ").trim();
            if (a && !/^Arla,/.test(a)) people[a.toLowerCase()] = 1;
          });
      });
      var single = order.length === 1,
        stats = [];
      stats.push({ n: published.length, l: single ? (order[0] === "PLN Innovation" ? "Innovations" : order[0]) : "Published works" });
      if (!single) {
        order.sort(function (a, b) {
          return counts[b].n - counts[a].n;
        });
        order.forEach(function (t) {
          stats.push({ n: counts[t].n, l: t, c: counts[t].c });
        });
      }
      if (nReview) stats.push({ n: nReview, l: "Under review", c: "#6b7280" });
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
  if (act)
    (function (root) {
      var items = $$(root, "li.act");
      var years = $$(root, "h2.news-archive-year");
      var months = $$(root, "h3.news-archive-heading");
      if (!items.length || !years.length) return;
      var KINDS = [
        ["training", "Training & certs"],
        ["talk", "Talks & teaching"],
        ["paper", "Papers"],
        ["award", "Awards"],
        ["milestone", "Milestones"],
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

  // ── About: compact Activity timeline ───────────────────────────────────────
  var mini = document.getElementById("act-mini");
  if (mini)
    (function (root) {
      var items = $$(root, "li.act"),
        years = $$(root, "h2.news-archive-year");
      if (items.length && years.length) timeline(root, years[0], years.concat(items), items);
    })(mini);

  // ── scroll reveal (shared) ─────────────────────────────────────────────────
  function reveal(els) {
    if (reduce || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(
      function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("pfx-in");
            io.unobserve(e.target);
          }
        });
      },
      { rootMargin: "0px 0px -6% 0px" }
    );
    els.forEach(function (x) {
      if (x.getBoundingClientRect().top > window.innerHeight) {
        x.classList.add("pfx-hide");
        io.observe(x);
      }
    });
  }

  // ── Projects ───────────────────────────────────────────────────────────────
  var proj = document.getElementById("proj-container");
  if (proj)
    (function (root) {
      var META = {
        "machine learning & ai": { l: "ML & AI", c: "#1a73e8", i: "\uf5dc" },
        automation: { l: "Automation & IoT", c: "#0f9960", i: "\uf2db" },
        "web development": { l: "Web", c: "#c2650a", i: "\uf121" },
      };
      var secs = [];
      $$(root, "a[id] > h2.category").forEach(function (h) {
        var a = h.parentNode,
          row = a.nextElementSibling;
        if (!row || !row.classList.contains("row")) return;
        var key = a.id.trim().toLowerCase();
        var m = META[key] || { l: a.id, c: "var(--global-theme-color)", i: "\uf07b" };
        var cards = $$(row, ".col");
        var sec = el("section", "proj-sec");
        sec.style.setProperty("--c", m.c);
        sec.setAttribute("data-cat", key);
        a.parentNode.insertBefore(sec, a);
        sec.appendChild(a);
        sec.appendChild(row);
        h.innerHTML =
          '<span class="ico" aria-hidden="true" data-i="' +
          m.i +
          '"></span><span class="t">' +
          h.textContent.trim() +
          '</span><span class="n">' +
          cards.length +
          "</span>";
        cards.forEach(function (c) {
          var card = c.querySelector(".card");
          if (card) card.insertBefore(el("span", "proj-pill", m.l), card.firstChild);
        });
        secs.push({ key: key, m: m, n: cards.length, sec: sec, cards: cards });
      });
      if (!secs.length) return;

      var total = secs.reduce(function (t, x) {
        return t + x.n;
      }, 0);
      var bar = el("div", "proj-anchor");
      root.insertBefore(bar, secs[0].sec);

      // filter chips
      var chips = el("div", "proj-chips");
      chips.setAttribute("role", "tablist");
      var all = [{ key: "all", m: { l: "All", c: "var(--global-theme-color)" }, n: total }].concat(secs);
      all.forEach(function (x) {
        var b = el("button", "proj-chip", T(x.m.l) + " <span>" + x.n + "</span>");
        b.type = "button";
        b.style.setProperty("--c", x.m.c);
        b.setAttribute("data-k", x.key);
        chips.appendChild(b);
      });
      root.insertBefore(chips, secs[0].sec);
      function pick(k) {
        $$(chips, ".proj-chip").forEach(function (b) {
          var on = b.getAttribute("data-k") === k;
          b.classList.toggle("on", on);
          b.setAttribute("aria-selected", on);
        });
        secs.forEach(function (x) {
          var show = k === "all" || k === x.key;
          x.sec.hidden = !show;
          if (show && !reduce)
            x.cards.forEach(function (c, i) {
              c.classList.remove("proj-pop");
              void c.offsetWidth;
              c.style.animationDelay = Math.min(i, 8) * 40 + "ms";
              c.classList.add("proj-pop");
            });
        });
      }
      chips.addEventListener("click", function (e) {
        var b = e.target.closest(".proj-chip");
        if (!b) return;
        pick(b.getAttribute("data-k"));
        var top = bar.getBoundingClientRect().bottom + window.scrollY - 64;
        if (window.scrollY > top) window.scrollTo({ top: top, behavior: reduce ? "auto" : "smooth" });
      });
      var h = decodeURIComponent((location.hash || "").slice(1)).toLowerCase();
      pick(
        secs.some(function (x) {
          return x.key === h;
        })
          ? h
          : "all"
      );
      root.classList.add("proj-fx");
    })(proj);

  // ── Certifications ─────────────────────────────────────────────────────────
  var cert = document.getElementById("cert-container");
  if (cert)
    (function (root) {
      var secs = $$(root, "section.cert-sec").map(function (sec) {
        return {
          key: sec.getAttribute("data-cat"),
          sec: sec,
          cards: $$(sec, ".cert-card"),
          m: { l: sec.getAttribute("data-label"), c: sec.style.getPropertyValue("--c").trim() },
        };
      });
      if (!secs.length) return;
      var cards = $$(root, ".cert-card");
      var years = {},
        issuers = {},
        perfect = 0;
      cards.forEach(function (c) {
        var y = c.getAttribute("data-year");
        years[y] = (years[y] || 0) + 1;
        issuers[c.querySelector(".cert-issuer").textContent.trim()] = 1;
        if (c.querySelector(".g-perfect")) perfect++;
        c.setAttribute("data-q", c.textContent.replace(/\s+/g, " ").toLowerCase());
      });
      var yk = Object.keys(years).sort();
      var comp = secs[0].key === "competency" ? secs[0].cards.length : 0;
      var top = el("div", "cert-head");
      var bar = statsStrip([
        { n: cards.length, l: "Credentials" },
        { n: comp, l: "Competency certs", c: secs[0].m.c },
        { n: perfect, l: "Perfect scores", c: "#0f9960" },
        { n: Object.keys(issuers).length, l: "Issuers" },
        { txt: yk[0] + "–" + yk[yk.length - 1], l: "Years" },
      ]);
      top.appendChild(bar);

      // learning-per-year bars
      var max = Math.max.apply(
        null,
        yk.map(function (y) {
          return years[y];
        })
      );
      var hist = el("div", "cert-hist");
      hist.setAttribute("aria-label", T("Credentials earned per year"));
      yk.forEach(function (y) {
        var b = el(
          "div",
          "cert-yr",
          '<i style="--h:' + ((years[y] / max) * 100).toFixed(1) + '%"><em>' + years[y] + "</em></i><span>&rsquo;" + y.slice(2) + "</span>"
        );
        b.title = years[y] + " in " + y;
        hist.appendChild(b);
      });
      bar.appendChild(hist);
      root.insertBefore(top, secs[0].sec);

      // chips + search
      var tools = el("div", "proj-chips cert-tools");
      var chips = el("div", "cert-chips");
      [{ key: "all", m: { l: "All", c: "var(--global-theme-color)" }, cards: cards }].concat(secs).forEach(function (x) {
        var SHORT = {
          "Professional Competency Certification": "Competency",
          "Professional Membership": "Membership",
          "Metering and Revenue Protection": "Metering",
          "Risk, Fraud and Data Governance": "Risk & Governance",
          "Data, AI and Research Skills": "Data & AI",
          "Power Systems Planning and Asset Management": "Power Systems",
          "Energy Transition and Sustainability": "Energy Transition",
          "Management and Professional Development": "Management",
          "PLN Pre-Service Programme": "Pre-Service",
          "Online Courses": "Online",
        };
        var short = SHORT[x.m.l] || x.m.l;
        var b = el("button", "proj-chip", T(short) + " <span>" + x.cards.length + "</span>");
        b.type = "button";
        b.title = x.m.l;
        b.style.setProperty("--c", x.m.c);
        b.setAttribute("data-k", x.key);
        chips.appendChild(b);
      });
      var q = el("input", "cert-q");
      q.type = "search";
      q.placeholder = T("Search credentials");
      q.setAttribute("aria-label", T("Search credentials"));
      tools.appendChild(chips);
      tools.appendChild(q);
      root.insertBefore(tools, secs[0].sec);
      var empty = el("p", "cert-empty", T("No credentials match that search."));
      empty.hidden = true;
      root.appendChild(empty);

      var cur = "all";
      function apply(anim) {
        var term = q.value.trim().toLowerCase(),
          any = false;
        $$(chips, ".proj-chip").forEach(function (b) {
          var on = b.getAttribute("data-k") === cur;
          b.classList.toggle("on", on);
          b.setAttribute("aria-pressed", on);
        });
        secs.forEach(function (x) {
          var vis = 0;
          x.cards.forEach(function (c, i) {
            var ok = !term || c.getAttribute("data-q").indexOf(term) > -1;
            c.hidden = !ok;
            if (ok) {
              if (anim && !reduce) {
                c.classList.remove("proj-pop");
                void c.offsetWidth;
                c.style.animationDelay = Math.min(vis, 8) * 35 + "ms";
                c.classList.add("proj-pop");
              }
              vis++;
            }
          });
          x.sec.hidden = !((cur === "all" || cur === x.key) && vis);
          if (!x.sec.hidden) any = true;
        });
        empty.hidden = any;
      }
      chips.addEventListener("click", function (e) {
        var b = e.target.closest(".proj-chip");
        if (!b) return;
        cur = b.getAttribute("data-k");
        apply(true);
        var y = top.getBoundingClientRect().bottom + window.scrollY - 64;
        if (window.scrollY > y) window.scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" });
      });
      q.addEventListener("input", function () {
        apply(false);
      });
      var h = decodeURIComponent((location.hash || "").slice(1)).toLowerCase();
      if (
        secs.some(function (x) {
          return x.key === h;
        })
      )
        cur = h;
      apply(false);
      root.classList.add("cert-fx", "pfx");
      reveal(cards);
    })(cert);

  // ── Contact ────────────────────────────────────────────────────────────────
  var contact = document.getElementById("contact-container");
  if (contact)
    (function (root) {
      var t = document.getElementById("ct-time");
      if (t && window.Intl) {
        var fmt = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: "Asia/Jakarta" });
        var tick = function () {
          t.textContent = fmt.format(new Date()) + " WIB";
        };
        tick();
        setInterval(tick, 30000);
      }
      $$(root, ".ct-copy").forEach(function (b) {
        var label = b.textContent;
        b.addEventListener("click", function () {
          var v = b.getAttribute("data-copy");
          var done = function () {
            b.textContent = T("Copied");
            b.classList.add("ok");
            setTimeout(function () {
              b.textContent = label;
              b.classList.remove("ok");
            }, 1800);
          };
          if (navigator.clipboard)
            navigator.clipboard.writeText(v).then(done, function () {
              location.href = "mailto:" + v;
            });
          else location.href = "mailto:" + v;
        });
      });
      reveal($$(root, ".ct-tile, .ct-book, .ct-app"));
      root.classList.add("ct-fx");
    })(contact);

  // ── Talks: click-to-load YouTube players ──────────────────────────────────
  var talks = document.getElementById("talks-container");
  if (talks)
    (function (root) {
      function play(a) {
        var id = a.getAttribute("data-yt");
        if (!id || a.classList.contains("on")) return;
        var f = document.createElement("iframe");
        f.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0";
        f.title = a.getAttribute("aria-label") || "YouTube video";
        f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
        f.allowFullscreen = true;
        a.appendChild(f);
        a.classList.add("on");
      }
      $$(root, ".tk-player").forEach(function (a) {
        // maxresdefault is not made for every upload; YouTube serves a 120px stub instead
        var img = a.querySelector("img");
        var fix = function () {
          if (img.naturalWidth && img.naturalWidth < 200 && img.src.indexOf("maxresdefault") > -1)
            img.src = img.src.replace("maxresdefault", "hqdefault");
        };
        if (img.complete) fix();
        else img.addEventListener("load", fix);
        a.addEventListener("click", function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault();
          play(a);
        });
      });
      var h = decodeURIComponent((location.hash || "").slice(1));
      var t = h && document.getElementById(h);
      if (t && root.contains(t)) t.classList.add("tk-target");
      reveal($$(root, ".tk:not(.tk-lead)"));
    })(talks);

  // ── Bookshelf ──────────────────────────────────────────────────────────────
  var books = document.getElementById("books-container");
  if (books)
    (function (root) {
      var secs = $$(root, "section.bk-shelf");
      if (!secs.length) return;
      var all = $$(root, ".bk");
      var tools = el("div", "proj-chips bk-tools");
      [{ k: "all", l: "All", c: "var(--global-theme-color)", n: all.length }]
        .concat(
          secs.map(function (s) {
            return {
              k: s.getAttribute("data-cat"),
              l: s.getAttribute("data-short") || s.getAttribute("data-label"),
              c: s.style.getPropertyValue("--c").trim(),
              n: $$(s, ".bk").length,
            };
          })
        )
        .forEach(function (x) {
          var b = el("button", "proj-chip", T(x.l) + " <span>" + x.n + "</span>");
          b.type = "button";
          b.setAttribute("data-k", x.k);
          b.style.setProperty("--c", x.c);
          tools.appendChild(b);
        });
      root.insertBefore(tools, secs[0]);
      var cur = "all";
      function apply(anim) {
        $$(tools, ".proj-chip").forEach(function (b) {
          var on = b.getAttribute("data-k") === cur;
          b.classList.toggle("on", on);
          b.setAttribute("aria-pressed", on);
        });
        secs.forEach(function (s) {
          s.hidden = !(cur === "all" || cur === s.getAttribute("data-cat"));
          if (!s.hidden && anim && !reduce)
            $$(s, ".bk").forEach(function (c, i) {
              c.classList.remove("pfx-hide", "proj-pop");
              void c.offsetWidth;
              c.style.animationDelay = Math.min(i, 8) * 35 + "ms";
              c.classList.add("proj-pop");
            });
        });
      }
      tools.addEventListener("click", function (e) {
        var b = e.target.closest(".proj-chip");
        if (!b) return;
        cur = b.getAttribute("data-k");
        apply(true);
        var y = root.getBoundingClientRect().top + window.scrollY - 64;
        if (window.scrollY > y) window.scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" });
      });
      var h = decodeURIComponent((location.hash || "").slice(1)).toLowerCase();
      if (
        secs.some(function (s) {
          return s.getAttribute("data-cat") === h;
        })
      )
        cur = h;
      apply(false);
      root.classList.add("bk-fx", "pfx");
      reveal(all);
    })(books);

  // ── Notes ──────────────────────────────────────────────────────────────────
  var notes = document.getElementById("notes-container");
  if (notes)
    (function (root) {
      root.classList.add("notes-fx");
      reveal($$(root, ".post-list > li"));
    })(notes);
})();
