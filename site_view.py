"""The module view: opening a module shows only that module (spec §7.2, §7.3).

Every `#main > .mod-section` except the shown one carries data-fx-off="m"; focus_site.py's
`[data-fx-off]` rule hides it, and the scrollspy, the Back pill and the reading progress already
skip such sections. The view only ever sets and removes the value "m": focus mode owns "f" and
learning-mode locks own "l". While focus mode reads (#read.…) the view is suspended and holds
nothing; when focus ends it resumes on the module the reader ends up in.

Which module: the hash's element decides (its module), legacy #modN ids map first, a bare or
unknown hash on load shows Home, and after load a hash that names nothing in a module (the skip
link's #main, a stale id, #read.… or an overlay's #map/#drill./#lab.) leaves the shown module as
it is. When the hash names no element in a module (no hash, #read.…, an overlay), a spot that
backnav_site.py saved on the entry (history.state.bnA) names the module instead, before backnav
restores the scroll; the hash always wins when it names one (a saved spot can be stale). Jumps go through the page's jumpTo, which calls
`__view.reveal(el)` first, so the sidebar, search, cross-references and chips switch the view.

History: a sidebar module button and the end card call `__view.open(id, keep)`, which shows the module from its top,
pushes its own entry `#id` and hides the Back pill, which would point into a module no longer shown. Before it pushes,
it saves where the reader was on the entry being left: history.state.vwY = scrollY, merged into what is there
(core.mark; backnav_site.py's keys stay). Back or Forward onto an entry with a vwY shows its module, then scrolls back
to that spot (sync); an entry backnav marked is restored by backnav, and any other gets the browser's own restore.
"From its top" holds for a new switch (sidebar, Next or Previous module, a link), not for history traversal.
Focus: the end card's buttons move keyboard focus to the new module's h1; the sidebar passes keep on the desktop
layout, so focus stays on the module button (a disclosure: Tab goes on into its sub-links), and moves to the h1 only
from the phone drawer, which closes.
A search hit without an id pushes `__view.anchorFor(el)`: the nearest h2/h3 id above it in its module, else the module.

End card: one `nav.vw-end` directly after the shown module, drawn by `show` and removed by `suspend`, so it and focus
mode's `.fx-end` are never on the page together. "Next module" / "‹ Previous" open that module; "Back to top" scrolls to
the top and focuses the module's h1. On the last module it reads "End of the handbook" and offers Home. A button's
label ("Next module: ", "‹ Previous: ") is a span.vw-l before the name, so the two take their own colours; the text
reads as before. "Back to top" leads with its sprite icon (VIEW_ICONS, site_icons.py), built with createElementNS and
aria-hidden; the buttons whose text carries ‹ or › have no icon, so the arrow is not said twice (Task 8 ruling).

First paint: VIEW_BOOT_JS runs in the theme script in the head (in artifact.html too, before the
content); its root classes hide all but Home (vw-boot) or every module for a deep link (vw-deep)
until the view script runs; a load listener drops both. Without JavaScript nothing is hidden.

VIEW_CORE_JS is the DOM-free core (window.__viewCore; module.exports under node, for the tests).
Test hooks: window.__view. The page gets the CSS and script without comments and indentation.
"""
import re

from page_slim import minify_css
from site_icons import UI_ICONS

VIEW_ICONS = (UI_ICONS["top"],)   # drawn by the end card ("Back to top"); the sprite carries it

VIEW_BOOT_JS = ('(function () { var c = document.documentElement.classList, h = location.hash; c.add("vw-boot"); '
                'if (h.length > 1 && !/^#(map([./]|$)|drill\\.|lab\\.)/.test(h)) c.add("vw-deep"); '
                'addEventListener("load", function () { c.remove("vw-boot", "vw-deep"); }); })();')

