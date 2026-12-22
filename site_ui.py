"""Visual layer of the handbook page: build-time decoration, CSS and a small script.

Presentation only. The Markdown, heading ids, anchors, the sidebar, the search
index and the text that "copy" puts on the clipboard are unchanged:

  * every top-level "## " section (submodule) is wrapped in <div class="subm">,
    so it renders as a card that fades in when it scrolls into view;
  * code blocks get a terminal frame (data-lang label). Shell comments are wrapped
    in <i>, "$ command" lines of sample output in <b>, and "← note" annotations in
    <em>, so commands, output and explanations read apart;
  * blockquotes that start with ⚠️ / ✅ / 💡 / ℹ️ … become coloured callouts;
  * each module opens with a breadcrumb and a header (icon tile, group, title, stats),
    "Jump in by symptom" chips where its symptoms sentence has phrases the search finds
    (its other symptoms as text in the same row), then an empty figure slot (FIGURES); its
    cards carry a rail that lights for the section being read, and in BADGE_GROUPS a card
    whose heading starts with its own number ("4. The risk ladder") draws that number as a
    badge (number_badges: the same characters, wrapped in <b>);
  * every sidebar group has a colour tone, shared with its modules (a command-reference
    module has its own: MODULE_TONES; the colours and every theme token are in site_theme.py);
  * the map banner gets a small CSS-3D tower and the home page a launchpad.

Motion respects prefers-reduced-motion; nothing loads from the network.
"""
import html
import json
import re
from html.parser import HTMLParser

from explained_output import OUTPUT, OUTPUT_CSS, OUTPUT_JS
from page_slim import minify_css, minify_script
from site_icons import UI_ICONS, icon

GROUP_TONES = {
    "Start here": "blue",
    "Interview practice": "violet",
    "Labs": "teal",
    "Real incidents & playbooks": "amber",
    "Real-world problems & OSS toolbox": "rose",
    "Learn: fresher → senior": "teal",
    "Command reference": "cyan",
}
# command-reference modules each have their own colour (spec §8.3); sidebar neighbours never share one
MODULE_TONES = {
    "01-storage-disk.md": "amber", "02-network.md": "blue", "03-cpu-performance.md": "rose", "04-memory.md": "pink",
    "05-processes.md": "green", "06-logs-journal.md": "cyan", "07-services-systemd.md": "teal", "08-dns.md": "violet",
    "09-ssh-remote-access.md": "green", "10-users-permissions-security.md": "rose", "11-packages.md": "amber",
    "12-time-ntp.md": "cyan", "13-kernel-system.md": "pink", "14-docker-containers.md": "blue",
    "15-kubernetes.md": "violet", "16-aws-cloud.md": "amber", "17-windows.md": "cyan", "20-macos.md": "pink",
    "18-web-http-tls.md": "teal", "19-cheatsheet.md": "green",
}
# sidebar groups whose cards show their heading's own number as a badge (spec §8.1; owner, 15 December: the badge is
# the heading's number, a heading without one has none); every other group, and the fallback group "More", keeps the
# diamond
BADGE_GROUPS = {"Command reference", "Real incidents & playbooks", "Real-world problems & OSS toolbox",
                "Learn: fresher → senior"}
# module file -> "How it works" figure HTML, shown in the slot after the header; none ships in this refresh
FIGURES: dict[str, str] = {}


def tone_of(group, fname=None):
    """A module's own colour, else its group's, else slate (the colours are site_theme.PALETTE)."""
    return MODULE_TONES.get(fname) or GROUP_TONES.get(group, "slate")


# --------------------------------------------------------------------------- #
# submodule cards: wrap each top-level <h2> section
# --------------------------------------------------------------------------- #
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}
TAG_RE = re.compile(r"<!--.*?-->|<(/?)([a-zA-Z][a-zA-Z0-9-]*)\b(?:[^>\"']|\"[^\"]*\"|'[^']*')*?(/?)>", re.S)


def top_level_h2(body):
    """Offsets of <h2> tags that are not nested in any element, or None when the
    markup does not balance (then the module is left unwrapped)."""
    depth, pos = 0, []
    for m in TAG_RE.finditer(body):
        if m.group(0).startswith("<!--"):
            continue
        close, name, selfclose = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfclose:
            continue
        if close:
            depth -= 1
            if depth < 0:
                return None
        else:
            if name == "h2" and depth == 0:
                pos.append(m.start())
            depth += 1
    return pos if depth == 0 else None


def wrap_submodules(body):
    pos = top_level_h2(body)
    if not pos:
        return body
    out = [body[:pos[0]]]
    for i, p in enumerate(pos):
        end = pos[i + 1] if i + 1 < len(pos) else len(body)
        out.append('<div class="subm">' + body[p:end].rstrip() + "</div>\n")
    return "".join(out)


# --------------------------------------------------------------------------- #
# code blocks: terminal frame + light highlighting
# --------------------------------------------------------------------------- #
PRE_RE = re.compile(r'<pre><code(?: class="language-([\w+.-]+)")?>(.*?)</code></pre>', re.S)
HASH_COMMENT_LANGS = {"bash", "sh", "shell", "console", "zsh", "powershell", "ps1", "pwsh",
                      "yaml", "yml", "ini", "toml", "nginx", "apache", "hcl", "dockerfile",
                      "python", "conf", "alloy", "ruby"}
SHELL_LANGS = {"bash", "sh", "shell", "console", "zsh", "powershell", "ps1", "pwsh"}
LABELS = {"bash": "bash", "sh": "sh", "shell": "shell", "console": "console", "zsh": "zsh",
          "powershell": "PowerShell", "ps1": "PowerShell", "pwsh": "PowerShell", "yaml": "YAML",
          "yml": "YAML", "json": "JSON", "ini": "INI", "toml": "TOML", "hcl": "HCL", "nginx": "nginx",
          "apache": "Apache", "dockerfile": "Dockerfile", "sql": "SQL", "python": "Python",
          "text": "output", "xml": "XML", "diff": "diff", "markdown": "Markdown", "js": "JavaScript",
          "javascript": "JavaScript", "php": "PHP", "groovy": "Groovy", "ruby": "Ruby",
          "jinja": "Jinja", "alloy": "Alloy", "cmd": "cmd", "bat": "cmd"}
