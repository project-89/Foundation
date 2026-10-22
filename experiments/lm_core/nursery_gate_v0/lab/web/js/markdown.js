// A small Markdown renderer for the program's documents (DESIGN.md sections, the Gate, the biology note) and the lab's
// learning chapters. Supports headings, paragraphs, emphasis, code, links, nested lists, tables, block quotes, rules,
// fenced code, and three lab blocks:
//   ::: eq            a displayed equation (plain Unicode, typeset in the serif)
//   ::: callout KIND Title     (KIND: bio | canon | note)
//   ::: widget NAME {json options}    an interactive widget (learn.js mounts it)
// Everything is escaped; no raw HTML from a document is ever inserted.

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function inline(s) {
  const codes = [];
  s = s.replace(/`([^`]+)`/g, (_, c) => { codes.push(c); return `\u0000${codes.length - 1}\u0000`; });
  s = esc(s);
  s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => {
    const safe = /^(https?:|#|\/)/.test(u) ? u : "#";
    return `<a href="${safe}"${/^https?:/.test(u) ? ' target="_blank" rel="noopener"' : ""}>${t}</a>`;
  });
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  s = s.replace(/(^|[^*\w])\*([^*\n]+)\*(?!\w)/g, "$1<em>$2</em>");
  s = s.replace(/(^|[\s(])_([^_\n]+)_(?=[\s).,;:!?]|$)/g, "$1<em>$2</em>");
  s = s.replace(/\u0000(\d+)\u0000/g, (_, i) => `<code>${esc(codes[+i])}</code>`);
  return s;
}

function table(lines) {
  const cells = (l) => l.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
  const head = cells(lines[0]);
  const body = lines.slice(2).map(cells);
  return `<table><thead><tr>${head.map((c) => `<th>${inline(c)}</th>`).join("")}</tr></thead><tbody>${
    body.map((r) => `<tr>${r.map((c) => `<td>${inline(c)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
}

function list(lines, start) {
  // lines: [{indent, ordered, text}] -> nested HTML
  let i = start;
  const base = lines[i].indent, ordered = lines[i].ordered;
  let out = ordered ? "<ol>" : "<ul>";
  while (i < lines.length && lines[i].indent >= base) {
    if (lines[i].indent > base) {
      const [html, j] = list(lines, i);
      out = out.replace(/<\/li>$/, "") + html + "</li>";
      i = j;
      continue;
    }
    out += `<li>${inline(lines[i].text)}</li>`;
    i++;
  }
  return [out + (ordered ? "</ol>" : "</ul>"), i];
}

export function markdown(src, { widgets = [] } = {}) {
  const L = src.replace(/\r/g, "").split("\n");
  const out = [];
  let i = 0;
  const para = [];
  const flush = () => { if (para.length) { out.push(`<p>${inline(para.join(" "))}</p>`); para.length = 0; } };
  while (i < L.length) {
    const line = L[i];
    const t = line.trim();
    if (!t) { flush(); i++; continue; }
    if (t.startsWith("```")) {
      flush();
      const buf = [];
      i++;
      while (i < L.length && !L[i].trim().startsWith("```")) buf.push(L[i++]);
      i++;
      out.push(`<pre><code>${esc(buf.join("\n"))}</code></pre>`);
      continue;
    }
    if (t.startsWith(":::")) {
      flush();
      const head = t.slice(3).trim();
      if (head.startsWith("widget")) {
        const m = head.match(/^widget\s+([\w-]+)\s*(.*)$/);
        let opts = {};
        try { opts = m && m[2] ? JSON.parse(m[2]) : {}; } catch { opts = {}; }
        widgets.push({ name: m ? m[1] : "", opts });
        out.push(`<div class="widget-slot" data-widget="${widgets.length - 1}"></div>`);
        i++;
        continue;
      }
      const buf = [];
      i++;
      while (i < L.length && L[i].trim() !== ":::") buf.push(L[i++]);
      i++;
      if (head === "eq") out.push(`<span class="eq">${inline(buf.join("<br>")).replace(/&lt;br&gt;/g, "<br>")}</span>`);
      else {
        const m = head.match(/^callout\s+(\w+)\s*(.*)$/);
        const kind = m ? m[1] : "note", title = m ? m[2] : "";
        out.push(`<div class="callout ${kind}">${title ? `<div class="ct">${esc(title)}</div>` : ""}${markdown(buf.join("\n"), { widgets })}</div>`);
      }
      continue;
    }
    const hm = t.match(/^(#{1,4})\s+(.*)$/);
    if (hm) { flush(); out.push(`<h${hm[1].length}>${inline(hm[2])}</h${hm[1].length}>`); i++; continue; }
    if (/^(-{3,}|\*{3,})$/.test(t)) { flush(); out.push("<hr>"); i++; continue; }
    if (t.startsWith("|") && i + 1 < L.length && /^\|?\s*:?-{2,}/.test(L[i + 1].trim())) {
      flush();
      const buf = [];
      while (i < L.length && L[i].trim().startsWith("|")) buf.push(L[i++]);
      out.push(table(buf));
      continue;
    }
    if (t.startsWith(">")) {
      flush();
      const buf = [];
      while (i < L.length && L[i].trim().startsWith(">")) buf.push(L[i++].trim().replace(/^>\s?/, ""));
      out.push(`<blockquote>${inline(buf.join(" "))}</blockquote>`);
      continue;
    }
    if (/^\s*([-*+]|\d+[.)])\s+/.test(line)) {
      flush();
      const items = [];
      while (i < L.length) {
        const l = L[i];
        const m = l.match(/^(\s*)([-*+]|\d+[.)])\s+(.*)$/);
        if (m) { items.push({ indent: m[1].length, ordered: /\d/.test(m[2]), text: m[3] }); i++; continue; }
        if (l.trim() && /^\s{2,}/.test(l) && items.length) { items[items.length - 1].text += " " + l.trim(); i++; continue; }
        break;
      }
      let j = 0;
      while (j < items.length) { const [html, k] = list(items, j); out.push(html); j = k; }
      continue;
    }
    para.push(t);
    i++;
  }
  flush();
  return out.join("\n");
}