VIEW_CSS = """
/* module view: until the view script runs (site_view.py); the hiding itself is FOCUS_CSS's [data-fx-off] */
.vw-boot #main > .mod-section ~ .mod-section, .vw-deep #main > .mod-section { display: none; }
/* the end card (spec 8.2, 8.5): the --next-* card in both looks (dark in Bright too); text, edges and rings are
   measured in site_theme (PAIRS, SWEPT, CONTROLS, RINGS). Bright: --card-shadow; Glow: a glow of its border colour
   (--tone-glow is 0% in Bright). On a phone the buttons stack, 44px high. */
.vw-end { display: flex; flex-wrap: wrap; align-items: stretch; gap: 10px; max-width: 1060px; margin: 6px auto 40px;
  padding: 16px 18px; border-radius: 16px; color: var(--next-name); border: 1px solid var(--next-border);
  background: linear-gradient(90deg, var(--next-a), var(--next-b)); box-shadow: var(--card-shadow);
  filter: drop-shadow(0 12px 18px color-mix(in srgb, var(--next-border) var(--tone-glow), transparent));
  transition: transform .15s, box-shadow .15s, filter .15s, background-color .2s; }
.vw-end button { display: flex; flex-direction: column; justify-content: center; gap: 2px; min-height: 40px; padding: 8px 14px;
  border-radius: 12px; font: inherit; text-align: left; cursor: pointer; color: var(--next-name); background: none;
  border: 1px solid color-mix(in srgb, var(--next-label) 60%, transparent); transition: background-color .15s, border-color .15s; }
.vw-end button:hover { border-color: var(--next-label); background: color-mix(in srgb, var(--next-label) 10%, transparent); }
.vw-end button:focus-visible { outline: 2px solid var(--next-label); outline-offset: 2px; }
.vw-end .vw-next { flex: 1 1 260px; font-size: 17px; font-weight: 700; }
.vw-l { font-size: 12.5px; font-weight: 600; color: var(--next-label); }
.vw-end .vw-top { flex-direction: row; align-items: center; gap: 7px; }
.vw-last { flex-basis: 100%; margin: 0; font-weight: 700; color: var(--next-label); }
@media (hover: hover) { .vw-end:hover { transform: translateY(-2px); box-shadow: var(--card-shadow), var(--card-shadow);
  filter: drop-shadow(0 16px 24px color-mix(in srgb, var(--next-border) var(--tone-glow), transparent)); } }
.vw-end:focus-within { transform: translateY(-2px); box-shadow: var(--card-shadow), var(--card-shadow); }
@media (max-width: 900px) { .vw-end { flex-direction: column; } .vw-end button { min-height: 44px; } .vw-end .vw-next { flex: none; } }
@media (prefers-reduced-motion: reduce) { .vw-end, .vw-end button { transition: none; } }
"""

VIEW_CORE_JS = r"""
/* the module view's decisions, DOM-free (site_view.py) */
(function () {
  "use strict";
  var OVER = /^#(map([./]|$)|drill\.|lab\.)/;
  /* kind: home (no or undecodable hash), read (focus mode), overlay (map, drill, lab), id (anything else) */
  function parse(hash, legacy) {
    var h = String(hash || ""), id, m;
    if (h.length < 2) return { kind: "home", id: "" };
    try { id = decodeURIComponent(h.slice(1)); } catch (_) { return { kind: "home", id: "" }; }
    if (/^read\./.test(id)) return { kind: "read", id: id };
    if (OVER.test(h)) return { kind: "overlay", id: id };
    m = /^mod(\d+)$/.exec(id);
    return { kind: "id", id: m && legacy && legacy[m[1]] ? legacy[m[1]] : id };
  }
  /* the module to show, or null: leave the page as it is */
  function pick(p, owner, initial, home) {
    if (p.kind === "home") return home;
    if (p.kind === "id" && owner) return owner;
    return initial ? home : null;
  }
  /* what the view goes by: the hash when it names an element in a module (owner: that module), else the spot
     backnav_site.py saved on this entry (bnA), which can be stale, so only then; saved: backnav restores the
     scroll on this entry, the view does not jump */
  function target(p, owner, state) {
    var s = state || {}, saved = s.bnY != null;
    if (!(p.kind === "id" && owner) && saved && s.bnA) p = { kind: "id", id: s.bnA };
    return { kind: p.kind, id: p.id, saved: saved };
  }
  /* the entry being left keeps the reader's spot (vwY) next to backnav's keys; spot: what Back restores, else null */
  function mark(s, y) { return Object.assign({}, s, { vwY: y }); }
  function spot(s) { return s && typeof s.vwY === "number" ? s.vwY : null; }
  function hidden(order, shown) { return order.filter(function (id) { return id !== shown; }); }
  function next(order, id) { var i = order.indexOf(id); return i >= 0 && i + 1 < order.length ? order[i + 1] : null; }
  function prev(order, id) { var i = order.indexOf(id); return i > 0 ? order[i - 1] : null; }
  /* claude.ai frame, file://: a refused history call must not stop the view */
  function push(h, url) {
    if (!h || typeof h.pushState !== "function") return false;
    try { h.pushState({}, "", url); return true; } catch (_) { return false; }
  }
  var core = { parse: parse, target: target, pick: pick, mark: mark, spot: spot, hidden: hidden, next: next, prev: prev, push: push };
  if (typeof window === "undefined") module.exports = core; else window.__viewCore = core;
})();
"""