# A text fence that is not command output must be listed here: it gets data-nolabel and no "Sample output" label.
# Key: (module file, the fence's first non-empty line, stripped), never a line number; kind: diagram, tree, config,
# table, card or message. tests/test_site_ui.py checks each key matches exactly one fence of its module.
UNLABELLED_FENCES = (
    ('09-ssh-remote-access.md', '# ~/.ssh/config', 'config'),
    ('42-problems-network-dns-tls-vpn.md', '#!/usr/sbin/nft -f', 'config'),
    ('42-problems-network-dns-tls-vpn.md', '# Preferred: split-horizon DNS on the LAN resolver (OPNsense: Services > Unbound DNS > Overrides,', 'config'),
    ('42-problems-network-dns-tls-vpn.md', "; DNS: allow Let's Encrypt (keep other CAs you really use)", 'config'),
    ('42-problems-network-dns-tls-vpn.md', '; Delegate only the challenge name to a zone your ACME client may edit (acme-dns or a small sub-zone)', 'config'),
    ('42-problems-network-dns-tls-vpn.md', '// Primary: /etc/bind/named.conf.local (create the key with: tsig-keygen xfr-key, shared by both servers)', 'config'),
    ('42-problems-network-dns-tls-vpn.md', '# unbound.conf (OPNsense: Services > Unbound DNS > Query Forwarding plus the custom options;', 'config'),
    ('42-problems-network-dns-tls-vpn.md', '# server.conf: modern negotiation (2.5+ servers); old clients only during a short migration window', 'config'),
    ('45-dokploy-and-self-hosted-paas.md', 'clients (Internet / LAN)', 'diagram'),
    ('45-dokploy-and-self-hosted-paas.md', 'developer --push--> GitLab (gitlab.example.com)', 'diagram'),
    ('47-cicd-gitlab-jenkins-actions-argocd.md', 'developer ── git push / merge request ──▶ GitLab  gitlab.example.com (10.20.0.10)', 'diagram'),
    ('47-cicd-gitlab-jenkins-actions-argocd.md', '# plugins.txt (pin versions once the lab works: name:VERSION)', 'config'),
    ('47-cicd-gitlab-jenkins-actions-argocd.md', '# /etc/apt/apt.conf.d/52unattended-upgrades-local on runner VMs: reboot only in a quiet window', 'config'),
    ('49-observability-stack-problems.md', '+----------------------- dokploy-1  192.0.2.10 / 10.10.0.10 -----------------------+', 'diagram'),
    ('49-observability-stack-problems.md', 'observability/                        # GitLab repo; Dokploy deploys it as a Compose app', 'tree'),
    ('49-observability-stack-problems.md', '// alloy/config.alloy - Docker and journald logs to Loki with a few bounded labels', 'config'),
    ('49-observability-stack-problems.md', '# PromQL: an explicit zero when nothing matched, and a window that follows the zoom level', 'config'),
    ('49-observability-stack-problems.md', '# Remove the duplicate job first, then join explicitly and copy only the label you need', 'config'),
    ('49-observability-stack-problems.md', 'grafana-piechart-panel      -> core "Pie chart" panel', 'table'),
    ('49-observability-stack-problems.md', 'Rule > Configure no data and error handling:', 'config'),
    ('49-observability-stack-problems.md', '{{ define "custom.title" }}[{{ .Status | toUpper }}] {{ .CommonLabels.alertname }}{{ if .CommonLabels.host }} on {{ .CommonLabels.host }}{{ end }}{{ end }}', 'config'),
    ('49-observability-stack-problems.md', '# Fluent Bit es output for Elasticsearch 8+ and OpenSearch 2.x (comments must sit on their own lines)', 'config'),
    ('50-problems-cloud-iac-proxmox.md', 'inventories/', 'tree'),
    ('50-problems-cloud-iac-proxmox.md', '# Switch (vendor syntax differs): the uplink port is a trunk,', 'config'),
    ('51-problems-databases-storage-backup.md', '# redis.conf: named ACL users instead of an open default user', 'config'),
    ('52-devops-day-to-day.md', "Summary:   Added Traefik route app.example.com -> app:3000 with a Let's Encrypt certificate (OPS-1423).", 'message'),
    ('52-devops-day-to-day.md', 'Reply: You already have log access through prod-readonly (journalctl, docker logs).', 'message'),
    ('52-devops-day-to-day.md', 'Leaver checklist (OPS-1450): SSO/LDAP account disabled · VPN profile revoked · SSH keys removed (playbook above)', 'card'),
    ('52-devops-day-to-day.md', '1. Fix the public A record: app.example.com -> 203.0.113.10 (TTL 300). Wait one old TTL.', 'card'),
    ('52-devops-day-to-day.md', '1. Send the partner the exact egress IP(s) and port, with a ticket reference, and ask them to confirm.', 'card'),
    ('52-devops-day-to-day.md', "Reply: The fix is merged (a41f9c2) but its pipeline failed at test:unit; I'm on it in OPS-1462.", 'message'),
    ('52-devops-day-to-day.md', 'First error                                         Family        Next move', 'table'),
    ('52-devops-day-to-day.md', 'Reply: Slow since 10:02 because the backup job saturated the disk on dokploy-1.', 'message'),
    ('52-devops-day-to-day.md', 'Reply: The bill rose $1,500; about 80% is NAT data processing since the image-pull job added on 9 Sep (OPS-1480).', 'message'),
    ('52-devops-day-to-day.md', '1. Find the limit during the test: here Postgres hit max_connections (100) with 3 web replicas x 40 pool slots.', 'card'),
    ('52-devops-day-to-day.md', '[10:30 UTC] Checkout errors: INVESTIGATING -> MITIGATING', 'message'),
    ('52-devops-day-to-day.md', '1. Acknowledge and note it: "HostHighLoad dokploy-2: nightly backup, no user impact (healthz 200, 0.28 s). Not acting."', 'card'),
    ('52-devops-day-to-day.md', '1. Demote HostHighLoad to ticket-only (entry 9.1).', 'card'),
    ('52-devops-day-to-day.md', 'Is there an incident channel?            no      -> create #inc-20261004-checkout', 'table'),
    ('52-devops-day-to-day.md', 'IC, out loud in the call: "I\'m incident commander. Operations lead: Priya. Comms: Sam. Scribe: Lee.', 'message'),
    ('52-devops-day-to-day.md', 'Postmortem OPS-1502: checkout errors, 2026-10-04 (blameless)', 'card'),
    ('52-devops-day-to-day.md', 'Change OPS-1511: Traefik security-headers middleware on all routers', 'card'),
    ('52-devops-day-to-day.md', 'Mon-Fri interruptions: 61   (DM 34, #dev-help 19, in person 8)', 'card'),
    ('52-devops-day-to-day.md', '1. One door: #ops-requests with a four-line form (what, why, by when, owner). DMs get a friendly redirect:', 'card'),
    ('52-devops-day-to-day.md', '"Edge p95 is 2.31 s and app p95 is 2.24 s, while the host is 83% idle with no iowait,', 'message'),
    ('52-devops-day-to-day.md', 'Request                      Asked by       Real deadline           Impact if late          Effort', 'table'),
    ('52-devops-day-to-day.md', '"I can do the Harbor upgrade and team B\'s staging this week. The dashboards start on the 20th', 'message'),
    ('52-devops-day-to-day.md', 'Runbook: ShopCheckoutErrors          Owner: team-shop / ops      Last tested: 2026-09-18 (game day)', 'card'),
    ('52-devops-day-to-day.md', 'System             Can fix it alone       Docs        Last time someone else did it', 'table'),
    ('52-devops-day-to-day.md', '2026-10-04 OPS-1477 "site is slow"', 'card'),
    ('52-devops-day-to-day.md', 'Started:        10:05', 'card'),
    ('52-devops-day-to-day.md', '"I\'m stuck on OPS-1533: pushes to Harbor fail in CI with x509 unknown authority.', 'message'),
    ('52-devops-day-to-day.md', "1. Stop. Hands off the keyboard. Don't try to undo it quietly.", 'card'),
    ('52-devops-day-to-day.md', '"21:47 UTC: I ran TRUNCATE orders_archive on db-prod-1 thinking I was on staging.', 'message'),
    ('53-oss-devops-toolbox.md', 'Internet users                                   Admins (laptops, phones)', 'diagram'),
    ('53-oss-devops-toolbox.md', 'browser', 'diagram'),
    ('53-oss-devops-toolbox.md', 'git push -> gitlab-1 (443 HTTPS, 22 SSH)', 'diagram'),
    ('53-oss-devops-toolbox.md', 'node_exporter :9100, cAdvisor :8089 on every VM  <-- scrape -- Prometheus mon-1:9090', 'diagram'),
    ('53-oss-devops-toolbox.md', 'journald, /var/log/*, container json-file logs --> Alloy (every VM) -- push :3100 --> Loki on mon-1', 'diagram'),
    ('53-oss-devops-toolbox.md', 'Wazuh agent (every VM) -- 1515/tcp enrollment, 1514/tcp events --> wazuh-manager on siem-1', 'diagram'),
    ('53-oss-devops-toolbox.md', 'people   --> Authentik (auth.example.com) --> OIDC login for Grafana, GitLab, Harbor, Argo CD, Proxmox', 'diagram'),
    ('53-oss-devops-toolbox.md', 'dokploy-1 : Dokploy database and panel backups --> s3-1 bucket dokploy-backups', 'diagram'),
    ('53-oss-devops-toolbox.md', 'admin laptop -- 51820/udp --> OPNsense wg0 (10.99.0.1) --> firewall rules per VLAN', 'diagram'),
    ('53-oss-devops-toolbox.md', 'sum by (router) (count_over_time({job="traefik", host="dokploy-1"} | json | DownstreamStatus >= 500 [5m]))', 'config'),
    ('54-practice-arena.md', 'date:        2026-10-06 · SadServers, easy, tag nginx · 28 min · no hints', 'card'),
    ('54-practice-arena.md', '2026-10-07 | SadServers     | easy, tag dns       | 30 min | 1 hint | notes/2026-10-07-dns.md', 'table'),
    ('57-method-protect-risk-ladder.md', 'PROTECT: troubleshoot anything, hurt nobody', 'card'),
    ('57-method-protect-risk-ladder.md', '[PLANNED] DNS server move, Tue 14:00 to Thu 14:00 UTC. No interruption is expected.', 'message'),
    ('57-method-protect-risk-ladder.md', '[DECISION 10:42 UTC] Next step: restart the database on db01 (single instance).', 'message'),
    ('57-method-protect-risk-ladder.md', '[DONE 14:05 UTC] DNS move complete. The old address was retired at 13:42; the new server has', 'message'),
)
PROMPT_LINE_RE = re.compile(r"^(\s*(?:\$|PS [^&\n]*?&gt;|[\w.-]+@[\w.-]+:[^$#\n]*[$#])\s)")


def _comment_at(line):
    """Index of a '#' that starts a comment (outside quotes, after whitespace), or -1."""
    quote = None
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
            continue
        if ch in "'\"":
            quote = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t") and (i + 1 == len(line) or line[i + 1] in " \t!"):
            return i
    return -1


def _hash_comments(line):
    stripped = line.lstrip()
    if stripped.startswith("#"):
        return f"<i>{line}</i>" if stripped.strip("#").strip() else line
    i = _comment_at(line)
    return line if i < 0 else f"{line[:i]}<i>{line[i:]}</i>"


def _annotate(line):
    """'… ← note' -> the note in <em> (sample-output annotations)."""
    i = line.find("←")
    return line if i < 0 else f"{line[:i]}<em>{line[i:]}</em>"


def _decorate_code(lang, code):
    lines = code.split("\n")
    out, prompts = [], 0
    for line in lines:
        pm = PROMPT_LINE_RE.match(line)
        if pm:
            prompts += 1
            rest = line[pm.end():]
            cmt = _comment_at(rest)
            if cmt >= 0:
                rest = f"{rest[:cmt]}<i>{rest[cmt:]}</i>"
            out.append(f"<b><u>{pm.group(1)}</u>{rest}</b>")
            continue
        if lang in HASH_COMMENT_LANGS:
            line = _hash_comments(line)
        out.append(_annotate(line))
    return "\n".join(out), prompts


def first_line(code):
    """The first non-empty line of a code block's escaped HTML text, unescaped and stripped (UNLABELLED_FENCES' key)."""
    return next((l.strip() for l in html.unescape(code).split("\n") if l.strip()), "")


def decorate_code(body, fname=None):
    """fname: the module file, for UNLABELLED_FENCES."""
    quiet = {line for f, line, _ in UNLABELLED_FENCES if f == fname}

    def rep(m):
        lang_raw = m.group(1) or ""
        lang = lang_raw.lower()
        code, prompts = _decorate_code(lang, m.group(2))
        label = LABELS.get(lang, lang) or ("terminal" if prompts else "")
        attr = f' data-lang="{html.escape(label, quote=True)}"' if label else ""
        if label == "output" and quiet and first_line(m.group(2)) in quiet:
            attr += " data-nolabel"
        # no class="language-…" on <code>: nothing reads it, and it repeated ~4,300 times
        return f"<pre{attr}><code>{code}</code></pre>"
    return PRE_RE.sub(rep, body)


# --------------------------------------------------------------------------- #
# callouts
# --------------------------------------------------------------------------- #
CALLOUTS = [("danger", ("🚨", "⛔", "🛑", "❌", "🔥")),
            ("warn", ("⚠️", "⚠", "❗", "❗️")),
            ("ok", ("✅", "✔️", "✔", "🟢")),
            ("tip", ("💡", "🔑", "👉", "🎯", "⭐", "🧠", "🎓")),
            ("info", ("ℹ️", "ℹ", "📌", "📝", "🔎", "🔍", "📚", "🗺️", "🧭"))]


def decorate_quotes(body):
    def rep(m):
        head = html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))[:3]
        kind = next((k for k, marks in CALLOUTS if any(head.startswith(x) for x in marks)), "info")
        return f'<blockquote class="callout {kind}">{m.group(1)}{m.group(2)}'
    return re.sub(r"<blockquote>(\s*<p>)((?:<strong>)?[^<]{0,4})", rep, body)


# part 4: "**`WORD` not installed?** On any system: `...`" becomes a slim teal callout (text unchanged)
ALT_TIP_RE = re.compile(r"<p>(?=<strong><code>[a-z_]+</code> not installed\?</strong> On any system: )")


def decorate_alt_tips(body):
    return ALT_TIP_RE.sub('<p class="alt-tip">', body)


# a card's heading that starts with its own section number: "<div class="subm"><h2 id=…>4. The risk ladder"
BADGE_RE = re.compile(r'(<div class="subm"><h2\b[^>]*>)(\d+\.)(?= )')


def number_badges(body):
    """The heading's own leading number wrapped in <b> (CSS draws it as the badge, in place of the diamond): the text,
    the id and the search text keep the same characters, and a screen reader reads the number once, as before."""
    return BADGE_RE.sub(r"\1<b>\2</b>", body)


def decorate_body(body, cards=True, fname=None):
    body = decorate_code(body, fname)
    body = decorate_quotes(body)
    body = decorate_alt_tips(body)
    return wrap_submodules(body) if cards else body


# --------------------------------------------------------------------------- #
# "Safest next step" hints: one line under chosen headings, from hints/safest-step.tsv
# --------------------------------------------------------------------------- #
HINTS_FILE = "hints/safest-step.tsv"   # file <TAB> heading <TAB> rung <TAB> text (header row first)
LADDER_ID = "m57-4-the-risk-ladder"    # 57-method-protect-risk-ladder.md "## 4. The risk ladder"


def load_hints(root):
    """{module file: [(heading, rung, text)]}; an absent file means no hints."""
    out = {}
    try:
        with open(f"{root}/{HINTS_FILE}", encoding="utf-8") as f:
            rows = [r.rstrip("\n").split("\t") for r in f if r.strip()][1:]
    except OSError:
        return out
    for fname, heading, rung, text in rows:
        out.setdefault(fname, []).append((heading.strip(), int(rung), text.strip()))
    return out


def insert_hints(body, toc_tokens, hints, prefix):
    """Put each hint right after its heading (exact toc name). Returns (body, headings not found once)."""
    found = {}

    def walk(tokens):
        for t in tokens:
            found.setdefault(html.unescape(t["name"]).strip(), []).append(t["id"])
            walk(t["children"])
    walk(toc_tokens)
    missing = []
    for heading, rung, text in hints:
        ids = found.get(heading, [])
        if len(ids) != 1:
            missing.append(heading)
            continue
        line = (f'<blockquote class="callout ok ssn no-index"><p>🛟 Safest next step · '
                f'<a href="#{LADDER_ID}">rung {rung}</a>: {html.escape(text, quote=False)}</p></blockquote>')
        body = re.sub(rf'(<h([1-6]) id="{re.escape(prefix + ids[0])}"[^>]*>.*?</h\2>)',
                      lambda m: m.group(1) + line, body, count=1, flags=re.S)
    return body, missing


