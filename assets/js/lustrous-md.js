/* Small, safe Markdown renderer for the Lustrous writing desk and dashboard.
   Escapes all HTML first, then supports: ## headings, **bold**, *italic*, `code`, [links](https://…),
   - lists, 1. lists, > quotes, ``` code blocks and --- rules. Images are shown as a placeholder, never loaded. */
(function () {
  "use strict";
  function esc(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function inline(s) {
    var codes = [];
    s = s.replace(/`([^`]+)`/g, function (m, c) {
      codes.push(c);
      return "\u0000" + (codes.length - 1) + "\u0000";
    });
    s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, function (m, alt) {
      return '<span class="lxm-img">[' + (alt || "image") + "]</span>";
    });
    s = s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener nofollow">$1</a>');
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/(^|[^*])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
    s = s.replace(/(^|\W)_([^_\s][^_]*)_(?=\W|$)/g, "$1<em>$2</em>");
    return s.replace(/\u0000(\d+)\u0000/g, function (m, i) {
      return "<code>" + codes[+i] + "</code>";
    });
  }
  function render(src) {
    var lines = esc(String(src || "").replace(/\r\n?/g, "\n")).split("\n");
    var out = [],
      para = [],
      list = null,
      quote = [],
      code = null;
    function flushPara() {
      if (para.length) out.push("<p>" + inline(para.join(" ")) + "</p>");
      para = [];
    }
    function flushList() {
      if (list)
        out.push(
          "<" +
            list.tag +
            ">" +
            list.items
              .map(function (i) {
                return "<li>" + inline(i) + "</li>";
              })
              .join("") +
            "</" +
            list.tag +
            ">"
        );
      list = null;
    }
    function flushQuote() {
      if (quote.length) out.push("<blockquote>" + inline(quote.join(" ")) + "</blockquote>");
      quote = [];
    }
    function flushAll() {
      flushPara();
      flushList();
      flushQuote();
    }
    lines.forEach(function (line) {
      if (code !== null) {
        if (/^```/.test(line)) {
          out.push("<pre><code>" + code.join("\n") + "</code></pre>");
          code = null;
        } else code.push(line);
        return;
      }
      if (/^```/.test(line)) {
        flushAll();
        code = [];
        return;
      }
      var m;
      if (!line.trim()) return flushAll();
      if ((m = line.match(/^(#{1,4})\s+(.*)$/))) {
        flushAll();
        var lvl = Math.max(2, m[1].length);
        return out.push("<h" + lvl + ">" + inline(m[2]) + "</h" + lvl + ">");
      }
      if (/^(-{3,}|\*{3,})\s*$/.test(line)) {
        flushAll();
        return out.push("<hr>");
      }
      if ((m = line.match(/^&gt;\s?(.*)$/))) {
        flushPara();
        flushList();
        return quote.push(m[1]);
      }
      if ((m = line.match(/^\s*[-*]\s+(.*)$/)) || (m = line.match(/^\s*\d+[.)]\s+(.*)$/))) {
        flushPara();
        flushQuote();
        var tag = /^\s*\d/.test(line) ? "ol" : "ul";
        if (!list || list.tag !== tag) {
          flushList();
          list = { tag: tag, items: [] };
        }
        return list.items.push(m[1]);
      }
      if (list && /^\s{2,}\S/.test(line)) {
        list.items[list.items.length - 1] += " " + line.trim();
        return;
      }
      flushList();
      flushQuote();
      para.push(line.trim());
    });
    if (code !== null) out.push("<pre><code>" + code.join("\n") + "</code></pre>");
    flushAll();
    return out.join("\n");
  }
  window.LXmd = render;
})();
