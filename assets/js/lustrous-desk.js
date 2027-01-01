/* Lustrous writing desk (/journal/write/desk/): members write, save and send articles to the editor.
   Relies on lustrous-members.js for sign-in and the profile; listens for its "lx:me" event. */
(function () {
  "use strict";
  var LX = window.LX || {};
  var API = (location.hostname === "localhost" && localStorage.getItem("lx_api")) || LX.api;
  var root,
    gate,
    me = null,
    ID = false,
    dirty = false,
    timer = null;
  var TOPICS = window.LX_TOPICS || [];
  var T_EN = {
    mine: "My articles",
    fresh: "New article",
    none: "No articles yet. Start your first one: a concept, a method, a lesson from the field.",
    untitled: "Untitled",
    words: "words",
    edit: "Edit",
    view: "View",
    del: "Delete",
    delAsk: "Delete this article? This cannot be undone.",
    back: "Back to my articles",
    title: "Title",
    topic: "Topic",
    pick: "Choose a topic",
    lang: "Language",
    summary: "Summary (one or two sentences, shown under the title)",
    body: "Article",
    bodyHint:
      "Written in Markdown: use the buttons above, or type ## for a subheading, **bold**, *italic*, - for a list. Check Preview before sending. Photos: mention them in the text and the editor will ask you for the files.",
    write: "Write",
    preview: "Preview",
    empty: "Nothing to preview yet.",
    tb: { h: "Subheading", b: "Bold", i: "Italic", ul: "List", ol: "Numbered list", q: "Quote", a: "Link" },
    save: "Save draft",
    submit: "Send to the editor",
    submitAsk: "Send this article to the editor? You cannot edit it until the editor replies.",
    saved: "Saved",
    saving: "Saving…",
    unsaved: "Unsaved changes",
    sent: "Sent. The editor will read it and reply here.",
    note: "Note from the editor",
    link: "Read it on Lustrous",
    readonly: "This article is with the editor, so it cannot be edited now.",
    profile: "Complete your member profile first, so readers know who wrote the article.",
    profileBtn: "Complete profile",
    min: "At least 150 words to send.",
    status: {
      draft: "Draft",
      submitted: "With the editor",
      revision: "Needs revision",
      accepted: "Accepted",
      published: "Published",
      declined: "Declined",
    },
  };
  var T_ID = {
    mine: "Artikel saya",
    fresh: "Artikel baru",
    none: "Belum ada artikel. Mulai yang pertama: sebuah konsep, metode, atau pelajaran dari lapangan.",
    untitled: "Tanpa judul",
    words: "kata",
    edit: "Ubah",
    view: "Lihat",
    del: "Hapus",
    delAsk: "Hapus artikel ini? Tindakan ini tidak bisa dibatalkan.",
    back: "Kembali ke artikel saya",
    title: "Judul",
    topic: "Topik",
    pick: "Pilih topik",
    lang: "Bahasa",
    summary: "Ringkasan (satu atau dua kalimat, tampil di bawah judul)",
    body: "Isi artikel",
    bodyHint:
      "Ditulis dengan Markdown: pakai tombol di atas, atau ketik ## untuk subjudul, **tebal**, *miring*, - untuk daftar. Cek Pratinjau sebelum mengirim. Foto: sebutkan di teks, editor akan meminta filenya.",
    write: "Tulis",
    preview: "Pratinjau",
    empty: "Belum ada yang bisa ditampilkan.",
    tb: { h: "Subjudul", b: "Tebal", i: "Miring", ul: "Daftar", ol: "Daftar bernomor", q: "Kutipan", a: "Tautan" },
    save: "Simpan draf",
    submit: "Kirim ke editor",
    submitAsk: "Kirim artikel ini ke editor? Artikel tidak bisa diubah sampai editor membalas.",
    saved: "Tersimpan",
    saving: "Menyimpan…",
    unsaved: "Ada perubahan belum disimpan",
    sent: "Terkirim. Editor akan membacanya dan membalas di sini.",
    note: "Catatan dari editor",
    link: "Baca di Lustrous",
    readonly: "Artikel ini sedang di editor, jadi belum bisa diubah.",
    profile: "Lengkapi profil member terlebih dahulu, agar pembaca tahu siapa penulisnya.",
    profileBtn: "Lengkapi profil",
    min: "Minimal 150 kata untuk dikirim.",
    status: {
      draft: "Draf",
      submitted: "Di editor",
      revision: "Perlu revisi",
      accepted: "Diterima",
      published: "Terbit",
      declined: "Tidak diterima",
    },
  };
  var T = T_EN;
  var BADGE = { draft: "", submitted: "is-info", revision: "is-warn", accepted: "is-ok", published: "is-ok", declined: "is-danger" };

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
    return isNaN(d) ? "" : d.toLocaleDateString(ID ? "id-ID" : "en-GB", { day: "numeric", month: "short", year: "numeric" });
  }
  function topicName(slug) {
    var t = TOPICS.filter(function (x) {
      return x.slug === slug;
    })[0];
    return t ? (ID ? t.name_id || t.name : t.name) : "";
  }
  function words(text) {
    var m = String(text || "")
      .trim()
      .split(/\s+/)
      .filter(Boolean);
    return m.length;
  }
  function badge(status) {
    return el("span", { class: "lxa-badge " + (BADGE[status] || ""), text: T.status[status] || status });
  }
  function note(text, bad) {
    return el("p", { class: "lx-note" + (bad ? " is-bad" : ""), text: text });
  }
  function stopTimer() {
    if (timer) clearInterval(timer);
    timer = null;
    dirty = false;
  }

  // ---- list of my articles
  function showList() {
    stopTimer();
    root.innerHTML = "";
    var head = el("div", { class: "lxd-head" }, [
      el("h2", { text: T.mine }),
      el("button", {
        type: "button",
        class: "lx-btn",
        text: T.fresh,
        on: {
          click: function () {
            showEditor(null);
          },
        },
      }),
    ]);
    root.appendChild(head);
    var list = el("div", { class: "lxa-list" });
    root.appendChild(list);
    api("/submissions").then(
      function (j) {
        var rows = j.submissions || [];
        if (!rows.length) return list.appendChild(el("p", { class: "lxa-empty", text: T.none }));
        rows.forEach(function (s) {
          var editable = s.status === "draft" || s.status === "revision";
          list.appendChild(
            el("article", { class: "lxa-card lxd-card" }, [
              el("div", { class: "lxa-card-top" }, [
                badge(s.status),
                topicName(s.topic) ? el("span", { class: "lxa-muted", text: topicName(s.topic) }) : null,
                el("span", { class: "lxa-muted", text: fmt(s.updated_at) }),
                el("span", { class: "lxa-muted", text: "~" + Math.round((s.chars || 0) / 6) + " " + T.words }),
              ]),
              el("h3", { class: "lxd-title", text: s.title || T.untitled }),
              s.editor_note && s.status !== "draft"
                ? el("div", { class: "lxd-note" + (s.status === "revision" || s.status === "declined" ? " is-warn" : "") }, [
                    el("b", { text: T.note + ": " }),
                    s.editor_note,
                  ])
                : null,
              s.published_url ? el("p", {}, [el("a", { href: s.published_url, text: T.link + " →" })]) : null,
              el("div", { class: "lxa-card-actions" }, [
                el("button", {
                  type: "button",
                  class: "lxa-act",
                  text: editable ? T.edit : T.view,
                  on: {
                    click: function () {
                      showEditor(s.id);
                    },
                  },
                }),
                editable || s.status === "declined"
                  ? el("button", {
                      type: "button",
                      class: "lxa-act is-quiet",
                      text: T.del,
                      on: {
                        click: function () {
                          if (!confirm(T.delAsk)) return;
                          api("/submissions/delete", { id: s.id }).then(showList, function (e) {
                            alert(e.message);
                          });
                        },
                      },
                    })
                  : null,
              ]),
            ])
          );
        });
      },
      function (e) {
        list.appendChild(note(e.message, true));
      }
    );
  }

  // ---- editor
  function field(label, input, hint) {
    return el("label", { class: "lx-field" }, [el("span", { text: label }), input, hint ? el("small", { class: "lxd-hint", text: hint }) : null]);
  }
  function showEditor(id) {
    stopTimer();
    root.innerHTML = "";
    root.appendChild(
      el("p", { class: "lxd-backrow" }, [el("button", { type: "button", class: "lx-linkbtn", text: "← " + T.back, on: { click: leave } })])
    );
    var box = el("div");
    root.appendChild(box);
    if (!id) return renderForm(box, { id: 0, title: "", topic: "", lang: ID ? "id" : "en", summary: "", body: "", status: "draft" });
    api("/submissions/one?id=" + id).then(
      function (j) {
        renderForm(box, j.submission);
      },
      function (e) {
        box.appendChild(note(e.message, true));
      }
    );
  }
  function leave() {
    if (dirty && !confirm(T.unsaved + ". " + T.back + "?")) return;
    showList();
  }
  // ---- Markdown editor: toolbar + Write / Preview tabs
  function md(text) {
    return window.LXmd ? window.LXmd(text) : el("div", { text: text }).innerHTML;
  }
  function bodyBlock(ta, editable) {
    var preview = el("div", { class: "lxm lxd-preview", hidden: true });
    var tools = el("div", { class: "lxd-tools" });
    var tabW, tabP;
    function show(p) {
      preview.hidden = !p;
      ta.hidden = p;
      tools.hidden = p || !editable;
      tabW.classList.toggle("is-on", !p);
      tabP.classList.toggle("is-on", p);
      if (p) preview.innerHTML = ta.value.trim() ? md(ta.value) : '<p class="lxd-state">' + T.empty + "</p>";
    }
    tabW = el("button", {
      type: "button",
      class: "lxd-tab is-on",
      text: T.write,
      on: {
        click: function () {
          show(false);
        },
      },
    });
    tabP = el("button", {
      type: "button",
      class: "lxd-tab",
      text: T.preview,
      on: {
        click: function () {
          show(true);
        },
      },
    });
    function wrap(before, after, fallback) {
      var a = ta.selectionStart,
        b = ta.selectionEnd,
        v = ta.value;
      var sel = v.slice(a, b) || fallback;
      ta.value = v.slice(0, a) + before + sel + after + v.slice(b);
      ta.focus();
      ta.setSelectionRange(a + before.length, a + before.length + sel.length);
      ta.dispatchEvent(new Event("input", { bubbles: true }));
    }
    function prefix(mark) {
      var v = ta.value,
        a = v.lastIndexOf("\n", ta.selectionStart - 1) + 1,
        b = ta.selectionEnd;
      var block = v.slice(a, b) || "";
      var n = 0;
      var done = block
        .split("\n")
        .map(function (l) {
          n++;
          return (typeof mark === "function" ? mark(n) : mark) + l.replace(/^(#{1,4}|[-*]|\d+[.)]|>)\s+/, "");
        })
        .join("\n");
      ta.value = v.slice(0, a) + done + v.slice(b);
      ta.focus();
      ta.setSelectionRange(a, a + done.length);
      ta.dispatchEvent(new Event("input", { bubbles: true }));
    }
    var B = [
      [
        "h",
        "H",
        function () {
          prefix("## ");
        },
      ],
      [
        "b",
        "B",
        function () {
          wrap("**", "**", T.tb.b.toLowerCase());
        },
      ],
      [
        "i",
        "I",
        function () {
          wrap("*", "*", T.tb.i.toLowerCase());
        },
      ],
      [
        "ul",
        "• " + T.tb.ul,
        function () {
          prefix("- ");
        },
      ],
      [
        "ol",
        "1. " + T.tb.ul,
        function () {
          prefix(function (n) {
            return n + ". ";
          });
        },
      ],
      [
        "q",
        "“ ”",
        function () {
          prefix("> ");
        },
      ],
      [
        "a",
        T.tb.a,
        function () {
          wrap("[", "](https://)", T.tb.a.toLowerCase());
        },
      ],
    ];
    B.forEach(function (x) {
      tools.appendChild(
        el("button", {
          type: "button",
          class: "lxd-tool" + (x[0] === "b" ? " lxd-tool-b" : x[0] === "i" ? " lxd-tool-i" : ""),
          title: T.tb[x[0]],
          "aria-label": T.tb[x[0]],
          text: x[1],
          on: { click: x[2] },
        })
      );
    });
    var wrapEl = el("div", { class: "lx-field lxd-editor" }, [
      el("div", { class: "lxd-editor-top" }, [el("span", { text: T.body }), el("div", { class: "lxd-tabs" }, [tabW, tabP])]),
      tools,
      ta,
      preview,
      el("small", { class: "lxd-hint", text: T.bodyHint }),
    ]);
    if (!editable) show(true);
    return wrapEl;
  }

  function renderForm(box, s) {
    var editable = s.status === "draft" || s.status === "revision";
    var title = el("input", { name: "title", value: s.title, maxlength: 200, disabled: !editable });
    var topic = el(
      "select",
      { name: "topic", disabled: !editable },
      [el("option", { value: "", text: T.pick })].concat(
        TOPICS.map(function (t) {
          return el("option", { value: t.slug, text: ID ? t.name_id || t.name : t.name, selected: t.slug === s.topic });
        })
      )
    );
    var lang = el("select", { name: "lang", disabled: !editable }, [
      el("option", { value: "en", text: "English", selected: s.lang === "en" }),
      el("option", { value: "id", text: "Bahasa Indonesia", selected: s.lang === "id" }),
    ]);
    var summary = el("textarea", { name: "summary", rows: 2, maxlength: 400, disabled: !editable });
    summary.value = s.summary || "";
    var body = el("textarea", { name: "body", rows: 22, class: "lxd-body", disabled: !editable });
    body.value = s.body || "";
    var count = el("span", { class: "lxd-count" });
    var state = el("span", { class: "lxd-state" });
    var msg = el("div");
    function updateCount() {
      var n = words(body.value);
      count.textContent = n + " " + T.words + (n < 150 ? " · " + T.min : "");
    }
    updateCount();
    if (!editable) box.appendChild(note(T.readonly));
    if (s.editor_note && s.status !== "draft")
      box.appendChild(
        el("div", { class: "lxd-note" + (s.status === "revision" || s.status === "declined" ? " is-warn" : "") }, [
          el("b", { text: T.note + ": " }),
          s.editor_note,
        ])
      );
    var form = el("form", { class: "lx-form lxd-form" }, [
      el("div", { class: "lxd-status" }, [badge(s.status), state]),
      field(T.title, title),
      el("div", { class: "lx-row" }, [field(T.topic, topic), field(T.lang, lang)]),
      field(T.summary, summary),
      bodyBlock(body, editable),
      el("div", { class: "lxd-foot" }, [count]),
      msg,
    ]);
    if (editable)
      form.appendChild(
        el("div", { class: "lxd-actions" }, [
          el("button", {
            type: "button",
            class: "lx-btn is-ghost",
            text: T.save,
            on: {
              click: function () {
                save("save");
              },
            },
          }),
          el("button", { type: "submit", class: "lx-btn", text: T.submit }),
        ])
      );
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (confirm(T.submitAsk)) save("submit");
    });
    form.addEventListener("input", function () {
      if (!editable) return;
      dirty = true;
      state.textContent = T.unsaved;
      updateCount();
    });
    box.appendChild(form);

    function save(action, quiet) {
      var d = {
        id: s.id || undefined,
        title: title.value,
        topic: topic.value,
        lang: lang.value,
        summary: summary.value,
        body: body.value,
        action: action,
      };
      state.textContent = T.saving;
      return api("/submissions", d).then(
        function (j) {
          s.id = j.submission.id;
          dirty = false;
          msg.innerHTML = "";
          if (action === "submit") {
            stopTimer();
            showList();
            setTimeout(function () {
              root.insertBefore(note(T.sent), root.children[1] || null);
            }, 300);
            return;
          }
          state.textContent = T.saved + " " + new Date().toLocaleTimeString(ID ? "id-ID" : "en-GB", { hour: "2-digit", minute: "2-digit" });
        },
        function (e) {
          state.textContent = T.unsaved;
          if (!quiet) {
            msg.innerHTML = "";
            msg.appendChild(note(e.message, true));
          }
        }
      );
    }
    if (editable)
      timer = setInterval(function () {
        if (dirty && (title.value || body.value)) save("save", true);
      }, 60000);
  }

  function render() {
    if (!me) {
      gate.hidden = false;
      root.innerHTML = "";
      return;
    }
    if (!(me.consent && me.name)) {
      gate.hidden = false;
      gate.querySelector("p").textContent = T.profile;
      gate.querySelector("[data-lx-join]").textContent = T.profileBtn;
      root.innerHTML = "";
      return;
    }
    gate.hidden = true;
    if (!root.childNodes.length) showList();
  }

  function init() {
    root = document.getElementById("lx-desk");
    if (!root || !API) return;
    ID = root.getAttribute("data-lang") === "id";
    T = ID ? T_ID : T_EN;
    gate = document.querySelector(".lxd-gate");
    document.addEventListener("lx:me", function (e) {
      var was = me && me.id;
      me = e.detail;
      if (!me || was !== me.id) root.innerHTML = "";
      render();
    });
    window.addEventListener("beforeunload", function (e) {
      if (dirty) {
        e.preventDefault();
        e.returnValue = "";
      }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
