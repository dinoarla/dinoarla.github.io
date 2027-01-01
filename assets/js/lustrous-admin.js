/* Lustrous editor dashboard (/journal/admin/). Admin-only views of the members API:
   counts, reports, comment moderation, members and per-article activity.
   Relies on lustrous-members.js for sign-in; listens for its "lx:me" event. */
(function () {
  "use strict";
  var LX = window.LX || {};
  var API = (location.hostname === "localhost" && localStorage.getItem("lx_api")) || LX.api;
  var root,
    gate,
    denied,
    data,
    tab = "reports",
    filter = "";

  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "text") n.textContent = attrs[k];
      else if (k === "on")
        Object.keys(attrs.on).forEach(function (e) {
          n.addEventListener(e, attrs.on[e]);
        });
      else if (attrs[k] !== false && attrs[k] != null) n.setAttribute(k, attrs[k] === true ? "" : attrs[k]);
    });
    (kids || []).forEach(function (c) {
      if (c != null && c !== false) n.appendChild(typeof c === "string" || typeof c === "number" ? document.createTextNode(String(c)) : c);
    });
    return n;
  }
  function api(path, body) {
    var post = body !== undefined;
    return fetch(API + path, {
      method: post ? "POST" : "GET",
      credentials: "include",
      headers: post ? { "Content-Type": "application/json", "X-Lustrous": "1" } : {},
      body: post ? JSON.stringify(body) : undefined,
    }).then(function (r) {
      return r
        .json()
        .catch(function () {
          return {};
        })
        .then(function (j) {
          if (!r.ok) throw new Error(j.error || "HTTP " + r.status);
          return j;
        });
    });
  }
  function fmt(s) {
    var d = new Date(String(s).replace(" ", "T") + "Z");
    return isNaN(d) ? "" : d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
  }
  function postLink(slug) {
    if (!slug) return el("span", { class: "lxa-muted", text: "—" });
    var name = slug.split("/").pop().replace(/-/g, " ");
    return el("a", { href: "/" + slug + "/#discussion", target: "_blank", rel: "noopener", text: name });
  }
  function btn(label, fn, cls) {
    return el("button", { type: "button", class: "lxa-act" + (cls ? " " + cls : ""), text: label, on: { click: fn } });
  }
  function act(path, body, ask) {
    if (ask && !confirm(ask)) return;
    api(path, body).then(load, function (e) {
      alert(e.message);
    });
  }
  function badge(text, kind) {
    return el("span", { class: "lxa-badge " + (kind || ""), text: text });
  }
  function av(m) {
    if (m.avatar_url) return el("img", { class: "lxa-av", src: m.avatar_url, alt: "", width: 28, height: 28, referrerpolicy: "no-referrer" });
    var i = (m.name || m.email || "?")
      .split(/\s+/)
      .map(function (w) {
        return w[0];
      })
      .slice(0, 2)
      .join("")
      .toUpperCase();
    return el("span", { class: "lxa-av is-initials", text: i });
  }

  // ---- views
  function stats(c) {
    var items = [
      ["Members", c.members, c.profiles + " with profile"],
      ["Open to networking", c.networking, "agreed to be contacted"],
      ["Comments", c.comments, c.hidden + " hidden"],
      ["Reactions", c.reactions, "across all articles"],
      ["Open reports", c.reports_open, c.reports_open ? "needs attention" : "all clear", c.reports_open ? "is-alert" : ""],
    ];
    return el(
      "div",
      { class: "lxa-stats" },
      items.map(function (s) {
        return el("div", { class: "lxa-stat " + (s[3] || "") }, [
          el("p", { class: "lxa-stat-n", text: s[1] }),
          el("p", { class: "lxa-stat-l", text: s[0] }),
          el("p", { class: "lxa-stat-s", text: s[2] }),
        ]);
      })
    );
  }
  function tabs() {
    var c = data.counts;
    var list = [
      ["reports", "Reports", c.reports_open],
      ["comments", "Comments", c.comments],
      ["members", "Members", c.members],
      ["articles", "Articles", data.articles.length],
    ];
    return el(
      "nav",
      { class: "jr-topics lxa-tabs", "aria-label": "Dashboard sections" },
      list.map(function (t) {
        return el(
          "button",
          {
            type: "button",
            class: "jr-topic" + (tab === t[0] ? " is-on" : ""),
            on: {
              click: function () {
                tab = t[0];
                render();
              },
            },
          },
          [t[1], el("span", { text: t[2] })]
        );
      })
    );
  }
  function empty(text) {
    return el("p", { class: "lxa-empty", text: text });
  }

  function viewReports() {
    if (!data.reports.length) return empty("No reports yet.");
    return el(
      "div",
      { class: "lxa-list" },
      data.reports.map(function (r) {
        var open = r.status === "open";
        var isC = r.kind === "comment";
        return el("article", { class: "lxa-card" + (open ? "" : " is-done") }, [
          el("div", { class: "lxa-card-top" }, [
            badge(isC ? "Comment report" : "Problem", isC ? "is-warn" : "is-info"),
            open ? null : badge("Resolved", "is-ok"),
            el("span", { class: "lxa-muted", text: fmt(r.created_at) }),
            el("span", { class: "lxa-muted" }, ["on ", postLink(r.post_slug)]),
          ]),
          r.message ? el("p", { class: "lxa-msg", text: r.message }) : null,
          isC && r.comment_body
            ? el("blockquote", { class: "lx-quote" }, [
                el("b", { text: (r.comment_author || "?") + ": " }),
                r.comment_body,
                r.comment_status === "hidden" ? badge("hidden", "is-muted") : null,
              ])
            : null,
          el(
            "p",
            { class: "lxa-meta" },
            [
              "From ",
              el("b", { text: r.reporter || "guest" }),
              r.contact ? [" · ", el("a", { href: "mailto:" + r.contact, text: r.contact })] : null,
              r.user_agent ? el("span", { class: "lxa-ua", title: r.user_agent, text: " · " + shortUA(r.user_agent) }) : null,
            ].flat()
          ),
          el("div", { class: "lxa-card-actions" }, [
            isC && r.comment_status === "visible"
              ? btn(
                  "Hide comment",
                  function () {
                    act("/admin/comment", { id: r.comment_id, action: "hide" });
                  },
                  "is-danger"
                )
              : null,
            btn(open ? "Mark resolved" : "Reopen", function () {
              act("/admin/report", { id: r.id, action: open ? "done" : "open" });
            }),
            btn(
              "Delete",
              function () {
                act("/admin/report", { id: r.id, action: "delete" }, "Delete this report?");
              },
              "is-quiet"
            ),
          ]),
        ]);
      })
    );
  }
  function shortUA(ua) {
    var b = /Edg\//.test(ua)
      ? "Edge"
      : /Chrome\//.test(ua)
        ? "Chrome"
        : /Firefox\//.test(ua)
          ? "Firefox"
          : /Safari\//.test(ua)
            ? "Safari"
            : "Browser";
    var o = /Android/.test(ua)
      ? "Android"
      : /iPhone|iPad/.test(ua)
        ? "iOS"
        : /Mac OS/.test(ua)
          ? "macOS"
          : /Windows/.test(ua)
            ? "Windows"
            : /Linux/.test(ua)
              ? "Linux"
              : "";
    return b + (o ? " on " + o : "");
  }

  function viewComments() {
    if (!data.comments.length) return empty("No comments yet.");
    return el(
      "div",
      { class: "lxa-list" },
      data.comments.map(function (c) {
        var hidden = c.status === "hidden";
        return el("article", { class: "lxa-card" + (hidden ? " is-done" : "") }, [
          el("div", { class: "lxa-card-top" }, [
            av(c),
            el("b", { text: c.name || c.email }),
            el("span", { class: "lxa-muted", text: c.email }),
            el("span", { class: "lxa-muted", text: fmt(c.created_at) }),
            el("span", { class: "lxa-muted" }, ["on ", postLink(c.post_slug)]),
            c.parent_id ? badge("reply", "is-muted") : null,
            hidden ? badge("hidden", "is-muted") : null,
            +c.reports ? badge(c.reports + " report" + (c.reports > 1 ? "s" : ""), "is-warn") : null,
            +c.is_banned ? badge("banned", "is-danger") : null,
          ]),
          el("p", { class: "lxa-msg", text: c.body }),
          el("div", { class: "lxa-card-actions" }, [
            btn(hidden ? "Show" : "Hide", function () {
              act("/admin/comment", { id: c.id, action: hidden ? "show" : "hide" });
            }),
            btn(
              "Delete",
              function () {
                act("/admin/comment", { id: c.id, action: "delete" }, "Delete this comment and its replies permanently?");
              },
              "is-danger"
            ),
          ]),
        ]);
      })
    );
  }

  function viewMembers() {
    var q = filter.toLowerCase();
    var rows = data.members.filter(function (m) {
      return !q || [m.name, m.email, m.organization, m.job_title, m.city, m.interests].join(" ").toLowerCase().indexOf(q) >= 0;
    });
    var tools = el("div", { class: "lxa-tools" }, [
      el("input", {
        type: "search",
        class: "lxa-search",
        placeholder: "Search name, organisation, city…",
        value: filter,
        on: {
          input: function (e) {
            filter = e.target.value;
            var pos = e.target.selectionStart;
            render();
            var s = root.querySelector(".lxa-search");
            s.focus();
            s.setSelectionRange(pos, pos);
          },
        },
      }),
      el("a", { class: "lx-btn is-ghost", href: API + "/admin/members.csv", text: "Download CSV" }),
    ]);
    var table = el("table", { class: "lxa-table" }, [
      el("thead", {}, [
        el(
          "tr",
          {},
          ["Member", "Work", "City", "Networking", "Joined", "Last sign-in", "Comments", ""].map(function (h) {
            return el("th", { text: h });
          })
        ),
      ]),
      el(
        "tbody",
        {},
        rows.map(function (m) {
          return el("tr", { class: +m.is_banned ? "is-banned" : "" }, [
            el("td", {}, [
              el("div", { class: "lxa-who" }, [
                av(m),
                el(
                  "div",
                  {},
                  [
                    el("b", { text: m.name || "—" }),
                    +m.is_admin ? badge("editor", "is-info") : null,
                    +m.is_banned ? badge("banned", "is-danger") : null,
                    !+m.profile_done ? badge("no profile", "is-muted") : null,
                    el("br"),
                    el("a", { href: "mailto:" + m.email, class: "lxa-muted", text: m.email }),
                    m.linkedin ? [" · ", el("a", { href: m.linkedin, target: "_blank", rel: "noopener", text: "LinkedIn" })] : null,
                  ].flat()
                ),
              ]),
            ]),
            el("td", {}, [
              m.job_title || "",
              m.job_title && m.organization ? el("br") : null,
              el("span", { class: "lxa-muted", text: m.organization || "" }),
            ]),
            el("td", { text: m.city || "" }),
            el("td", {}, [+m.networking_ok ? badge("yes", "is-ok") : el("span", { class: "lxa-muted", text: "no" })]),
            el("td", { class: "lxa-nw", text: fmt(m.created_at) }),
            el("td", { class: "lxa-nw", text: m.last_login_at ? fmt(m.last_login_at) : "" }),
            el("td", { text: m.comments }),
            el("td", {}, [
              +m.is_admin
                ? null
                : btn(
                    +m.is_banned ? "Unban" : "Ban",
                    function () {
                      act(
                        "/admin/member",
                        { id: m.id, action: +m.is_banned ? "unban" : "ban" },
                        +m.is_banned ? null : "Ban " + (m.name || m.email) + "? Their comments will be hidden and they will be signed out."
                      );
                    },
                    +m.is_banned ? "" : "is-danger"
                  ),
            ]),
          ]);
        })
      ),
    ]);
    return el("div", {}, [tools, rows.length ? el("div", { class: "lxa-scroll" }, [table]) : empty("No members match.")]);
  }

  function viewArticles() {
    if (!data.articles.length) return empty("No comments or reactions yet.");
    var table = el("table", { class: "lxa-table" }, [
      el("thead", {}, [
        el(
          "tr",
          {},
          ["Article", "Comments", "Insightful", "Useful", "Thanks"].map(function (h) {
            return el("th", { text: h });
          })
        ),
      ]),
      el(
        "tbody",
        {},
        data.articles.map(function (a) {
          return el("tr", {}, [
            el("td", {}, [postLink(a.post_slug)]),
            el("td", { text: a.comments }),
            el("td", { text: a.insightful }),
            el("td", { text: a.useful }),
            el("td", { text: a.thanks }),
          ]);
        })
      ),
    ]);
    return el("div", { class: "lxa-scroll" }, [table]);
  }

  function render() {
    root.innerHTML = "";
    root.appendChild(stats(data.counts));
    root.appendChild(tabs());
    var v = { reports: viewReports, comments: viewComments, members: viewMembers, articles: viewArticles }[tab];
    root.appendChild(v());
  }

  function load() {
    api("/admin/overview").then(
      function (j) {
        data = j;
        gate.hidden = denied.hidden = true;
        render();
      },
      function (e) {
        root.innerHTML = "";
        if (/login/.test(e.message)) gate.hidden = false;
        else if (/admins/.test(e.message)) denied.hidden = false;
        else root.appendChild(empty("Could not load the dashboard: " + e.message));
      }
    );
  }

  function init() {
    root = document.getElementById("lx-admin");
    if (!root || !API) return;
    gate = document.querySelector(".lxa-gate");
    denied = document.querySelector(".lxa-denied");
    document.addEventListener("lx:me", load);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
