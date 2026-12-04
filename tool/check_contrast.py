#!/usr/bin/env python3
"""Check WCAG contrast for the semantic color pairs the UI actually renders.

Usage: python3 tool/check_contrast.py [path/to/tokens.json]
Exits 1 if any pair falls below its minimum ratio, so it can gate CI.
"""
import json
import re
import sys
from pathlib import Path

TOKENS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "design/tokens/tokens.json"

# (foreground, background, minimum ratio). 4.5 = WCAG AA body text;
# 3.0 = AA large text (>= 18.66px bold) and non-text UI such as rings and borders.
# accent.default vs bg.canvas is deliberately absent: a filled button is identified
# by its dark label (text.onAccent), so the fill needs no ratio against the page.
PAIRS = [
    ("text.primary", "bg.canvas", 4.5),
    ("text.primary", "bg.surface", 4.5),
    ("text.primary", "bg.surfaceSunken", 4.5),
    ("text.secondary", "bg.canvas", 4.5),
    ("text.secondary", "bg.surface", 4.5),
    ("text.secondary", "bg.surfaceSunken", 4.5),
    ("text.accent", "bg.canvas", 4.5),
    ("text.accent", "bg.surface", 4.5),
    ("text.accent", "bg.accentSoft", 4.5),
    ("text.onAccent", "accent.default", 4.5),
    ("text.onAccent", "accent.pressed", 4.5),
    ("text.success", "status.successSoft", 4.5),
    ("text.danger", "status.dangerSoft", 4.5),
    ("text.primary", "status.warningSoft", 4.5),
    ("session.strength", "session.strengthSoft", 4.5),
    ("session.intervals", "session.intervalsSoft", 4.5),
    ("session.cardio", "session.cardioSoft", 4.5),
    ("session.rest", "session.restSoft", 4.5),
    ("session.strength", "bg.surface", 3.0),
    ("session.intervals", "bg.surface", 3.0),
    ("session.cardio", "bg.surface", 3.0),
    ("session.rest", "bg.surface", 3.0),
    ("timer.work", "bg.canvas", 3.0),
    ("timer.rest", "bg.canvas", 3.0),
    ("border.focus", "bg.surface", 3.0),
    ("text.primary", "bg.accentSoft", 4.5),
]


def lookup(tree, dotted):
    node = tree
    for part in dotted.split("."):
        node = node[part]
    return node["$value"]


def resolve(tokens, value):
    match = re.fullmatch(r"\{(.+)\}", value)
    return resolve(tokens, lookup(tokens, match.group(1))) if match else value


def luminance(hex_color):
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def ratio(fg, bg):
    hi, lo = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main():
    tokens = json.loads(TOKENS.read_text())
    failures = 0
    for mode in ("light", "dark"):
        scheme = tokens["semantic"][mode]
        print(f"\n{mode}")
        for fg_name, bg_name, minimum in PAIRS:
            fg = resolve(tokens, lookup(scheme, fg_name))
            bg = resolve(tokens, lookup(scheme, bg_name))
            r = ratio(fg, bg)
            ok = r >= minimum
            failures += not ok
            print(f"  {'ok  ' if ok else 'FAIL'} {r:5.2f} (min {minimum}) {fg_name} on {bg_name}")
    print(f"\n{failures} failing pair(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