VIEW_SCRIPT = r"""<script>
__CORE__
/* One module per view (site_view.py). Test hooks: window.__view. */
(function () {
  "use strict";
  var W = window, D = document, R = D.documentElement, H = history, core = W.__viewCore, main = D.getElementById("main"), OFF = "data-fx-off";
  var secs = main ? [].slice.call(main.querySelectorAll(":scope > .mod-section")) : [];
  if (!core || !secs.length) { R.classList.remove("vw-boot", "vw-deep"); return; }
  var order = secs.map(function (s) { return s.id; }), home = order[0], LEGACY = W.__handbookLegacy || {}, cur = null, off = false;
  var raf = W.requestAnimationFrame || setTimeout, card = null, SVG = "http://www.w3.org/2000/svg";
  function st() { return H.state && typeof H.state === "object" ? H.state : {}; }
  /* the #main > .mod-section an element sits in */
  function modOf(el) { var s = el && el.closest && main.contains(el) ? el.closest(".mod-section") : null; return s && s.parentElement === main ? s : null; }
  /* hide every other module that nobody else hides; un-hide only what the view hid */
  function show(id) {
    var hide = core.hidden(order, id);
    secs.forEach(function (s) {
      if (hide.indexOf(s.id) < 0) { if (s.getAttribute(OFF) === "m") s.removeAttribute(OFF); }
      else if (!s.hasAttribute(OFF)) s.setAttribute(OFF, "m");
    });
    cur = id;
    end(id);
    D.dispatchEvent(new Event("handbook-layout"));
  }
  function sec(id) { return secs[order.indexOf(id)]; }
  /* a sprite icon as SVG elements (no markup string), hidden from assistive tech: the text is the label */
  function ic(name) {
    var s = D.createElementNS(SVG, "svg"), u = D.createElementNS(SVG, "use");
    s.setAttribute("class", "ic"); s.setAttribute("aria-hidden", "true");
    u.setAttribute("href", "#i-" + name);
    s.appendChild(u);
    return s;
  }
  /* label: a span.vw-l before the text ("Next module: " + name), so the two can take their own colours */
  function make(tag, cls, text, go, icon, label) {
    var e = D.createElement(tag);
    e.className = cls; e.textContent = text;
    if (label) e.prepend(make("span", "vw-l", label));
    if (icon) e.prepend(ic(icon));
    if (tag === "button") e.type = "button";
    if (go) e.setAttribute("data-go", go);
    return e;
  }
  /* the end card: one at a time, directly after the shown module; names set as text */
  function end(id) {
    var n = core.next(order, id), p = core.prev(order, id), c;
    if (card) card.remove();
    c = card = D.createElement("nav");
    c.className = "vw-end no-index";
    c.setAttribute("aria-label", "Module navigation");
    if (!n) c.appendChild(make("p", "vw-last", "End of the handbook"));
    c.appendChild(make("button", "vw-next", n ? sec(n).getAttribute("data-title") + " ›" : "Home ›", n || home, null, n && "Next module: "));
    if (p) c.appendChild(make("button", "vw-prev", sec(p).getAttribute("data-title"), p, null, "‹ Previous: "));
    c.appendChild(make("button", "vw-top", "Back to top", null, "arrow-up"));
    sec(id).after(c);
  }
  /* keyboard focus to the module's h1, without scrolling */
  function head(id) {
    var h = sec(id).querySelector("h1");
    if (!h) return;
    if (!h.hasAttribute("tabindex")) h.setAttribute("tabindex", "-1");
    try { h.focus({ preventScroll: true }); } catch (_) { /* old browser */ }
  }
  function own(id) { var m = id ? modOf(D.getElementById(id)) : null; return m && m.id; }
  /* core.target on this page: the hash's element, else a saved spot; with the element and its module */
  function target() {
    var p = core.parse(location.hash, LEGACY), t = core.target(p, p.kind === "id" ? own(p.id) : null, st());
    var m = modOf(t.el = t.kind === "id" && t.id ? D.getElementById(t.id) : null);
    t.owner = m && m.id;
    return t;
  }
  /* returns the target when it is in the shown module (on load the caller jumps to it once the boot classes go) */
  function sync(initial) {
    if (off) return null;
    var t = target(), id = core.pick(t, t.owner, initial, home), y = core.spot(st());
    if (id && id !== cur) {
      show(id);
      if (!initial && y != null) { W.scrollTo(0, y); raf(function () { W.scrollTo(0, y); }); }   /* Back onto an entry
        open() left: the module, then where the reader was (again next frame, after the browser's own restore) */
      else if (!initial && !t.saved && t.owner) W.__handbookJump(t.el);
      else if (!initial && t.kind === "home") W.scrollTo(0, 0);   /* these two decide the scroll only for a hash change
        that is not a history traversal (a typed hash, a native link, an emptied or undecodable hash: Home from its top,
        spec 7.3); an entry backnav marked (t.saved) is restored by backnav */
    }
    return t.owner && t.owner === cur ? t.el : null;
  }
  addEventListener("hashchange", function () { sync(false); });
  addEventListener("popstate", function () { sync(false); });
  /* jumpTo calls this first, with null too (a lookup that found nothing): show the target's module, no scroll */
  function reveal(el) {
    if (off || !el) return;
    var m = modOf(el);
    if (m && m.id !== cur) show(m.id);
  }
  /* a sidebar module button, Next module, Previous: the module from its top, on its own history entry (#id); the
     entry left keeps the reader's spot (vwY), so Back returns there; the Back pill would point into a module no longer
     shown. keep: focus stays where it is (the sidebar on the desktop layout) */
  function open(id, keep) {
    var s = sec(id);
    if (!s) return;
    if (W.__backnav) W.__backnav.hide();
    if (location.hash !== "#" + id) {
      try { H.replaceState(core.mark(st(), W.scrollY), ""); } catch (_) { /* file:// */ }
      core.push(H, "#" + id);
    }
    W.__handbookJump(s);
    if (!keep) head(id);
  }
  /* what a search hit's URL names: its own id, else the nearest h2/h3 id above it in its module, else the module */
  function anchorFor(el) {
    var m = modOf(el), a = m ? m.id : "", hs = m ? m.querySelectorAll("h2[id],h3[id]") : [], i;
    if (el.id) return el.id;
    for (i = 0; i < hs.length && hs[i].compareDocumentPosition(el) & 4; i++) a = hs[i].id;
    return a;
  }
  main.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".vw-end button"), go = b && b.getAttribute("data-go");
    if (!b) return;
    if (go) open(go);
    else { W.scrollTo(0, 0); head(cur); }
  });
  /* focus mode takes the page: hold nothing (and no end card: focus mode draws its own) */
  function suspend() {
    off = true; cur = null;
    if (card) { card.remove(); card = null; }
    secs.forEach(function (s) { if (s.getAttribute(OFF) === "m") s.removeAttribute(OFF); });
  }
  /* focus mode ended: the hash's module (exit() has just written it), else a saved spot's, else the module of
     fallbackId, else Home */
  function resume(fallbackId) {
    off = false;
    var t = target(), id = core.pick(t, t.owner, false, home), f = modOf(fallbackId ? D.getElementById(fallbackId) : null);
    show(id || (f ? f.id : home));
  }
  var t0 = sync(true);
  R.classList.remove("vw-boot", "vw-deep");
  if (t0) raf(function () { W.__handbookJump(t0); });
  W.__view = { reveal: reveal, suspend: suspend, resume: resume, open: open, anchorFor: anchorFor, shown: function () { return cur; }, core: core };
})();
</script>"""


def _compact(src):
    """Drop /* comments */ and indentation, as backnav_site.py does: readable here, small in the page."""
    return re.sub(r"\n[ \t]+", "\n", re.sub(r"[ \t]*/\*.*?\*/", "", src, flags=re.S))


VIEW_CSS, VIEW_CORE_JS = minify_css(VIEW_CSS) + "\n", _compact(VIEW_CORE_JS)
VIEW_SCRIPT = _compact(VIEW_SCRIPT).replace("__CORE__", VIEW_CORE_JS.strip(), 1)