# --------------------------------------------------------------------------- #
# module hero, map tower, home launchpad
# --------------------------------------------------------------------------- #
def _read_time(body):
    # visible text only: embedded data (<script>, e.g. the drills' JSON), <style> and <template> are not read
    body = re.sub(r"<(script|style|template)\b[^>]*>.*?</\1\s*>", " ", body, flags=re.S | re.I)
    words = len(re.findall(r"\w+", html.unescape(re.sub(r"<[^>]+>", " ", body))))
    mins = max(1, round(words / 230))
    if mins < 90:
        return f"≈ {mins} min read"
    return f"≈ {mins / 60:.1f} h read".replace(".0 h", " h")


def module_hero(mod, n_cmds, extra_chip=None, unit=("submodule", "submodules")):
    """extra_chip: (icon name, chip text) or None. mod["icon"] is a Lucide name (site_icons)."""
    subs = sum(1 for t in mod["toc"] if t["level"] == 2)
    chips = []
    if subs:
        chips.append((UI_ICONS["sections"], f"{subs} {unit[0] if subs == 1 else unit[1]}"))
    if n_cmds:
        chips.append((UI_ICONS["commands"], f"{n_cmds} command{'s' if n_cmds != 1 else ''} decoded"))
    if extra_chip:
        chips.append(extra_chip)
    chips.append((UI_ICONS["time"], _read_time(mod["body"])))
    chips = [f"<span>{icon(name)} {html.escape(text)}</span>" for name, text in chips]
    group, title = html.escape(mod["group"]), html.escape(mod["title"])
    # the breadcrumb's group is text, not a link: a group has no page (spec §8.1)
    return (f'<div class="crumb">{group} › {title}</div>'
            f'<header class="mod-hero"><div class="hero-tile">{icon(mod["icon"])}</div>'
            f'<div class="hero-text"><div class="hero-kicker">{group}</div><h1>{title}</h1>'
            f'<div class="hero-stats">{"".join(chips)}</div></div></header>')


def figure_slot(fname):
    """The "How it works" slot after the header: the module's figure, or empty (then CSS hides it)."""
    return f'<div class="fig-slot">{FIGURES.get(fname, "")}</div>'


MINI_TOWER = ('<div class="mini-tower" aria-hidden="true"><div class="mt-spin">'
              '<i></i><i></i><i></i><i></i><i></i></div></div>')


def launchpad(links):
    """links: [(href, icon name, title, subtitle, tone)] -> the home page quick-entry grid."""
    cards = "".join(
        f'<a class="lcard tilt" data-tone="{tone}" href="{href}"><span class="lc-ico" aria-hidden="true">{icon(name)}</span>'
        f'<b>{html.escape(title)}</b><small>{html.escape(sub)}</small></a>'
        for href, name, title, sub, tone in links)
    return f'<nav class="launch no-index" aria-label="Quick start">{cards}</nav>'


# --------------------------------------------------------------------------- #
# the search index's texts, read the way the page script's buildIndex/textOf do
# --------------------------------------------------------------------------- #
INDEXED = {"h2", "h3", "summary", "p", "li", "pre", "td", "th"}
LI_BLOCKS = {"p", "ul", "ol", "pre", "table", "blockquote", "div"}   # an li's own text leaves these out
JS_SPACE = re.compile("[\t\n\v\f\r    -     　﻿]+")   # JS \s


class _Node:
    __slots__ = ("tag", "skip", "kids")

    def __init__(self, tag, skip):
        self.tag, self.skip, self.kids = tag, skip, []


class _Tree(HTMLParser):
    """A plain element tree; `skip` marks an element inside (or being) a .no-index element."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node("", False)
        self.stack = [self.root]

    def _add(self, tag, attrs):
        top = self.stack[-1]
        node = _Node(tag, top.skip or "no-index" in (dict(attrs).get("class") or "").split())
        top.kids.append(node)
        return node

    def handle_starttag(self, tag, attrs):
        node = self._add(tag, attrs)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self._add(tag, attrs)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].kids.append(data)


def _text(node):
    return "".join(k if isinstance(k, str) else _text(k) for k in node.kids)


def _first_code(node):
    for k in node.kids:
        if not isinstance(k, str):
            if k.tag == "code":
                return k
            found = _first_code(k)
            if found:
                return found
    return None


def search_texts(html_text):
    """The texts the page's search indexes, in page order: each h2, h3, summary, p, li, pre, td and th
    outside .no-index; a pre's first code, an li's own text without its block children; whitespace
    collapsed, trimmed and lower-cased; empty texts skipped."""
    p = _Tree()
    p.feed(html_text)
    p.close()
    out, todo = [], [p.root]
    while todo:
        node = todo.pop()
        if node.tag in INDEXED and not node.skip:
            if node.tag == "pre":
                t = _text(_first_code(node) or node)
            elif node.tag == "li":
                t = "".join(k if isinstance(k, str) else "" if k.tag in LI_BLOCKS else _text(k) for k in node.kids)
            else:
                t = _text(node)
            t = JS_SPACE.sub(" ", t).strip(" ").lower()
            if t:
                out.append(t)
        todo.extend(k for k in reversed(node.kids) if not isinstance(k, str))
    return out


# --------------------------------------------------------------------------- #
# "Jump in by symptom" chips (spec 8.1): a chip searches for one phrase of the module's
# "Typical symptoms:" sentence. The search is an exact-phrase match, so a phrase is kept only
# when 1 to 40 indexed texts besides that sentence contain it; fewer than 2 kept, no chips.
# --------------------------------------------------------------------------- #
SYM_LEAD = "Typical symptoms:"
SYM_MAX_HITS = 40
SYM_SRC_RE = re.compile(r"<p>(?=" + SYM_LEAD + ")")     # the module's own sentence, before its first <h2


def _norm(text):
    return JS_SPACE.sub(" ", text).strip(" ").lower()


def symptom_phrases(sentence):
    """The phrases of a "Typical symptoms: a, "b, c", d." text: split on commas outside double quotes,
    a phrase wholly in quotes loses them, the final full stop and extra spaces go."""
    text = JS_SPACE.sub(" ", sentence).strip(" ")
    if not text.startswith(SYM_LEAD):
        return []
    text = text[len(SYM_LEAD):].strip(" ").rstrip(".")
    phrases, cur, quoted = [], "", False
    for ch in text + ",":
        if ch == "," and not quoted:
            p = cur.strip(" ")
            if len(p) > 1 and p[0] == p[-1] == '"':
                p = p[1:-1].strip(" ")
            if p:
                phrases.append(p)
            cur = ""
            continue
        quoted ^= ch == '"'
        cur += ch
    return phrases


def _own_sentence(body):
    """The text of the module's own symptoms sentence (the first <p> that starts with it, before the
    first <h2), or None."""
    head = body.split("<h2", 1)[0]
    m = SYM_SRC_RE.search(head)
    if not m:
        return None
    end = head.find("</p>", m.end())
    return html.unescape(re.sub(r"<[^>]+>", "", head[m.end():end if end >= 0 else None]))


def symptom_chips(mods, warn=None):
    """{module file: kept phrases} for each module with 2 or more; reads `file` and `body` of each dict.
    Hits are counted the way the search matches: one indexed text (search_texts) containing the phrase.
    warn(msg), if given, hears of a sentence the search does not index as one text (it would count as a hit)."""
    per_mod = [search_texts(m["body"]) for m in mods]
    texts = [t for ts in per_mod for t in ts]
    out = {}
    for m, own_texts in zip(mods, per_mod):
        sentence = _own_sentence(m["body"])
        if sentence is None:
            continue
        own = _norm(sentence)
        if warn and own not in own_texts:
            warn(f"{m['file']}: its Typical symptoms sentence is not one search text, so it may count as its own chip hit")
        kept = [p for p in symptom_phrases(sentence)
                if 1 <= sum(1 for t in texts if t != own and _norm(p) in t) <= SYM_MAX_HITS]
        if len(kept) >= 2:
            out[m["file"]] = kept
    return out


def symptoms_of(body):
    """Every phrase of the module's own symptoms sentence, in its order ([] without one)."""
    sentence = _own_sentence(body)
    return symptom_phrases(sentence) if sentence is not None else []


def symptom_row(phrases, rest=()):
    """The chip row; .no-index keeps it out of the search. The page script makes a chip search for its text.
    rest: the sentence's other symptoms (the search cannot use them), listed as plain text after the chips (I6)."""
    chips = "".join(f'<button type="button" class="sym-chip">{html.escape(p, quote=False)}</button>' for p in phrases)
    more = f'<span class="sym-t">{html.escape(" · ".join(rest), quote=False)}</span>' if rest else ""
    return (f'<div class="sym no-index" role="group" aria-label="Jump in by symptom">'
            f'<span class="sym-h">{icon(UI_ICONS["search"])} Jump in by symptom</span>{chips}{more}</div>')


# Home's last line: the icons' credit (the full Lucide notice is a comment next to the sprite, site_icons.licence_comment)
HOME_CREDIT = '<p class="credit no-index">Icons: Lucide (ISC licence)</p>'



def mark_symptom_source(body):
    """class="sym-src" on the module's own symptoms sentence (CSS clips it only under the root class sym-on)."""
    head, sep, rest = body.partition("<h2")
    return SYM_SRC_RE.sub('<p class="sym-src">', head, count=1) + sep + rest


