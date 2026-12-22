"""Explained output: on seven command cards the telling line of the card's own sample is marked, and a sentence under the
sample says what it means. site_ui.py puts script, style and data into the page; a card is marked when it nears the screen.

OUTPUT: {card name: (line, [telling words], sentence)}. The line stands in the card's sample exactly as written here, and the
sentence says only what the card itself says. A changed sample would make the mark disappear without a word, so
tests/test_explained_output.py holds every line and word to its card. The choices:
  df       two tables in one block: the df -h table comes first and is what "Start with" runs
  vmstat   the second data line, because the card says to ignore the first
  the rest one sample each: the line that names the fault"""

OUTPUT = {
    "df": ("/dev/sdb1                         xfs   500G  490G   10G  98% /data", ["10G", "98%", "/data"],
           "Find the filesystem near 100%: here /data is short of bytes, only 10G of 500G left."),
    "free": ("Mem:           7.8Gi       6.6Gi       142Mi        45Mi       986Mi       812Mi", ["812Mi"],
             "Programs can still get 812 Mi of 7.8 Gi without swapping. That is about 10%: tight."),
    "vmstat": (" 5  3 1672704 139876   2104 1006120 1844 5212 9180  6412 2311 3920 18 11 33 38  0", ["1844", "5212"],
               "1844 KiB per second swapped in, 5212 out: if this lasts several seconds, the working set no longer fits in RAM."),
    "iostat": ("sdb   381.00 48768.00   71.24   128.00 162.00 3112.00  148.92    19.21 21.00  210.33  56.79 100.00", ["148.92", "210.33"],
               "On sdb, writes wait 149 ms and flushes 210 ms: every commit queues behind the backup's reads."),
    "journalctl": ("Oct 03 09:12:41 web01 systemd[1]: Failed to start docker.service - Docker Application Container Engine.",
                   ["Failed to start docker.service"],
                   "This is systemd's verdict, not the daemon's own explanation: read the window again without -p."),
    "systemctl status": ("     Active: activating (auto-restart) (Result: exit-code) since Sat 2026-10-03 10:02:11 UTC; 2s ago",
                         ["activating (auto-restart)"],
                         "activating (auto-restart) is a crash loop; status=1/FAILURE on the next line is the app's own error."),
    "kubectl describe": ("      Reason:       OOMKilled", ["OOMKilled"],
                         "The previous container went over its memory limit and was killed (137 = SIGKILL)."),
}

OUTPUT_JS = r"""/* mark the telling line of a card's own sample and say under it what it means; a card copied into a module box
   brings the mark along and needs only the last step */
window.cvExplain = card => {
  var D = document, d = OUTPUT_DATA[card.querySelector("h3,h4").textContent.split(" \u2014 ")[0]];
  if (d && !card.querySelector(".ol")) Array.from(card.querySelectorAll("pre code")).some(code => {
    var walk = D.createTreeWalker(code, 4), t, at = -1, line, w, note, label;
    while (at < 0 && (t = walk.nextNode())) at = ("\n" + t.data + "\n").indexOf("\n" + d[0] + "\n");
    if (at < 0) return false;
    t = t.splitText(at); t.splitText(d[0].length);
    line = D.createElement("span"); line.className = "ol";
    t.replaceWith(line);
    at = 0;
    d[1].forEach(word => {
      var i = d[0].indexOf(word, at);
      w = D.createElement("strong"); w.textContent = word;
      line.append(d[0].slice(at, i), w); at = i + word.length;
    });
    line.append(d[0].slice(at));
    note = D.createElement("p"); note.className = "on-note no-index";
    label = D.createElement("strong"); label.textContent = "The marked line: ";
    note.append(label, d[2]);
    code.parentNode.after(note);
    return true;
  });
  /* where the sample is wider than its box, bring the last telling word into view */
  d = card.querySelector(".ol strong:last-of-type");
  if (d) [d.closest("code"), d.closest("pre")].forEach(box => {
    var far = d.getBoundingClientRect().right + 16 - box.getBoundingClientRect().right;
    if (far > 0) box.scrollLeft += far;
  });
};
"""

OUTPUT_CSS = r"""/* explained output: the marker in the margin and the underline are the signs besides colour */
#main .ol { background: color-mix(in srgb, currentColor 14%, transparent); }
.ol::before { content: "\25B6"; position: sticky; left: -15px; display: inline-block; width: 13px; margin-left: -13px; font-size: 11px; background: var(--term-bg); }
#main .ol strong { color: inherit; font-weight: 800; text-decoration: underline 2px; text-underline-offset: 3px; }
#main .on-note { margin: -4px 0 16px; padding: 8px 12px; border-left: 4px solid var(--accent); background: var(--accent-soft); color: var(--fg); }
"""
