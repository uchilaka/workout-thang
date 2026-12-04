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
# 3.0 = AA large text (>= 18.66px bold) and non-text UI such as fills, borders and icons.
# Each pair is one the v1 screens actually render (design/ux-flows/*.dc.html).
# brand vs surface-100 as a fill is deliberately absent: a filled button is identified
# by its on-brand label, so the fill needs no ratio against the page.
PAIRS = [
    ("ink", "surface-100", 4.5),
    ("ink", "surface-200", 4.5),
    ("ink-muted", "surface-100", 4.5),
    ("ink-muted", "surface-200", 4.5),
    ("brand", "surface-100", 4.5),         # links and key numbers set in brand
    ("on-brand", "brand", 4.5),            # primary button labels, avatar initials
    ("on-accent", "accent", 4.5),          # streak card, cheer banner, avatar initials
    ("on-sage", "sage", 4.5),              # avatar initials, day labels and set checks on sage
    ("surface-100", "cocoa", 4.5),         # text on the cocoa video card and buddy alert
    ("sage", "surface-200", 3.0),          # progress fill on its track
    ("cocoa", "surface-100", 3.0),         # input, toggle and chip borders
    ("cocoa", "surface-200", 3.0),
    ("focus-ring", "surface-100", 3.0),
    ("focus-ring", "surface-200", 3.0),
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