UI_CSS = r"""
/* ======================= visual layer (site_ui.py) ======================= */
/* theme tokens, tone colours and the [data-tone] rules: site_theme.py */

/* sprite icons (site_icons.py): Lucide line drawings in the colour of their text */
.ic { width: 1em; height: 1em; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round;
  vertical-align: -.125em; flex: none; }

/* ambient light behind everything (one composited layer; drifts slowly) */
body::before { content: ""; position: fixed; inset: -15vh -10vw; z-index: -1; pointer-events: none;
  background:
    radial-gradient(38vw 32vh at 12% 4%, var(--glow-a), transparent 70%),
    radial-gradient(34vw 30vh at 92% 12%, var(--glow-b), transparent 70%),
    radial-gradient(44vw 36vh at 62% 98%, var(--glow-c), transparent 70%);
  animation: ambient 46s ease-in-out infinite alternate; will-change: transform; }
@keyframes ambient { to { transform: translate3d(-3vw, 2.5vh, 0) scale(1.06); } }
::selection { background: var(--accent); color: var(--on-accent); }
/* the theme switch: the page and the text colour follow in 200 ms (the cards: .subm, .lcard; the end card: site_view) */
body { transition: background-color .2s, color .2s; }
html { scrollbar-color: color-mix(in srgb, var(--fg-dim) 45%, transparent) transparent; }
#sidebar, pre, table, #results { scrollbar-width: thin; }

/* top bar: frosted glass with a light-trail edge, and the reading-progress beam */
#topbar { background: color-mix(in srgb, var(--bg2) 76%, transparent);
  -webkit-backdrop-filter: saturate(1.5) blur(14px); backdrop-filter: saturate(1.5) blur(14px); }
#topbar::after { content: ""; position: absolute; left: 0; right: 0; bottom: -1px; height: 1px; pointer-events: none;
  background: linear-gradient(90deg, transparent, var(--t-blue) 20%, var(--t-violet) 50%, var(--t-teal) 80%, transparent) 0 0 / 50% 100% repeat-x;
  opacity: .6; animation: beam 14s linear infinite; }
@keyframes beam { to { background-position: 100% 0; } }
#readbar { position: fixed; top: var(--tb-total); left: 0; right: 0; height: 3px; z-index: 31; pointer-events: none;
  transform-origin: 0 50%; transform: scaleX(0); will-change: transform;
  background: linear-gradient(90deg, var(--tone), color-mix(in srgb, var(--tone) 40%, var(--t-violet)));
  box-shadow: 0 0 10px var(--tone); }
.brand-text { background: linear-gradient(92deg, var(--fg) 35%, var(--t-blue) 75%, var(--t-violet));
  -webkit-background-clip: text; background-clip: text; color: transparent; }
#topbar .brand small { -webkit-text-fill-color: var(--fg-dim); }
#map-btn { border: 1px solid transparent; color: var(--fg);
  background: linear-gradient(var(--bg2), var(--bg2)) padding-box,
              linear-gradient(120deg, var(--t-blue), var(--t-violet), var(--t-teal)) border-box;
  transition: box-shadow .2s, transform .2s; }
#map-btn:hover { background: linear-gradient(var(--bg3), var(--bg3)) padding-box,
              linear-gradient(120deg, var(--t-blue), var(--t-violet), var(--t-teal)) border-box;
  box-shadow: 0 0 20px -4px var(--t-violet); transform: translateY(-1px); }
.env-switch { border-radius: 10px; background: color-mix(in srgb, var(--bg) 60%, transparent); }
.env-switch button[aria-pressed="true"] { background: var(--accent); color: var(--on-accent); }
/* the switch clips its buttons (overflow: hidden), so the ring sits inside the edge; on the pressed one, a solid
   --accent, an --accent ring would not show: it is --on-accent there, 4px in (site_theme.RINGS) */
.env-switch button:focus-visible { outline: 2px solid var(--accent); outline-offset: -2px; }
.env-switch button[aria-pressed="true"]:focus-visible { outline-color: var(--on-accent); outline-offset: -4px; }

/* sidebar: glass column, group tones, icon tiles */
#sidebar { background: color-mix(in srgb, var(--bg2) 84%, transparent); }
.nav-group { display: flex; align-items: center; gap: 8px; color: var(--tone); }
.nav-group::before { content: ""; flex: none; width: 7px; height: 7px; border-radius: 2px; transform: rotate(45deg);
  background: var(--tone); box-shadow: 0 0 8px var(--tone); }
.nav-group::after { content: ""; flex: 1; height: 1px; background: linear-gradient(90deg, color-mix(in srgb, var(--tone) 45%, transparent), transparent); }
.mod-btn { transition: background .15s, transform .15s; }
.mod-btn:hover { transform: translateX(2px); }
.mod-btn .mod-icon { width: 28px; height: 28px; display: grid; place-items: center; border-radius: 8px; font-size: 15px; color: var(--tone);
  background: color-mix(in srgb, var(--tone) 13%, transparent); transition: box-shadow .2s, background .2s; }
.module.active > .mod-btn { color: var(--fg);
  background: linear-gradient(90deg, color-mix(in srgb, var(--tone) 20%, transparent), transparent 85%);
  box-shadow: inset 3px 0 0 var(--tone); }
.module.active > .mod-btn .mod-icon { background: color-mix(in srgb, var(--tone) 20%, transparent); box-shadow: 0 0 14px -3px var(--tone); }
.subnav { border-left-color: color-mix(in srgb, var(--tone) 35%, var(--border)); }
.subnav a.current { color: var(--tone); background: color-mix(in srgb, var(--tone) 12%, transparent); box-shadow: inset 2px 0 0 var(--tone); }

/* content column: centred beside the sidebar on wide screens */
#main { max-width: none; }
#main > .mod-section { max-width: 1060px; margin-left: auto; margin-right: auto; }
.mod-section + .mod-section { border-top: 0; padding-top: 34px; }

/* module header (spec 8.4): Bright, a band in the module colour with white text; Glow, a dark card with a wash of the
   module colour from the top-left, an edge and a still glow below. --hero-wash and --tone-glow are 0% in Bright. */
.crumb { margin: 2px 0 10px; font-size: 12.5px; color: var(--fg-dim); }
.mod-hero { display: flex; align-items: center; gap: 20px; margin: 0 0 22px; padding: 22px 24px; border-radius: 20px;
  color: var(--hero-fg, var(--fg)); border: 1px solid color-mix(in srgb, var(--tone) var(--tone-glow), transparent);
  background: radial-gradient(120% 140% at 0 0, color-mix(in srgb, var(--tone) var(--hero-wash), transparent), transparent 55%),
    linear-gradient(135deg, var(--hero-a, var(--tone-a)), var(--hero-b, var(--tone-b)));
  box-shadow: 0 18px 40px -20px color-mix(in srgb, var(--tone) var(--tone-glow), transparent); }
.hero-tile { flex: none; width: 64px; height: 64px; border-radius: 18px; display: grid; place-items: center; font-size: 32px;
  color: var(--tile-fg, var(--tone)); background: linear-gradient(145deg, var(--tile-a, var(--tone-a)), var(--tile-b, var(--tone-b)));
  box-shadow: 0 0 24px -4px color-mix(in srgb, var(--tone) var(--tone-glow), transparent),
    inset 0 1px 0 rgba(255, 255, 255, .3), inset 0 -8px 14px rgba(0, 0, 0, .16); }
.hero-text { min-width: 0; }
.hero-kicker { font-size: 11.5px; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; color: var(--hero-fg, var(--tone)); }
.mod-section .mod-hero h1 { margin: 3px 0 10px; font-size: 30px; line-height: 1.2; letter-spacing: -.012em; color: var(--hero-fg, var(--fg)); }
/* Glow: the title fades from --fg to the module ink; Bright's --hero-fg fills it white over the gradient */
@supports (background-clip: text) {
  .mod-section .mod-hero h1 { background: linear-gradient(92deg, var(--fg) 30%, var(--tone)); -webkit-background-clip: text;
    background-clip: text; -webkit-text-fill-color: var(--hero-fg, transparent); }
}
/* selected, the title is --on-accent on --accent (::selection) also where the selection keeps the fill colour */
.mod-section .mod-hero h1::selection { -webkit-text-fill-color: var(--on-accent); }
@media (forced-colors: active) { .mod-section .mod-hero h1 { background: none; -webkit-text-fill-color: currentColor; } }
.hero-stats { display: flex; flex-wrap: wrap; gap: 6px 8px; }
.hero-stats span { font-size: 12.5px; padding: 3px 11px; border-radius: 999px; white-space: nowrap; color: var(--chip-fg, var(--tone));
  background: var(--chip-bg); border: 1px solid color-mix(in srgb, var(--chip-fg, var(--tone)) 22%, transparent); }
.fig-slot:empty { display: none; }
/* "Jump in by symptom" (spec 8.4): a tint of the module colour with a matching border; the text is the module ink in
   Bright and light (--chip-fg) in Glow (pairs in site_theme.SWEPT). The sentence the chips come from is clipped only
   under the root class sym-on, which the page script sets: without JavaScript it shows as text. */
.sym { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: -6px 0 22px; }
.sym-h { display: inline-flex; align-items: center; gap: 6px; margin-right: 4px; font-size: 12.5px; font-weight: 700; color: var(--fg-dim); }
.sym-chip { font: inherit; font-size: 13px; line-height: 1.3; padding: 5px 13px; border-radius: 999px; cursor: pointer;
  color: var(--chip-fg, var(--tone)); background: color-mix(in srgb, var(--tone) 12%, var(--bg2));
  border: 1px solid color-mix(in srgb, var(--tone) 70%, transparent); }
.sym-chip:hover { background: color-mix(in srgb, var(--tone) 16%, var(--bg2)); border-color: var(--tone); }
.sym-chip:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.sym-t { font-size: 13px; color: var(--fg-dim); }
.credit { margin: 28px 0 0; font-size: 12.5px; color: var(--fg-dim); }
.sym-on .sym-src { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden;
  clip: rect(0 0 0 0); white-space: nowrap; border: 0; }

/* submodule cards */
.subm { position: relative; margin: 24px 0; padding: 0 26px 14px; border-radius: 18px;
  background: var(--card); border: 1px solid var(--card-border); box-shadow: var(--card-shadow);
  transition: transform .15s, box-shadow .15s, background-color .2s, border-color .2s; }
/* Glow: the card's glow comes from the module colour (--tone-glow is 0% in Bright, where --card-shadow is the shadow) */
.subm::after { content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none; transition: box-shadow .15s;
  box-shadow: 0 18px 40px -30px color-mix(in srgb, var(--tone) var(--tone-glow), transparent); }
.subm > h2 { margin: 0 -26px 14px; padding: 17px 26px 13px; border-radius: 18px 18px 0 0; font-size: 21px;
  border-bottom: 1px solid var(--card-border);
  background: linear-gradient(90deg, color-mix(in srgb, var(--tone) 15%, transparent), transparent 70%); }
.subm > h2::before { content: ""; display: inline-block; width: 9px; height: 9px; margin: 0 12px 0 2px; vertical-align: 3px;
  border-radius: 2px; transform: rotate(45deg); background: var(--tone); box-shadow: 0 0 10px var(--tone); }
/* section badges (BADGE_GROUPS): the heading's own leading number (number_badges wraps it in a <b>) drawn as a badge in
   place of the diamond. It is the heading's text, so it is read once, prints as text and is right in any one section. */
.subm > h2:has(> b:first-child)::before { display: none; }
.subm > h2 > b:first-child { display: inline-block; min-width: 2.2em; box-sizing: border-box; padding: 5px 6px; margin-right: 4px;
  vertical-align: 2px; border-radius: 8px; text-align: center; font: 700 13px/1 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  color: var(--badge-fg, var(--on-tone)); background: linear-gradient(145deg, var(--badge-a, var(--tone-a)), var(--badge-b, var(--tone-b)));
  box-shadow: 0 0 12px -2px color-mix(in srgb, var(--tone) var(--tone-glow), transparent); }
/* progress rail: every card's left edge, dim; the card holding the scrollspy's current heading (build_site.py) lit */
.subm::before { content: ""; position: absolute; left: -1px; top: 18px; bottom: 18px; width: 3px; border-radius: 0 3px 3px 0;
  background: linear-gradient(var(--tone-a), var(--tone-b)); opacity: .22; transition: opacity .2s, box-shadow .2s; }
.subm.is-reading::before { opacity: 1; box-shadow: 0 0 10px color-mix(in srgb, var(--tone) var(--tone-glow), transparent); }
.subm > hr:last-child { display: none; }
.js-anim .subm { opacity: 0; transition: opacity .6s ease, transform .15s, box-shadow .15s, background-color .2s; }
.js-anim .subm.in { opacity: 1; }
.js-anim .subm > h2 { background-size: 0% 100%; background-repeat: no-repeat; transition: background-size .9s cubic-bezier(.2, .7, .2, 1) .1s; }
.js-anim .subm.in > h2 { background-size: 100% 100%; }
.js-anim .subm > h2::before { transform: rotate(-135deg) scale(.2); transition: transform .7s cubic-bezier(.3, 1.6, .5, 1) .15s; }
.js-anim .subm.in > h2::before { transform: rotate(45deg); }
.mod-section h3 { color: color-mix(in srgb, var(--tone) 72%, var(--fg)); }
.subm > h3 { position: relative; }
.subm > h3::before { content: ""; position: absolute; left: -18px; top: .5em; width: 8px; height: 8px; border-radius: 50%;
  background: var(--tone); box-shadow: 0 0 0 3px color-mix(in srgb, var(--tone) 22%, transparent), 0 0 10px var(--tone); }
.mod-section > p:first-of-type { font-size: 16px; line-height: 1.68; }
#main pre { transition: border-color .2s ease, box-shadow .2s ease; }
/* code stays calm: no module colour on a command block, not even on hover */
#main pre:not([data-lang="output"]:not([data-nolabel])):hover { border-color: var(--term-dim); box-shadow: 0 18px 38px -24px var(--shadow-strong); }
.mod-section ul > li::marker { color: var(--tone); }
.mod-section hr { border: 0; height: 1px; background: linear-gradient(90deg, transparent, var(--border) 15%, var(--border) 85%, transparent); }
.mod-section p a, .mod-section li a, .mod-section td a { text-decoration: none;
  background: linear-gradient(currentColor, currentColor) 0 100% / 0 1px no-repeat; transition: background-size .25s ease; }
.mod-section p a:hover, .mod-section li a:hover, .mod-section td a:hover { background-size: 100% 1px; text-decoration: none; }
:not(pre) > code { background: color-mix(in srgb, var(--tone) 9%, var(--code-bg)); border-color: color-mix(in srgb, var(--tone) 22%, var(--border)); }

/* code: terminal windows (dark in both themes) */
#main pre { padding: 38px 16px 14px; border-radius: 12px; color: var(--term-fg); border: 1px solid var(--term-border);
  background:
    radial-gradient(circle at 17px 13.5px, #ff5f57 0 4.2px, transparent 4.8px),
    radial-gradient(circle at 33px 13.5px, #febc2e 0 4.2px, transparent 4.8px),
    radial-gradient(circle at 49px 13.5px, #28c840 0 4.2px, transparent 4.8px),
    linear-gradient(var(--term-border), var(--term-border)) 0 27px / 100% 1px no-repeat,
    linear-gradient(var(--term-bar), var(--term-bar)) 0 0 / 100% 27px no-repeat,
    var(--term-bg);
  box-shadow: 0 16px 34px -24px rgba(0, 0, 0, .7), inset 0 1px 0 rgba(255, 255, 255, .04); }
#main pre[data-lang]::before { content: attr(data-lang); display: block; position: sticky; left: 0; height: 0; width: 0; overflow: visible;
  transform: translate(48px, -33px); white-space: nowrap; font: 700 10.5px/16px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  letter-spacing: .1em; text-transform: uppercase; color: var(--term-dim); pointer-events: none; }
#main pre code { color: inherit; }
#main pre i { font-style: italic; color: var(--term-dim); }
#main pre b { font-weight: 650; color: var(--term-cmd); }
#main pre b u { text-decoration: none; font-weight: 700; color: var(--term-prompt); }
#main pre em { font-style: normal; color: var(--term-note); }
/* the copy button at rest is the whole button at .85 (site_theme.COPY_REST: label and edge measured as drawn); the
   base .copy-btn:focus-visible loses to this rule's opacity, so focus has its own rule, with a ring in the label colour */
#main .copy-btn { top: 4px; right: 8px; color: var(--term-btn); background: var(--term-glass); border-color: var(--term-dim);
  opacity: .85; }
#main pre:hover .copy-btn { opacity: 1; }
#main .copy-btn:hover { color: var(--term-btn-hi); background: var(--term-glass-hi); }
#main .copy-btn:focus-visible { opacity: 1; outline: 2px solid currentColor; outline-offset: 1px; }
/* sample output (spec 8.5): a flat block, no window bar or dots, a dashed (Glow) or solid (Bright) edge, labelled
   "Sample output"; the hook stays data-lang="output" (LABELS). A text fence that is not output (data-nolabel,
   UNLABELLED_FENCES) keeps the plain code style, the terminal window, on screen and in print. */
#main pre[data-lang="output"]:not([data-nolabel]) { padding-top: 30px; color: var(--out-fg); background: var(--out-bg);
  border: 1px var(--out-line) var(--out-border); box-shadow: none; }
#main pre[data-lang="output"]:not([data-nolabel])::before { content: "Sample output"; transform: translate(0, -24px); color: var(--out-label); }
/* a text fence that is not command output (UNLABELLED_FENCES) gets no label at all, not even the generic "output" */
#main pre[data-nolabel]::before { content: none; }
#main pre[data-lang="output"]:not([data-nolabel]) :is(b, i, u, em) { color: inherit; }
#main pre[data-lang="output"]:not([data-nolabel]) .copy-btn { color: var(--out-fg); background: var(--out-bg); border-color: var(--out-label); }

/* tables */
#main table { width: fit-content; border-collapse: separate; border-spacing: 0; border: 1px solid var(--card-border); border-radius: 12px;
  background: color-mix(in srgb, var(--bg2) 70%, transparent); box-shadow: var(--card-shadow); }
#main th, #main td { border: 0; border-top: 1px solid var(--card-border); }
#main th + th, #main td + td { border-left: 1px solid var(--card-border); }
#main thead tr:first-child th, #main table > tr:first-child > * { border-top: 0; }
#main th { background: linear-gradient(180deg, color-mix(in srgb, var(--tone) 16%, var(--bg3)), color-mix(in srgb, var(--tone) 7%, var(--bg3))); font-weight: 650; }
#main tr:nth-child(even) td { background: color-mix(in srgb, var(--bg3) 45%, transparent); }
#main tbody tr:hover td { background: color-mix(in srgb, var(--tone) 8%, transparent); }

/* callouts */
#main blockquote { color: var(--fg); border: 1px solid color-mix(in srgb, var(--c, var(--tone)) 28%, var(--card-border));
  border-left: 4px solid var(--c, var(--tone)); border-radius: 12px; padding: 10px 16px;
  background: linear-gradient(90deg, color-mix(in srgb, var(--c, var(--tone)) 12%, var(--bg2)), color-mix(in srgb, var(--bg2) 70%, transparent) 85%); }
blockquote.warn { --c: var(--t-amber); } blockquote.danger { --c: var(--t-rose); } blockquote.ok { --c: var(--t-teal); }
blockquote.tip { --c: var(--t-violet); } blockquote.info { --c: var(--t-blue); }
#main blockquote.ssn { padding: 4px 12px; margin: 6px 0 12px; font-size: 13.5px; }
#main blockquote.ssn p { margin: 0; }
#main p.alt-tip { position: relative; margin: 6px 0 14px; padding: 6px 12px 6px 34px; border-radius: 10px; font-size: 13.5px;
  line-height: 1.55; color: var(--alt-fg); background: var(--alt-bg);
  /* Bright: the left border only; Glow adds a teal edge (--tone-glow, 0% in Bright, is the Glow-only edge strength) */
  border: 1px solid color-mix(in srgb, var(--t-teal) var(--tone-glow), transparent); border-left: 4px solid var(--alt-border);
  transition: transform .18s ease, box-shadow .18s ease; }
#main p.alt-tip::before { content: ""; position: absolute; left: 11px; top: 8px; width: 16px; height: 16px; background-color: var(--t-teal);
  --i: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 5h11M10 2l3 3-3 3M14 11H3M6 8l-3 3 3 3'/%3E%3C/svg%3E");
  -webkit-mask: var(--i) center / contain no-repeat; mask: var(--i) center / contain no-repeat; transition: transform .18s ease; }
#main p.alt-tip:hover { box-shadow: inset 2px 0 0 var(--t-teal); } #main p.alt-tip:hover::before { transform: translateX(1px); }
#main p.alt-tip > strong { color: var(--t-teal); font-weight: 650; }
#main p.alt-tip > code { border: 1px solid color-mix(in srgb, var(--t-teal) 35%, var(--card-border)); border-radius: 6px; padding: 1px 6px;
  background: color-mix(in srgb, var(--t-teal) 8%, var(--code-bg)); white-space: normal; overflow-wrap: anywhere; }

/* module 57: "Print the card" prints a copy of the PROTECT card only */
.card-print-btn { margin: .4rem 0 .8rem; padding: 5px 12px; border-radius: 8px; border: 1px solid var(--card-border);
  background: var(--bg2); color: var(--fg); font: inherit; font-size: 13px; cursor: pointer; }
.card-print-btn:hover { border-color: var(--tone); }
#print-card { display: none; }

/* collapsibles */
#main details > summary { list-style: none; }
#main details > summary::-webkit-details-marker { display: none; }
#main details > summary::before { content: "▸"; display: inline-block; width: 1em; margin-right: 4px; color: var(--tone); transition: transform .2s ease; }
#main details[open] > summary::before { transform: rotate(90deg); }
#main details { transition: box-shadow .2s ease, border-color .2s ease; }
#main details:hover { box-shadow: 0 8px 24px -18px var(--tone); }

/* "open the map" banner with a CSS-3D tower */
.map-banner { position: relative; overflow: hidden; isolation: isolate; border-radius: 18px; padding: 16px 20px;
  border: 1px solid color-mix(in srgb, var(--t-violet) 30%, var(--card-border));
  background: linear-gradient(120deg, color-mix(in srgb, var(--t-blue) 16%, var(--bg2)), color-mix(in srgb, var(--t-violet) 12%, var(--bg2)) 55%, color-mix(in srgb, var(--t-teal) 10%, var(--bg2)));
  box-shadow: 0 22px 50px -34px var(--t-violet); }
.map-banner-btn { background: linear-gradient(120deg, var(--ta-blue), var(--ta-violet)); color: var(--on-tone);
  box-shadow: 0 8px 22px -10px var(--t-violet); transition: transform .2s, box-shadow .2s; }
.map-banner-btn:hover { transform: translateY(-1px); box-shadow: 0 12px 28px -10px var(--t-violet); filter: none; }
.mini-tower { flex: none; width: 128px; height: 108px; perspective: 520px; }
.mt-spin { position: relative; width: 92px; height: 92px; margin: 16px auto 0; transform-style: preserve-3d;
  transform: rotateX(66deg) rotateZ(0deg); animation: mt-spin 26s linear infinite; }
.mt-spin i { position: absolute; inset: 0; border-radius: 50%; border: 2px solid var(--c);
  transform: translateZ(calc(var(--n) * 17px)) scale(calc(1 - var(--n) * .09));
  box-shadow: 0 0 12px -2px var(--c), inset 0 0 14px -6px var(--c);
  background:
    radial-gradient(circle at 18% 30%, var(--t-blue) 0 3px, transparent 3.6px),
    radial-gradient(circle at 78% 22%, var(--t-amber) 0 3px, transparent 3.6px),
    radial-gradient(circle at 70% 80%, var(--t-teal) 0 3px, transparent 3.6px),
    radial-gradient(circle at 28% 76%, var(--t-rose) 0 3px, transparent 3.6px),
    radial-gradient(circle, color-mix(in srgb, var(--c) 16%, transparent), transparent 70%); }
.mt-spin i:nth-child(1) { --n: 0; --c: var(--t-teal); }  .mt-spin i:nth-child(2) { --n: 1; --c: var(--t-sky); }
.mt-spin i:nth-child(3) { --n: 2; --c: var(--t-blue); }  .mt-spin i:nth-child(4) { --n: 3; --c: var(--t-violet); }
.mt-spin i:nth-child(5) { --n: 4; --c: var(--t-rose); }
@keyframes mt-spin { to { transform: rotateX(66deg) rotateZ(360deg); } }

/* home launchpad */
.launch { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px; margin: -6px 0 22px; perspective: 900px; }
.lcard { position: relative; overflow: hidden; isolation: isolate; display: flex; flex-direction: column; gap: 3px; padding: 14px 16px 15px;
  border-radius: 16px; color: var(--fg); background: var(--card); border: 1px solid color-mix(in srgb, var(--tone) 26%, var(--card-border));
  box-shadow: var(--card-shadow); filter: drop-shadow(0 8px 12px color-mix(in srgb, var(--tone) calc(var(--tone-glow) / 2), transparent));
  transform: rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); transition: transform .15s, box-shadow .15s, filter .15s, background-color .2s; }
.lcard::after { content: ""; position: absolute; inset: 0; z-index: -1; opacity: 0; transition: opacity .3s;
  background: radial-gradient(240px circle at var(--mx, 50%) var(--my, 0%), color-mix(in srgb, var(--tone) 14%, transparent), transparent 65%); }
.lcard:hover { text-decoration: none; }
.lcard:hover::after { opacity: 1; }
.lc-ico { width: 38px; height: 38px; display: grid; place-items: center; border-radius: 11px; font-size: 21px; margin-bottom: 6px;
  color: var(--tone); background: linear-gradient(145deg, color-mix(in srgb, var(--tone) 34%, var(--bg2)), color-mix(in srgb, var(--tone) 10%, var(--bg2)));
  box-shadow: 0 8px 18px -10px var(--tone); }
.lcard b { font-size: 15px; }
.lcard small { color: var(--fg-dim); font-size: 12.8px; line-height: 1.45; }

/* lift (spec 8.6): 2px up with a stronger shadow or glow, on hover (where a pointer hovers) and on keyboard focus.
   Bright doubles --card-shadow; in Glow "none, none" is invalid, so no shadow there, as at rest: the glow grows instead. */
@media (hover: hover) {
  .subm:hover { transform: translateY(-2px); }
  .lcard:hover { transform: translateY(-2px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); }
  .subm:hover, .lcard:hover { box-shadow: var(--card-shadow), var(--card-shadow); }
  .subm:hover::after { box-shadow: 0 22px 46px -22px color-mix(in srgb, var(--tone) var(--tone-glow), transparent); }
  .lcard:hover { filter: drop-shadow(0 12px 18px color-mix(in srgb, var(--tone) var(--tone-glow), transparent)); }
}
.subm:focus-within { transform: translateY(-2px); }
.lcard:focus-visible { transform: translateY(-2px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); }
.subm:focus-within, .lcard:focus-visible { box-shadow: var(--card-shadow), var(--card-shadow); }
.subm:focus-within::after { box-shadow: 0 22px 46px -22px color-mix(in srgb, var(--tone) var(--tone-glow), transparent); }
.lcard:focus-visible { filter: drop-shadow(0 12px 18px color-mix(in srgb, var(--tone) var(--tone-glow), transparent)); }

/* back to top: progress ring for the current module */
#totop { border: 0; color: var(--fg);
  background: radial-gradient(closest-side, var(--bg2) 80%, transparent 82%),
              conic-gradient(var(--tone) calc(var(--p, 0) * 1turn), color-mix(in srgb, var(--fg-dim) 22%, transparent) 0);
  box-shadow: 0 8px 24px -8px var(--shadow-strong); }

/* phone (spec 8.7), the template's drawer breakpoint and the only phone block in this file (DesktopOnlyPage): the header
   stacks, chips and the end card's buttons are 44px touch targets, the rail moves inside the card's edge, long names wrap.
   It comes before print, which wins where both apply (a printed page is narrower than 900px). */
@media (max-width: 900px) {
  .mod-hero { flex-direction: column; align-items: flex-start; gap: 14px; padding: 18px; }
  .mod-section .mod-hero h1 { font-size: 25px; }
  .crumb, .mod-section .mod-hero h1, .vw-end button { overflow-wrap: anywhere; }
  .sym-chip { min-height: 44px; }
  .subm { padding: 0 16px 12px; } .subm > h2 { margin: 0 -16px 14px; padding: 15px 16px 12px; }
  .subm::before { left: 3px; } .subm > h3::before { left: -12px; }
}
/* the one reduced-motion block (spec 8.6): every transition and animation in this file, and the template's drawer,
   chevron, copy button and jump flash (no static cue: .flash is never removed); site_view.py's end card has its own
   line. The three loops stop. */
@media (prefers-reduced-motion: reduce) {
  body::before, .mt-spin, #topbar::after, .flash { animation: none; }
  .js-anim .subm, .js-anim .subm > h2, .js-anim .subm > h2::before { opacity: 1; transition: none; }
  .js-anim .subm > h2 { background-size: 100% 100%; } .js-anim .subm > h2::before { transform: rotate(45deg); }
  body, .subm, .subm::before, .subm::after, #main pre, .lcard, .lcard::after, .mod-btn, .mod-btn .mod-icon, #map-btn,
  .map-banner-btn, .mod-section p a, .mod-section li a, .mod-section td a, #main details, #main details > summary::before,
  #sidebar, #sidebar.open, .chev, .copy-btn { transition: none; }
  #main p.alt-tip, #main p.alt-tip::before { transition: none; } #main p.alt-tip:hover::before { transform: none; }
}
/* print (spec 8.7): the shown module only (the view's [data-fx-off] holds in print), black on white, no glow, band,
   shadow or chrome; the module colour is a thin rule under the title; commands and output keep an edge, dashed for
   output (not an unlabelled fence); table, inline-code and callout edges are the same grey; the symptoms sentence prints
   as text. */
@media print {
  body::before, #readbar, #topbar, #sidebar, #scrim, #totop, .backnav, .vw-end, .sym, .subm::before, .hero-tile, .copy-btn,
  .card-print-btn { display: none!important; }
  html, body { background: #fff!important; color: #000!important; }
  #main { margin: 0; padding: 0; }
  #main *, #main ::before, #main ::after { color: #000!important; -webkit-text-fill-color: #000!important;
    background: none!important; box-shadow: none!important; text-shadow: none!important; filter: none!important; }
  .mod-hero { padding: 0; border: 0; border-radius: 0; }
  .mod-section .mod-hero h1 { border-bottom: 2px solid var(--tone); padding-bottom: 6px; }
  .subm { padding: 0; border: 0; border-radius: 0; } .subm > h2 { margin: 0 0 10px; padding: 0 0 6px; }
  #main pre { border: 1px solid #555; } #main pre[data-lang="output"]:not([data-nolabel]) { border: 1px dashed #555; } #main hr { border-top: 1px solid #555; }
  #main table, #main th, #main td, #main blockquote, #main :not(pre) > code { border-color: #555!important; }
  #main pre, #main pre code { white-space: pre-wrap; overflow-wrap: anywhere; }
  /* no window bar on paper: the code label (and "Sample output") sits as a line at the top of the block, untransformed */
  #main pre, #main pre[data-lang] { padding: 10px 14px; }
  #main pre[data-lang]::before { width: auto; height: auto; margin-bottom: 4px; transform: none!important; }
  #main a { text-decoration: underline; }
  .sym-on .sym-src { position: static; width: auto; height: auto; margin: 1em 0; overflow: visible; clip: auto; white-space: normal; }
  #main p.alt-tip { background: none; border: 0; padding: 0; color: inherit; } #main p.alt-tip::before { display: none; }
  .js-anim .subm { opacity: 1 !important; }
  body.printing-card > *:not(#print-card) { display: none !important; }
  body.printing-card #print-card { display: block; color: #000; background: #fff; }
  #print-card h2 { font-size: 14pt; margin: 0 0 6pt; }
  #print-card pre, #print-card code { background: #fff !important; color: #000 !important; border: 0; box-shadow: none;
    white-space: pre; font-size: 9pt; line-height: 1.25; }
  #print-card pre::before, #print-card pre::after { display: none !important; }
  @page { size: A4; margin: 12mm; }
}
"""

