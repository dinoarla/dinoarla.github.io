/* Lustrous membership: Google sign-in, member profile, reactions and comments.
   Talks to the PHP API at window.LX.api (api.dinoarla.com). No build step, no dependencies.
   Hooks in the page:
     [data-lx-join]        button that opens the join / account dialog
     [data-lx-post="slug"] discussion block on an article (reactions + comments) */
(function () {
  "use strict";
  var LX = window.LX || {};
  // Local testing only: point the page at a mock API with localStorage.lx_api = "http://localhost:8766"
  var API = (location.hostname === "localhost" && localStorage.getItem("lx_api")) || LX.api;
  var DEV = /^http:\/\/localhost/.test(API || "");
  var ID = LX.lang === "id";
  var T = ID
    ? {
        join: "Gabung Lustrous",
        joinLead: "Gratis. Komentari artikel, beri reaksi, dan terhubung dengan para insinyur serta peneliti energi.",
        agree: "Dengan bergabung, Anda menyetujui",
        privacy: "kebijakan privasi",
        profile: "Lengkapi profil",
        profileLead: "Nama Anda tampil di komentar. Data lain hanya dilihat editor Lustrous.",
        name: "Nama",
        org: "Instansi",
        job: "Jabatan",
        city: "Kota",
        li: "LinkedIn (opsional)",
        interests: "Minat (opsional)",
        consent: "Saya sudah membaca dan menyetujui kebijakan privasi Lustrous.",
        networking: "Editor Lustrous boleh menghubungi saya untuk kolaborasi atau undangan menulis.",
        save: "Simpan",
        account: "Akun Lustrous",
        edit: "Ubah profil",
        logout: "Keluar",
        del: "Hapus akun",
        delAsk: "Hapus akun beserta semua komentar dan reaksi Anda? Tindakan ini tidak bisa dibatalkan.",
        csv: "Unduh data member (CSV)",
        dash: "Dashboard admin",
        desk: "Meja tulis",
        hi: "Halo",
        discussion: "Diskusi",
        noComments: "Belum ada komentar. Jadilah yang pertama.",
        write: "Tulis komentar…",
        post: "Kirim",
        reply: "Balas",
        cancel: "Batal",
        joinToTalk: "Gabung untuk berkomentar",
        completeToTalk: "Lengkapi profil untuk berkomentar",
        insightful: "Mencerahkan",
        useful: "Bermanfaat",
        thanks: "Terima kasih",
        close: "Tutup",
        offline: "Layanan member sedang tidak bisa dihubungi. Coba lagi nanti.",
        devLogin: "Login uji (lokal)",
        report: "Laporkan",
        trouble: "Tidak bisa berkomentar atau masuk?",
        reportProblem: "Laporkan masalah",
        problemTitle: "Laporkan masalah",
        problemLead:
          "Ceritakan apa yang terjadi, misalnya tombol Google tidak muncul atau komentar gagal terkirim. Laporan langsung sampai ke editor Lustrous.",
        problemMsg: "Apa yang terjadi?",
        commentTitle: "Laporkan komentar ini",
        commentLead: "Editor Lustrous akan meninjau komentar ini. Identitas Anda tidak ditampilkan ke penulis komentar.",
        commentMsg: "Alasan (opsional): spam, kasar, menyesatkan…",
        contact: "Email untuk dibalas (opsional)",
        send: "Kirim laporan",
        thanks2: "Terima kasih, laporan Anda sudah terkirim.",
      }
    : {
        join: "Join Lustrous",
        joinLead: "Free. Comment on articles, react, and connect with engineers and researchers in energy.",
        agree: "By joining you agree to the",
        privacy: "privacy policy",
        profile: "Complete your profile",
        profileLead: "Your name shows on your comments. Everything else is seen only by the Lustrous editor.",
        name: "Name",
        org: "Organisation",
        job: "Job title",
        city: "City",
        li: "LinkedIn (optional)",
        interests: "Interests (optional)",
        consent: "I have read and accept the Lustrous privacy policy.",
        networking: "The Lustrous editor may contact me about collaboration or writing invitations.",
        save: "Save",
        account: "Lustrous account",
        edit: "Edit profile",
        logout: "Sign out",
        del: "Delete account",
        delAsk: "Delete your account with all your comments and reactions? This cannot be undone.",
        csv: "Download member data (CSV)",
        dash: "Admin dashboard",
        desk: "Writing desk",
        hi: "Hi",
        discussion: "Discussion",
        noComments: "No comments yet. Be the first.",
        write: "Write a comment…",
        post: "Post",
        reply: "Reply",
        cancel: "Cancel",
        joinToTalk: "Join to comment",
        completeToTalk: "Complete your profile to comment",
        insightful: "Insightful",
        useful: "Useful",
        thanks: "Thanks",
        close: "Close",
        offline: "The member service cannot be reached right now. Please try again later.",
        devLogin: "Test login (local)",
        report: "Report",
        trouble: "Can't comment or sign in?",
        reportProblem: "Report a problem",
        problemTitle: "Report a problem",
        problemLead:
          "Tell us what happened, for example the Google button does not appear or your comment will not post. Reports go straight to the Lustrous editor.",
        problemMsg: "What happened?",
        commentTitle: "Report this comment",
        commentLead: "The Lustrous editor will review this comment. The comment's author will not see who reported it.",
        commentMsg: "Reason (optional): spam, abusive, misleading…",
        contact: "Email for a reply (optional)",
        send: "Send report",
        thanks2: "Thank you, your report has been sent.",
      };
  var KINDS = ["insightful", "useful", "thanks"];
  var me = null;
  var ready = null;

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
      if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return n;
  }

  function api(path, body, method) {
    var post = body !== undefined || method === "POST";
    return fetch(API + path, {
      method: post ? "POST" : "GET",
      credentials: "include",
      headers: post ? { "Content-Type": "application/json", "X-Lustrous": "1" } : {},
      body: post ? JSON.stringify(body || {}) : undefined,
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

  function loadMe() {
    if (!ready)
      ready = api("/me")
        .then(function (j) {
          me = j.member;
          return me;
        })
        .catch(function () {
          me = null;
          return null;
        });
    return ready;
  }
  function profileDone() {
    return me && me.consent && me.name;
  }

  // ---- dialog
  var dlg, box;
  function openDialog(render) {
    if (!dlg) {
      box = el("div", { class: "lx-box", role: "document" });
      dlg = el("div", { class: "lx-dialog", role: "dialog", "aria-modal": "true", hidden: true }, [box]);
      dlg.addEventListener("click", function (e) {
        if (e.target === dlg) closeDialog();
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && !dlg.hidden) closeDialog();
      });
      document.body.appendChild(dlg);
    }
    box.innerHTML = "";
    box.appendChild(el("button", { class: "lx-x", type: "button", "aria-label": T.close, on: { click: closeDialog } }, ["×"]));
    render(box);
    dlg.hidden = false;
    document.documentElement.classList.add("lx-lock");
  }
  function closeDialog() {
    if (dlg) dlg.hidden = true;
    document.documentElement.classList.remove("lx-lock");
  }
  function mark() {
    return el("p", { class: "lx-mark" }, ["lustrous"]);
  }
  function note(msg, bad) {
    return el("p", { class: "lx-note" + (bad ? " is-bad" : ""), text: msg });
  }

  function showJoin() {
    openDialog(function (b) {
      b.appendChild(mark());
      b.appendChild(el("h2", { text: T.join }));
      b.appendChild(el("p", { class: "lx-lead", text: T.joinLead }));
      var slot = el("div", { class: "lx-google" });
      b.appendChild(slot);
      var msg = el("div");
      b.appendChild(msg);
      b.appendChild(el("p", { class: "lx-fine" }, [T.agree + " ", el("a", { href: LX.privacy, text: T.privacy }), "."]));
      b.appendChild(troubleLine());
      var done = function (j) {
        me = j.member;
        ready = Promise.resolve(me);
        refreshAll();
        profileDone() ? closeDialog() : showProfile();
      };
      var fail = function (e) {
        msg.innerHTML = "";
        msg.appendChild(note(e.message || T.offline, true));
      };
      if (DEV) {
        slot.appendChild(
          el("button", {
            class: "lx-btn",
            type: "button",
            text: T.devLogin,
            on: {
              click: function () {
                api("/auth/dev", {}).then(done, fail);
              },
            },
          })
        );
        return;
      }
      loadGsi().then(
        function () {
          google.accounts.id.initialize({
            client_id: LX.gid,
            callback: function (r) {
              api("/auth/google", { credential: r.credential }).then(done, fail);
            },
          });
          google.accounts.id.renderButton(slot, {
            theme: "outline",
            size: "large",
            shape: "pill",
            text: "continue_with",
            width: 280,
            locale: ID ? "id" : "en",
          });
        },
        function () {
          fail(new Error(T.offline));
        }
      );
    });
  }

  var gsi;
  function loadGsi() {
    if (!gsi)
      gsi = new Promise(function (ok, no) {
        var s = document.createElement("script");
        s.src = "https://accounts.google.com/gsi/client";
        s.async = true;
        s.onload = ok;
        s.onerror = no;
        document.head.appendChild(s);
      });
    return gsi;
  }

  function field(label, name, value, attrs) {
    return el("label", { class: "lx-field" }, [
      el("span", { text: label }),
      el("input", Object.assign({ name: name, value: value || "", autocomplete: "off" }, attrs || {})),
    ]);
  }
  function showProfile() {
    openDialog(function (b) {
      b.appendChild(mark());
      b.appendChild(el("h2", { text: T.profile }));
      b.appendChild(el("p", { class: "lx-lead", text: T.profileLead }));
      var m = me || {};
      var f = el("form", { class: "lx-form" }, [
        field(T.name, "name", m.name, { required: true, maxlength: 120 }),
        el("div", { class: "lx-row" }, [
          field(T.org, "organization", m.organization, { maxlength: 160 }),
          field(T.job, "job_title", m.job_title, { maxlength: 160 }),
        ]),
        el("div", { class: "lx-row" }, [
          field(T.city, "city", m.city, { maxlength: 120 }),
          field(T.li, "linkedin", m.linkedin, { type: "url", placeholder: "https://www.linkedin.com/in/…", maxlength: 255 }),
        ]),
        field(T.interests, "interests", m.interests, { maxlength: 255 }),
        el("label", { class: "lx-check" }, [
          el("input", { type: "checkbox", name: "consent", checked: !!m.consent, required: true }),
          el("span", {}, [T.consent.replace(/\.$/, "") + " (", el("a", { href: LX.privacy, target: "_blank", text: T.privacy }), ")."]),
        ]),
        el("label", { class: "lx-check" }, [
          el("input", { type: "checkbox", name: "networking_ok", checked: !!m.networking_ok }),
          el("span", { text: T.networking }),
        ]),
      ]);
      var msg = el("div");
      f.appendChild(msg);
      f.appendChild(el("button", { class: "lx-btn", type: "submit", text: T.save }));
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var d = {};
        ["name", "organization", "job_title", "city", "linkedin", "interests"].forEach(function (k) {
          d[k] = f.elements[k].value;
        });
        d.consent = f.elements.consent.checked;
        d.networking_ok = f.elements.networking_ok.checked;
        api("/me", d).then(
          function (j) {
            me = j.member;
            refreshAll();
            closeDialog();
          },
          function (err) {
            msg.innerHTML = "";
            msg.appendChild(note(err.message, true));
          }
        );
      });
      b.appendChild(f);
    });
  }

  function showAccount() {
    openDialog(function (b) {
      b.appendChild(mark());
      var head = el("div", { class: "lx-me" }, [
        avatar(me, 56),
        el("div", {}, [el("h2", { text: me.name || me.email }), el("p", { class: "lx-lead", text: me.email })]),
      ]);
      b.appendChild(head);
      var list = el("div", { class: "lx-actions" }, [
        el("button", { class: "lx-btn", type: "button", text: T.edit, on: { click: showProfile } }),
        el("button", {
          class: "lx-btn is-ghost",
          type: "button",
          text: T.logout,
          on: {
            click: function () {
              api("/auth/logout", {}).finally(function () {
                me = null;
                ready = Promise.resolve(null);
                refreshAll();
                closeDialog();
              });
            },
          },
        }),
      ]);
      list.appendChild(el("a", { class: "lx-btn is-ghost", href: LX.desk || "/journal/write/desk/", text: T.desk }));
      if (me.is_admin) list.appendChild(el("a", { class: "lx-btn is-ghost", href: LX.admin || "/journal/admin/", text: T.dash }));
      b.appendChild(list);
      b.appendChild(
        el("button", {
          class: "lx-link-danger",
          type: "button",
          text: T.del,
          on: {
            click: function () {
              if (!confirm(T.delAsk)) return;
              api("/me/delete", {}).then(
                function () {
                  me = null;
                  ready = Promise.resolve(null);
                  refreshAll();
                  closeDialog();
                },
                function (e) {
                  alert(e.message);
                }
              );
            },
          },
        })
      );
    });
  }

  function currentPost() {
    var t = document.querySelector("[data-lx-post]");
    return t ? t.getAttribute("data-lx-post") : "";
  }
  function troubleLine() {
    return el("p", { class: "lx-trouble" }, [
      T.trouble + " ",
      el("button", {
        type: "button",
        class: "lx-linkbtn",
        text: T.reportProblem,
        on: {
          click: function () {
            showReport({ kind: "problem", post: currentPost() });
          },
        },
      }),
    ]);
  }
  // opts: {kind: "problem"|"comment", post, comment}
  function showReport(opts) {
    var isComment = opts.kind === "comment";
    openDialog(function (b) {
      b.appendChild(mark());
      b.appendChild(el("h2", { text: isComment ? T.commentTitle : T.problemTitle }));
      b.appendChild(el("p", { class: "lx-lead", text: isComment ? T.commentLead : T.problemLead }));
      if (isComment) b.appendChild(el("blockquote", { class: "lx-quote" }, [el("b", { text: opts.comment.name + ": " }), opts.comment.body]));
      var ta = el("textarea", {
        name: "message",
        rows: 4,
        maxlength: 2000,
        required: !isComment,
        placeholder: isComment ? T.commentMsg : T.problemMsg,
      });
      var f = el("form", { class: "lx-form" }, [el("label", { class: "lx-field" }, [ta])]);
      if (!me)
        f.appendChild(field(T.contact, "contact", "", { type: "email", maxlength: 190, placeholder: ID ? "nama@contoh.com" : "name@example.com" }));
      var msg = el("div");
      f.appendChild(msg);
      f.appendChild(el("button", { class: "lx-btn", type: "submit", text: T.send }));
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var d = { kind: opts.kind, post: opts.post || "", message: ta.value };
        if (isComment) d.comment_id = opts.comment.id;
        if (f.elements.contact) d.contact = f.elements.contact.value;
        api("/reports", d).then(
          function () {
            f.innerHTML = "";
            f.appendChild(note(T.thanks2));
          },
          function (err) {
            msg.innerHTML = "";
            msg.appendChild(note(err.message, true));
          }
        );
      });
      b.appendChild(f);
      ta.focus();
    });
  }

  function avatar(m, size) {
    var initials = (m && m.name ? m.name : "?")
      .split(/\s+/)
      .map(function (w) {
        return w[0];
      })
      .slice(0, 2)
      .join("")
      .toUpperCase();
    if (m && m.avatar_url)
      return el("img", { class: "lx-av", src: m.avatar_url, alt: "", width: size, height: size, referrerpolicy: "no-referrer", loading: "lazy" });
    return el("span", { class: "lx-av is-initials", style: "width:" + size + "px;height:" + size + "px", text: initials });
  }

  function openFromButton() {
    loadMe().then(function () {
      if (!me) showJoin();
      else if (!profileDone()) showProfile();
      else showAccount();
    });
  }

  // ---- join buttons
  function refreshJoin() {
    var first = me ? (me.name || me.email).split(/\s+/)[0] : "";
    document.querySelectorAll("[data-lx-join]:not([data-lx-nav])").forEach(function (b) {
      if (!b.dataset.lxLabel) b.dataset.lxLabel = b.textContent.trim();
      b.textContent = me ? T.hi + ", " + first : b.dataset.lxLabel;
      b.classList.toggle("is-member", !!me);
    });
    // account button in the navbar and the mobile menu: only while signed in
    document.querySelectorAll("[data-lx-nav]").forEach(function (b) {
      var slot = b.closest(".lx-nav-me") || b;
      slot.hidden = !me;
      b.innerHTML = "";
      if (!me) return;
      b.title = T.hi + ", " + first;
      b.appendChild(avatar(me, 30));
      if (b.classList.contains("lx-mnav-btn")) b.appendChild(el("span", { text: T.hi + ", " + first }));
    });
    // remember on this device that someone signed in, so pages without Lustrous content
    // only ask the API when it matters
    try {
      if (me) localStorage.setItem("lx_in", "1");
      else localStorage.removeItem("lx_in");
    } catch (e) {}
    document.dispatchEvent(new CustomEvent("lx:me", { detail: me }));
  }

  // ---- discussion block on articles
  var talks = [];
  function fmtDate(s) {
    var d = new Date(String(s).replace(" ", "T") + "Z");
    return isNaN(d) ? "" : d.toLocaleDateString(ID ? "id-ID" : "en-GB", { day: "numeric", month: "short", year: "numeric" });
  }
  function Talk(root) {
    this.root = root;
    this.slug = root.getAttribute("data-lx-post");
    this.reacts = el("div", { class: "lx-reacts" });
    this.list = el("div", { class: "lx-comments" });
    this.composer = el("div", { class: "lx-composer" });
    root.appendChild(el("h2", { class: "lx-talk-h" }, [T.discussion, el("span", { class: "lx-count" })]));
    root.appendChild(this.reacts);
    root.appendChild(this.list);
    root.appendChild(this.composer);
    root.appendChild(troubleLine());
    this.load();
  }
  Talk.prototype.load = function () {
    var t = this;
    Promise.all([api("/reactions?post=" + encodeURIComponent(t.slug)), api("/comments?post=" + encodeURIComponent(t.slug))]).then(
      function (r) {
        t.renderReacts(r[0]);
        t.comments = r[1].comments || [];
        t.renderComments();
        t.renderComposer();
      },
      function () {
        t.list.innerHTML = "";
        t.list.appendChild(note(T.offline));
      }
    );
  };
  Talk.prototype.renderReacts = function (r) {
    var t = this;
    t.reacts.innerHTML = "";
    KINDS.forEach(function (k) {
      var on = (r.mine || []).indexOf(k) >= 0;
      var n = (r.counts && r.counts[k]) || 0;
      t.reacts.appendChild(
        el(
          "button",
          {
            type: "button",
            class: "lx-react" + (on ? " is-on" : ""),
            "aria-pressed": on ? "true" : "false",
            on: {
              click: function () {
                if (!me) return showJoin();
                if (!profileDone()) return showProfile();
                api("/reactions", { post: t.slug, kind: k }).then(function () {
                  return api("/reactions?post=" + encodeURIComponent(t.slug)).then(function (x) {
                    t.renderReacts(x);
                  });
                });
              },
            },
          },
          [T[k], el("span", { text: String(n) })]
        )
      );
    });
  };
  Talk.prototype.renderComments = function () {
    var t = this,
      byParent = {};
    t.list.innerHTML = "";
    t.root.querySelector(".lx-count").textContent = t.comments.length ? " · " + t.comments.length : "";
    if (!t.comments.length) {
      t.list.appendChild(el("p", { class: "lx-empty", text: T.noComments }));
      return;
    }
    t.comments.forEach(function (c) {
      var p = c.parent_id || 0;
      (byParent[p] = byParent[p] || []).push(c);
    });
    (byParent[0] || []).forEach(function (c) {
      var item = t.comment(c, true);
      (byParent[c.id] || []).forEach(function (r) {
        item.querySelector(".lx-replies").appendChild(t.comment(r, false));
      });
      t.list.appendChild(item);
    });
  };
  Talk.prototype.comment = function (c, top) {
    var t = this;
    var who = [c.job_title, c.organization].filter(Boolean).join(" · ");
    var node = el("article", { class: "lx-c" }, [
      avatar(c, 40),
      el("div", { class: "lx-c-body" }, [
        el("p", { class: "lx-c-head" }, [
          el("b", { text: c.name }),
          who ? el("span", { text: " · " + who }) : null,
          el("time", { text: fmtDate(c.created_at) }),
        ]),
        el("p", { class: "lx-c-text", text: c.body }),
        el("div", { class: "lx-c-actions" }, [
          top
            ? el("button", {
                type: "button",
                class: "lx-c-reply",
                text: T.reply,
                on: {
                  click: function () {
                    t.renderComposer(c);
                  },
                },
              })
            : null,
          el("button", {
            type: "button",
            class: "lx-c-report",
            text: T.report,
            on: {
              click: function () {
                showReport({ kind: "comment", post: t.slug, comment: c });
              },
            },
          }),
        ]),
        top ? el("div", { class: "lx-replies" }) : null,
      ]),
    ]);
    return node;
  };
  Talk.prototype.renderComposer = function (parent) {
    var t = this;
    t.composer.innerHTML = "";
    if (!me || !profileDone()) {
      t.composer.appendChild(
        el("button", {
          class: "lx-btn",
          type: "button",
          text: me ? T.completeToTalk : T.joinToTalk,
          on: {
            click: function () {
              me ? showProfile() : showJoin();
            },
          },
        })
      );
      return;
    }
    var ta = el("textarea", { rows: 3, maxlength: 3000, placeholder: parent ? T.reply + " " + parent.name + "…" : T.write });
    var msg = el("div");
    var f = el("form", { class: "lx-compose" }, [
      avatar(me, 40),
      el("div", { class: "lx-compose-main" }, [
        ta,
        msg,
        el("div", { class: "lx-compose-actions" }, [
          parent
            ? el("button", {
                class: "lx-btn is-ghost",
                type: "button",
                text: T.cancel,
                on: {
                  click: function () {
                    t.renderComposer();
                  },
                },
              })
            : null,
          el("button", { class: "lx-btn", type: "submit", text: T.post }),
        ]),
      ]),
    ]);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var body = { post: t.slug, body: ta.value };
      if (parent) body.parent_id = parent.id;
      api("/comments", body).then(
        function () {
          ta.value = "";
          t.load();
        },
        function (err) {
          msg.innerHTML = "";
          msg.appendChild(note(err.message, true));
        }
      );
    });
    t.composer.appendChild(f);
    if (parent) ta.focus();
  };

  function refreshAll() {
    refreshJoin();
    talks.forEach(function (t) {
      t.load();
    });
  }

  function init() {
    if (!API) return;
    document.querySelectorAll("[data-lx-join]").forEach(function (b) {
      b.addEventListener("click", function (e) {
        e.preventDefault();
        openFromButton();
      });
    });
    var signedInBefore = false;
    try {
      signedInBefore = localStorage.getItem("lx_in") === "1";
    } catch (e) {}
    var needed = document.querySelector("[data-lx-post], #lx-admin, #lx-desk, [data-lx-join]:not([data-lx-nav]):not([data-lx-menu])");
    if (!needed && !signedInBefore) ready = Promise.resolve(null);
    loadMe().then(function () {
      refreshJoin();
      document.querySelectorAll("[data-lx-post]").forEach(function (r) {
        talks.push(new Talk(r));
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
