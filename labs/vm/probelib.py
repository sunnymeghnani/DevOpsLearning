"""Pure helpers for the command availability probe: no Docker, no VM, no network, nothing is executed.

The probe later boots several Linux systems in throwaway VMs and records where each handbook command is
installed. This module decides WHICH command names are probed: the first word of every decoder card's
Match keys, plus the command words and wrappers of every roadmap key command (roadmap.json). Only plain
names (PLAIN_NAME) are probed; anything else (absolute paths, PowerShell cmdlets, "!") is listed as skipped.
Cards of the Windows / macOS family are not probed, and neither is a name that only those cards carry.

Unit-tested in tests/test_probe.py.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import command_decoder as D  # noqa: E402

PLAIN_NAME = re.compile(r"[a-z0-9][a-z0-9._+-]*\Z")
EXCLUDED_FAMILIES = ("windows-and-macos.md",)
GUEST_SCRIPT = Path(__file__).with_name("probe_guest.sh")   # runs inside each VM: is each command here?
PRESENCE_CODES = ("y", "root", "bb", "sh", "missing")


def split_plain(words: list[str]) -> tuple[list[str], list[str]]:
    """(sorted unique plain names, sorted unique other words)."""
    uniq = set(words)
    return sorted(w for w in uniq if PLAIN_NAME.match(w)), sorted(w for w in uniq if not PLAIN_NAME.match(w))


def wrappers_used(line: str) -> list[str]:
    """The wrappers ("sudo", "timeout", ...) each segment of `line` starts with, in order, no duplicates.
    Walks a segment the way command_decoder.command_words strips them, stopping at the first other word."""
    out = []
    for raw in D._shell_words(line):
        i = 0
        while i < len(raw):
            w = raw[i]
            if w in D.LEAD_KEYWORDS or D.ENV_ASSIGN_RE.match(w):
                i += 1
                continue
            if w not in D.WRAPPERS:
                break
            if w not in out:
                out.append(w)
            vf = D.WRAPPER_VALUE_FLAGS.get(w, set())
            i += 1
            while i < len(raw) and raw[i].startswith("-"):
                i += 2 if raw[i] in vf else 1
            if w in ("timeout", "chroot"):          # timeout [-s SIG] DURATION cmd / chroot DIR cmd
                i += 1
    return out


def key_command_words(cmd: str) -> list[str]:
    """Command words of one key command, as written: what segments() finds (nested commands too), the
    first command word of each raw segment (segments() drops absolute paths) and the wrappers."""
    words = [ws[0] for ws in D.segments(cmd)]
    for raw in D._shell_words(cmd):
        cw = D.command_words(raw)
        if cw and not cw[0].startswith("-"):      # "$(...) --format x" leaves a segment starting at an option
            words.append(cw[0])
    return words + wrappers_used(cmd)


def probe_list(here: str) -> dict:
    _, cards = D.load_cards(here)
    excluded = [c for c in cards if c["file"] in EXCLUDED_FAMILIES]
    included = [c for c in cards if c["file"] not in EXCLUDED_FAMILIES]
    card_heads = {k.split()[0] for c in included for k in c["keys"]}
    # a name only Windows / macOS cards carry is theirs, even where a key command uses it (macOS "log show")
    # a few of them also exist on Linux (more, net, klist): deliberately not probed until a Linux card carries them
    excluded_only = {k.split()[0] for c in excluded for k in c["keys"]} - card_heads
    with open(os.path.join(here, "roadmap.json"), encoding="utf-8") as f:
        roadmap = json.load(f)
    words = set(card_heads)
    for node in roadmap["nodes"]:
        for cmd in node.get("commands", []):
            words.update(w for w in key_command_words(cmd) if D.normalize_head(w) not in excluded_only)
    names, other = split_plain(list(words))
    return {"names": names, "skipped": [(w, "not a plain name") for w in other],
            "excluded_cards": sorted(c["name"] for c in excluded)}


def parse_presence(text: str) -> tuple[dict, dict]:
    """(facts, presence) from probe_guest.sh output. facts: "shell", "path", "os" (and any other S line);
    presence: name -> one of PRESENCE_CODES. Any other line (login banners, noise, a bad code) is ignored."""
    facts, presence = {"shell": "", "path": "", "os": ""}, {}
    for line in text.splitlines():
        parts = line.split("\t", 2)
        if len(parts) != 3:
            continue
        kind, key, value = parts
        if kind == "S" and key:
            facts[key] = value
        elif kind == "P" and key and value in PRESENCE_CODES:
            presence[key] = value
    return facts, presence