UI_SCRIPT = r"""<script>
/* visual layer: reveal cards, reading progress, tilt (presentation only) */
(function () {
  "use strict";
  var root = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var main = document.getElementById("main");
  if (!main) return;

  /* cards fade up as they enter the viewport */
  if (!reduce && typeof IntersectionObserver === "function") {
    var cards = main.querySelectorAll(".subm");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -6% 0px" });
    root.classList.add("js-anim");
    cards.forEach(function (c) { io.observe(c); });
    /* jumps (sidebar, search, links) land on content that must be visible at once */
    var showAround = function (el) {
      var c = el && el.closest ? el.closest(".subm") : null;
      if (c) { c.classList.add("in"); io.unobserve(c); }
    };
    window.addEventListener("hashchange", function () {
      try { showAround(document.getElementById(decodeURIComponent(location.hash.slice(1)))); } catch (_) { /* bad hash */ }
    });
    main.addEventListener("focusin", function (e) { showAround(e.target); });
    if (location.hash) { try { showAround(document.getElementById(decodeURIComponent(location.hash.slice(1)))); } catch (_) { /* ignore */ } }
  }

  /* reading progress through the current module: top beam + ring on the back-to-top button */
  var bar = document.getElementById("readbar"), totop = document.getElementById("totop");
  var all = Array.prototype.slice.call(main.querySelectorAll(":scope > .mod-section")), secs = [];
  var tops = [], dirty = true, queued = false, curTone = "";
  function measure() {
    var sy = window.scrollY;
    /* only the modules on show: the module view and focus mode hide the others with data-fx-off (site_view.py) */
    secs = all.filter(function (s) { return !s.hasAttribute("data-fx-off"); });
    tops = secs.map(function (s) { return s.getBoundingClientRect().top + sy; });
    dirty = false;
  }
  function update() {
    queued = false;
    if (!bar) return;
    if (dirty) measure();
    if (!secs.length) return;
    var y = window.scrollY + window.innerHeight * 0.3, lo = 0, hi = tops.length - 1, i = 0;
    while (lo <= hi) { var mid = (lo + hi) >> 1; if (tops[mid] <= y) { i = mid; lo = mid + 1; } else hi = mid - 1; }
    var start = tops[i], end = i + 1 < tops.length ? tops[i + 1] : start + secs[i].offsetHeight;
    var p = Math.min(1, Math.max(0, (window.scrollY + window.innerHeight - start) / Math.max(1, end - start)));
    if (window.scrollY < 4 && i === 0) p = 0;
    bar.style.transform = "scaleX(" + p.toFixed(4) + ")";
    if (totop) totop.style.setProperty("--p", p.toFixed(3));
    var tone = secs[i].getAttribute("data-tone") || "blue";
    if (tone !== curTone) { curTone = tone; bar.setAttribute("data-tone", tone); if (totop) totop.setAttribute("data-tone", tone); }
  }
  function queue() { if (!queued) { queued = true; window.requestAnimationFrame(update); } }
  function invalidate() { dirty = true; queue(); }
  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", invalidate, { passive: true });
  window.addEventListener("load", invalidate);
  document.addEventListener("handbook-layout", invalidate);
  if (typeof ResizeObserver === "function") new ResizeObserver(invalidate).observe(main);
  queue();

  /* map legend: mark the chip row as scrollable while chips are still hidden on the right */
  var legend = document.querySelector(".map-legend");
  if (legend) {
    var syncLegend = function () {
      legend.classList.toggle("more", legend.scrollLeft + legend.clientWidth < legend.scrollWidth - 2);
    };
    legend.addEventListener("scroll", syncLegend, { passive: true });
    window.addEventListener("resize", syncLegend, { passive: true });
    if (typeof MutationObserver === "function") new MutationObserver(syncLegend).observe(legend, { childList: true, subtree: true });
    if (typeof ResizeObserver === "function") new ResizeObserver(syncLegend).observe(legend);
    syncLegend();
  }

  /* tilt: launchpad cards lean towards the pointer */
  if (!reduce && window.matchMedia && window.matchMedia("(pointer: fine)").matches) {
    main.addEventListener("pointermove", function (e) {
      var t = e.target.closest && e.target.closest(".tilt");
      if (!t) return;
      var r = t.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      t.style.setProperty("--ry", ((x - 0.5) * 9).toFixed(2) + "deg"); t.style.setProperty("--rx", ((0.5 - y) * 9).toFixed(2) + "deg");
      t.style.setProperty("--mx", (x * 100).toFixed(1) + "%"); t.style.setProperty("--my", (y * 100).toFixed(1) + "%");
    }, { passive: true });
    main.addEventListener("pointerout", function (e) {
      var t = e.target.closest && e.target.closest(".tilt");
      if (!t || (e.relatedTarget && t.contains(e.relatedTarget))) return;
      t.style.removeProperty("--rx"); t.style.removeProperty("--ry");
    });
  }
})();

/* module 57: "Print the card" button; prints a copy of the card, not the page around it */
(function () {
  var h = document.getElementById("m57-the-protect-card");
  if (!h) return;
  var b = document.createElement("button");
  b.type = "button"; b.className = "card-print-btn"; b.textContent = "🖨️ Print the card";
  h.insertAdjacentElement("afterend", b);
  b.addEventListener("click", function () {
    var old = document.getElementById("print-card");
    if (old) old.remove();
    var box = document.createElement("div");
    var pre = h.parentNode.querySelector("pre");
    box.appendChild(h.cloneNode(true));
    if (pre) box.appendChild(pre.cloneNode(true));
    box.querySelectorAll("[id]").forEach(function (e) { e.removeAttribute("id"); });
    box.querySelectorAll(".copy-btn").forEach(function (e) { e.remove(); });
    box.id = "print-card";
    var y = window.scrollY;     /* the print layout holds only the card, so the browser can lose the scroll position */
    document.body.appendChild(box); document.body.classList.add("printing-card");
    var done = function () {
      window.removeEventListener("afterprint", done);
      document.body.classList.remove("printing-card"); box.remove();
      window.scrollTo(0, y);
    };
    window.addEventListener("afterprint", done);
    try { window.print(); } catch (e) { done(); }
  });
})();
"""
PIECES_JS = r"""/* Command pieces: cut one command line into pieces and find the table row that explains each.
   rows: for every table row, the list of code texts in its first cell.
   name: the card's own name ("docker run"); its words are explained by the card's "In one line" paragraph.
   Returns [{s, e, k, r}]: start, end, kind ("" when it is not certain: a wrong word is worse than none), and what explains
   the piece: a row number, "i" for that paragraph, -2 for nothing but the kind is certain, -1 for a piece that stays plain.
   Joined short options start with a "-" piece that has n, the end of the word: the page keeps that word on one line. */
function cmdPieces(text, rows, name) {
  var WIN = /^(tasklist|ipconfig|net|nltest|chkdsk|schtasks|findstr|qwinsta|bcdedit)$/;
  var ARG = /^(socat|ps|id|do|dnat|ansible|echo|man|kill|host|dig|ltrace|[A-Z].*|opentelemetry-instrument)$/;
  var SUB = /^(kubectl|ip|tc|git|docker|helm|aws|systemctl|nmcli|restic|npm|vault)$/;
  var DEEP = /^(aws|ip|compose|volume|system|node|service|stack|config|repo|qdisc)$/;
  var STOP = /^(\|\|?|&&|;|&|--|\$\(|\{|\})$/;
  /* after these options the next word is the operand, not a value: "program action option" (tests/option_values.py holds the ones that do take one) */
  var FLAG = /^(chage|chown|fdisk|gpg|grep|iostat|kill|mapfile|mdadm|pidstat|pmset|postconf|pstree|restorecon|route|sed|sh|sops|ss|terraform|trace\w+) |( logs -f|-it|^renice .*-p| -[A-Za-z]\d+)$|=/;
  function takes(t, o) { return !FLAG.test(t.q + " " + t.a + " " + o); }
  function cut(t) {
    var re = /&>>?|\d?>&\d|\d?>>?|(?:\$\((?:[^()]|\([^()]*\))*\)|"(?:\\.|[^"\\])*"|'[^']*'|`[^`]*`|\\\S?|[^\s|;&<>"'])+|\|\|?|&&?|[;<]|["'`]/g, m, out = [];
    while ((m = re.exec(t))) out.push({ t: m[0], s: m.index, e: m.index + m[0].length, r: -1 });
    return out;
  }
  function plain(s) { return s.replace(/^(["'])([\s\S]*)\1$/, "$2"); }
  function opt(s) { return /^[-+]{1,2}[\w?#%]/.test(s); }
  function hole(s) { return /^(<.+>|\[.+\]|(NAME|FILE|SRC|DEST|HOST|VALUE|N)(=VALUE)?|['"]?(\u2026|\.\.\.)['"]?)$/.test(s); }
  function same(f, t) {
    if (f === t || plain(f) === plain(t)) return true;
    var q = f.indexOf("="), at = 0, d = plain(f).split(/\u2026|\.{3}/), u = plain(t), z;
    if (d[1] != null && d.join("").length > 1 && !u.indexOf(d[0]) && (z = d[d.length - 1], !z || u.slice(-z.length) === z) &&
        d.every(x => { at = u.indexOf(x, at); return at >= 0; })) return true;
    return q > 0 && hole(f.slice(q + 1)) && t.slice(0, q + 1) === f.slice(0, q + 1);
  }
  var T = cut(text), seg = 0, prog = "", act = "", start = true, words = 0, out = [];
  T.forEach((t, i) => {
    var p = i ? T[i - 1] : {}, w = t.t;
    t.g = seg; t.q = prog; t.a = act;          /* its command, program and action */
    if (STOP.test(w) && !(prog === "nft" && /[{}]/.test(w))) { t.k = "part"; seg++; start = true; }
    else if (/^(\d|&)?[<>]/.test(w)) t.k = "part";
    else if (start && /^\w+=/.test(w)) t.k = "value";
    else if (start && opt(w)) t.k = "option";
    else if (start && p.k === "option" && /^-[ugCnp]$/.test(p.t)) t.k = "value";
    else if (start) { t.k = "program"; prog = w; act = ""; words = 0; start = /^(sudo|env|time|nohup|watch|nice|ionice|timeout|xargs|exec)$/.test(w); }
    else if (SUB.test(prog) && !words && /^(-[nCcfrH]|--context|--namespace)$/.test(p.t) && !opt(w)) t.k = "value";
    else if (opt(w) || (WIN.test(prog) && /^\/[a-z?_]+(:.*)?$/i.test(w))) t.k = "option";
    else if (/^[a-z][a-z-]+$/.test(w) && !ARG.test(prog) && (words ? words < 2 && p.k === "action" && (DEEP.test(prog) || DEEP.test(p.t)) : p.k === "program" || SUB.test(prog))) { t.k = "action"; act = w; words++; }
    else t.k = (p.k === "option" && /^\d/.test(w) && takes(t, p.t)) || /^[\w.-]+=/.test(w) ? "value" : "target";
  });

  var F = [];
  rows.forEach((cell, r) => {
    cell.forEach(f => {
      f = f.trim().replace(/[;,]+$/, "");
      var w = cut(f);
      if (w.length) F.push({ f, w, r });
    });
  });
  function claim(a, n, f) {
    for (var j = 0; j < n; j++) {
      var t = T[a + j], o = j ? f.w[j - 1].t : "";
      /* "-p NAME" is the general row: a row for this very name explains the name better */
      if (!(j && hole(f.w[j].t) && F.some(x => x.w.length < 2 && x.f === t.t))) t.r = f.r;
      if (opt(o) && t.k !== "part" && takes(t, o) && (!opt(t.t) || (o[0] === "-" && t.t[0] === "+"))) t.k = "value";
    }
    f.hit = 1;
  }
  /* a row for the bare command ("ssh-add": no argument) is not true of a longer one: then the card's name explains it */
  var own = (name || "").toLowerCase().split(/[\s\/,()]+/);
  function bare(f, i) {
    var nx = T[i + f.w.length];
    return T[i].k === "program" && nx && nx.g === T[i].g && nx.k !== "part" && f.w.every(w => own.indexOf(w.t.toLowerCase()) >= 0);
  }
  /* 1. whole words, the longest form first; an option again in the same command is the same option */
  F.slice().sort((a, b) => b.w.length - a.w.length).forEach(f => {
    var g = -1;
    for (var i = 0; i + f.w.length <= T.length; i++) {
      if (g >= 0 && T[i].g !== g) break;
      var ok = f.w.every((w, j) => {
        var t = T[i + j];
        return t.r < 0 && !(own.indexOf(w.t.toLowerCase()) >= 0 && bare(f, i)) && (same(w.t, t.t) || (j && hole(w.t) && !opt(t.t) && t.k !== "part"));
      });
      if (ok) { g = T[i].g; claim(i, f.w.length, f); i += f.w.length - 1; }
    }
  });
  /* 2. "-A 3" for -A3, "--opt" for --opt=value */
  F.forEach(f => {
    if (f.hit || !opt(f.f)) return;
    T.some((t, i) => {
      if (t.r >= 0 || t.k !== "option") return false;
      if (f.w.length < 3 && (t.t === f.f.replace(/\s+/, "") || t.t === f.f.replace(/\s+/, "=") ||
          (f.w.length === 1 && t.t.indexOf(f.f.replace(/=$/, "") + "=") === 0) ||
          (f.w[1] && hole(f.w[1].t) && t.t.indexOf(f.w[0].t) === 0 && /^=?[^a-z]/i.test(t.t.slice(f.w[0].t.length))))) { claim(i, 1, f); return true; }
    });
  });
  /* 3. joined short options: -rwbc 100 is -r -w -b -c 100 */
  var one = /^-\w+-?$/;
  T.forEach((t, i) => {
    if (t.r >= 0 || t.k !== "option" || !/^-\w{2,8}-?$/.test(t.t) || /^-\d+$/.test(t.t)) return;
    if (/^(openssl|find|terraform|tofu|java|jcmd|nmcli|dism|xinput)$|^[A-Z][a-z]+-[A-Z]/.test(t.q)) return;
    var hits = {}, n = 0;
    F.forEach(f => {
      var a = f.w[0].t, L = t.t.slice(1), nx = T[i + 1];
      if (f.hit || !one.test(a) || f.w.length > 2 || a.length > L.length + 1) return;
      var ls = a.slice(1).split("");
      if (!ls.every(c => L.indexOf(c) >= 0 && !hits[c])) return;
      if (f.w.length === 2) {
        var v = f.w[1].t, z = ls[ls.length - 1];
        if (nx && L.slice(-1) === z && nx.r < 0 && (same(v, nx.t) || (hole(v) && !opt(nx.t)))) { nx.r = f.r; if (takes(nx, t.t)) nx.k = "value"; }
        else return;
      }
      ls.forEach(c => { hits[c] = f; n++; });
      f.hit = 1;
    });
    if (n) t.h = hits;
  });
  /* 4. a form that is one part of a longer word: a field in a format, a port in an address */
  F.forEach(f => {
    if (f.hit || f.f.length < 2 || (opt(f.f) && f.f.length < 4)) return;
    var a = text.indexOf(f.f), z = a + f.f.length;
    if (a < 0 || text.indexOf(f.f, a + 1) >= 0) return;
    if (/[\w-]/.test(f.f[0]) && /[\w-]/.test(text[a - 1] || "")) return;
    if (/\w$/.test(f.f) && /[\w-]/.test(text[z] || "")) return;
    T.some(t => {
      if (t.r >= 0 || t.h || a < t.s || z > t.e || z - a === t.t.length) return false;
      (t.p = t.p || []).push({ s: a, e: z, k: opt(f.f) ? "option" : t.k === "target" && !/^["']/.test(t.t) ? 0 : "value", r: f.r });
      return true;
    });
  });

  /* no row: the name of the card, or a kind that cannot be anything else (a program, a known tool's action, an
     address or a path that does not follow an option or a redirect) */
  /* a target is only what looks like one: an address, a path, user@host, kind/name, or the unit of a systemctl action */
  function aim(t, i) {
    /* setsid, flock, systemd-run: the next word is a program */
    if (/^(setsid|flock|systemd-run)$/.test(t.q) && T[i - 1].k !== "part" || /^[a-z][^:"]*=/.test(t.t)) return false;
    return /^"?((https?|s3):\/\/|~?\/|\.\/|[A-Z]:(\\|$))\S*$|^([\w-]+@)?[a-z\d-]+(\.[\w-]+)+(:\d+)?(:?\/\S*)?$|^[\w-]+@[\w.-]+(:\S*)?$|^[a-z][\w-]+\/[\w.\/-]*$|^(PID|POD|CONTAINER)$/.test(t.t) ||
      (t.q === "systemctl" && t.a && !/=/.test(t.t));
  }
  function sure(t, i) {
    var w = t.t, p = T[i - 1] || {}, mine = own.indexOf(w.toLowerCase()) >= 0;
    /* "docker exec CONTAINER mongosh": the card's tool, run by another one; "openssl s_client": its action */
    if (mine && t.k === "target" && p.k !== "option") t.k = p.k === "program" ? "action" : "program";
    if (t.k === "program" ? /^(for|do)$|[^\w.-]/.test(w) : t.k !== "action") {
      return t.k === "target" && !/-Object$|^(for|do)$/.test(t.q) && p.k !== "part" && !(p.k === "option" && p.t.indexOf("=") < 0) && aim(t, i) ? -2 : -1;
    }
    return mine ? "i" : t.k === "program" || SUB.test(t.q) ? -2 : -1;
  }
  T.forEach((t, i) => {
    var r = t.r < 0 && !t.h && !t.p ? sure(t, i) : t.r;
    if (t.k === "target" ? !aim(t, i) : /^(for|do|done|while|if|then|fi)$/.test(t.t)) t.k = "";
    if (t.h) {
      out.push({ s: t.s, e: t.s + 1, k: "part", r: -1, n: t.e });
      for (var j = 1; j < t.t.length; j++) out.push({ s: t.s + j, e: t.s + j + 1, k: "option", r: t.h[t.t[j]] ? t.h[t.t[j]].r : -1 });
    } else if (t.p) {
      var at = t.s;
      t.p.sort((a, b) => a.s - b.s || b.e - a.e).forEach(p => {
        if (p.s < at) return;
        if (p.s > at) out.push({ s: at, e: p.s, k: t.k, r: -1 });
        p.k = p.k || t.k; out.push(p); at = p.e;
      });
      if (at < t.e) out.push({ s: at, e: t.e, k: t.k, r: -1 });
    } else out.push({ r: r, s: t.s, e: t.e, k: t.k });
  });
  return out;
}
"""
PIECES_DOM = r"""/* Command pieces: colour the "Read the command" line of a card when it nears the screen, and link it to the table */
(function () {
  if (typeof IntersectionObserver !== "function") return;
  var last = null, D = document, A = Array.from;
  function on(ev, f, cap) { D.addEventListener(ev, f, cap); }
  function set(n, o) { for (var k in o) n.setAttribute(k, o[k]); }
  function light(el) {
    var card = el && el.closest(".cmd-card"), r = card && el.getAttribute("data-r");
    if (last && last !== card) paint(last, null);
    if (card) paint(card, r);
    last = card;
  }
  function paint(card, r) {
    card.querySelectorAll("[data-r]").forEach(n => {
      n.classList.toggle(n.classList.contains("cp") ? "on" : "cp-on", n.getAttribute("data-r") === r);
    });
  }
  function dress(card) {
    if (window.cvExplain) cvExplain(card);          /* the marked line of its sample output (explained_output.py) */
    var para = re => A(card.children).find(n => n.tagName === "P" && re.test(n.textContent));
    var p = para(/^Read the command/), line = para(/^In one line/), head = card.querySelector("h3,h4");
    var code = p && p.querySelector("code"), tab = p && p.nextElementSibling;
    while (tab && tab.tagName !== "TABLE") tab = tab.tagName === "P" && /^What the/.test(tab.textContent) ? null : tab.nextElementSibling;
    if (tab && window.cvAdd) cvAdd(card, tab, cmdPieces);     /* the button of its moving scene (scenes/player.js) */
    if (!tab || code.querySelector(".cp")) return;
    var trs = tab.tBodies[0].rows, text = code.textContent, at = 0, first = true, frag = D.createDocumentFragment();
    var rows = A(trs, tr => A(tr.cells[0].querySelectorAll("code"), c => c.textContent));
    var key = D.createElement("div"), seen = {}, word, end = 0;
    /* the text up to z, inside the unbroken word while it lasts */
    function pass(z) {
      if (at < end) { var y = Math.min(z, end); word.append(text.slice(at, y)); at = y; }
      frag.append(text.slice(at, z)); at = z;
    }
    key.className = "cp-key"; key.textContent = "Pieces: ";
    cmdPieces(text, rows, head.textContent.split(" \u2014 ")[0]).forEach(q => {
      if (q.n) { pass(q.s); end = q.n; word = D.createElement("span"); word.className = "cp-w"; frag.append(word); }
      if (q.r === -1) return;
      var s = D.createElement("span"), w = text.slice(q.s, q.e), k = q.k === "part" ? "shell sign" : q.k, tr = q.r === "i" ? line : trs[q.r];
      pass(q.s);
      s.textContent = w;
      set(s, { class: "cp", title: k, tabindex: first ? 0 : -1, "data-k": q.k, role: tr ? "button" : "note",
        "aria-label": w + (k && ", " + k) + (tr ? ": " + (tr.cells ? tr.cells[1] : tr).textContent : "") });
      if (tr) { set(tr, { "data-r": q.r }); set(s, { "data-r": q.r }); }
      if (k && !seen[k]) {
        seen[k] = D.createElement("span"); seen[k].textContent = k;
        set(seen[k], { class: "cq", "data-k": q.k }); key.append(seen[k], " ");
      }
      (q.s < end ? word : frag).append(s); at = q.e; first = false;
    });
    if (first) return;
    pass(text.length);
    code.textContent = ""; code.append(frag);
    p.after(key);
    set(code, { role: "group", "aria-label": "The command in pieces: arrow keys move" });
  }
  var io = new IntersectionObserver(es => {
    es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); dress(e.target); } });
  }, { rootMargin: "400px 0px" });
  function watch(box) { box.querySelectorAll(".cmd-card").forEach(c => { io.observe(c); }); }
  /* the decoder page is watched as one block: its cards are looked at only once it is near */
  var page = D.getElementById("m-command-decoder");
  if (page) new IntersectionObserver((es, me) => {
    if (es.some(e => e.isIntersecting)) { me.disconnect(); watch(page); }
  }, { rootMargin: "400px 0px" }).observe(page);
  on("toggle", e => {
    var t = e.target;
    if (t.classList && t.classList.contains("cmd-sec") && t.open) setTimeout(() => { watch(t); }, 0);
  }, true);

  function linked(t) { return t.closest ? t.closest(".cp, [data-r]") : null; }
  on("pointerover", e => {
    var a = D.activeElement;
    light(linked(e.target) || (a && a.classList.contains("cp") ? a : null));
  });
  on("focusin", e => { light(e.target.closest(".cp")); });
  on("focusout", e => { if (e.target.closest(".cp")) light(null); });
  on("keydown", e => {
    var c = e.target.closest && e.target.closest(".cp"), step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (!c || e.ctrlKey || e.metaKey || e.altKey || (!step && e.key !== "Home" && e.key !== "End")) return;
    var all = A(c.closest("code").querySelectorAll(".cp"));
    var n = step ? all[all.indexOf(c) + step] : all[e.key === "Home" ? 0 : all.length - 1];
    e.preventDefault(); e.stopPropagation();
    if (n) { c.tabIndex = -1; n.tabIndex = 0; n.focus(); }
  });
})();
"""
PIECES_CSS = r"""/* command pieces (Command Decoder cards): the kind is the line under the piece, its label says the kind in words */
.cmd-card code[role=group] { font-size: 15px; line-height: 2.2; }
.cp, .cq { padding: 2px 4px; border: 1px solid var(--cp); border-bottom-width: 3px; border-radius: 4px; background: color-mix(in srgb, var(--cp) 22%, var(--bg2)); color: var(--fg);
  -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.cp { cursor: help; }
.cp-key { margin: -6px 0 14px; font-size: 13px; line-height: 2; color: var(--fg-dim); }
.cq { margin-right: 6px; padding: 1px 7px; white-space: nowrap; }
.cmd-card [data-k=program] { --cp: var(--t-blue); border-bottom-style: double; border-bottom-width: 4px; }
.cmd-card [data-k=action] { --cp: var(--t-violet); border-bottom-width: 5px; }
.cmd-card [data-k=option] { --cp: var(--t-teal); }
.cmd-card [data-k=value] { --cp: var(--t-amber); border-bottom-style: dashed; }
.cmd-card [data-k=target] { --cp: var(--t-rose); border-bottom-style: dotted; }
.cmd-card [data-k=part], .cmd-card [data-k=""] { --cp: var(--fg-dim); }
.cp-w { white-space: nowrap; }
.cp + .cp { margin-left: 2px; }
.cp.on { background: var(--accent); color: var(--on-accent); }
.cp:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
#main tr.cp-on td { background: var(--accent-soft); }
#main tr.cp-on td:first-child { box-shadow: inset 4px 0 0 var(--accent); }
.cmd-card p.cp-on { background: var(--accent-soft); box-shadow: -4px 0 0 var(--accent); }
@media (forced-colors: active) { .cp.on, #main .cp-on { outline: 2px solid Highlight; } }
"""
UI_CSS += PIECES_CSS + OUTPUT_CSS


def squeeze(js):
    """Drop the spaces around operators in PIECES_JS and PIECES_DOM (comments already gone), and the ";" before a "}": the code
    has no empty loop and no such string. Strings and regular expressions are kept as they are; the code there never divides, so a "/" always
    starts a regular expression."""
    js = re.sub(r"(?<=[\w\])]) - (?=\w)", "-", js)
    return re.sub(r'''("(?:\\.|[^"\\])*"|/(?:\\.|\[(?:\\.|[^\]\\])*\]|[^/\\\n\[])+/[gi]*)|\s*([=<>&|?:;,{}()!+]+)\s*''',
                  lambda m: m.group(1) or m.group(2), js).replace(";}", "}")


PIECES_SCRIPT = squeeze(minify_script('<script>(function () {\n"use strict";\n' + PIECES_JS + PIECES_DOM + "})();</script>")
                        [len("<script>"):-len("</script>")])
OUTPUT_SCRIPT = ('(function(){"use strict";var OUTPUT_DATA=' + json.dumps(OUTPUT, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
                 + squeeze(minify_script("<script>" + OUTPUT_JS + "</script>")[len("<script>"):-len("</script>")]) + "})();")


# the page is near the artifact size cap: comments and indentation go (page_slim.py)
UI_CSS = minify_css(UI_CSS) + "\n"
UI_SCRIPT = minify_script(UI_SCRIPT + "</script>")
UI_SCRIPT = UI_SCRIPT[:-len("</script>")] + PIECES_SCRIPT + "\n" + OUTPUT_SCRIPT + "\n</script>"
