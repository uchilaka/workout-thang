# Design system changelog

## v1 — 2026-12-04

- `DESIGN_SYSTEM.md` and `UX_FLOWS.md` replaced with exports of the Claude Design System artifact and UX flows canvas. The v0 drafts moved to `archive/`.
- New palette: terracotta `brand`, sunflower `accent`, sage, cocoa on cream, plus a warm cocoa dark theme. Fraunces headlines, Nunito body.
- Components: Button, ProgressBar, SetRow (with a bodyweight, reps-only mode), StreakCard.
- Flows now cover PT recovery (week setup, YouTube form videos, pain check) and in-app accountability buddies. The v0 strength/intervals/cardio runner flows are archived, not carried over.
- `tokens/tokens.json` converted to the v1 tokens, still in DTCG format with primitives and light/dark semantic layers. Semantic names now match the design system (`surface-100`, `ink`, `brand`, …). v0 groups with no v1 equivalent (session colors, status, timer, elevation, motion, haptics) are dropped; v0 is kept at `archive/tokens-v0.json`.
- `tool/check_contrast.py` now checks the 14 pairs the v1 screens render. **5 pairs fail**: light `on-accent` on `sage` (4.41, needs 4.5) and `sage` on `surface-200` (2.94, needs 3.0); dark `surface-100` on `cocoa` (2.58, needs 4.5), `cocoa` on `surface-100` (2.58, needs 3.0) and `cocoa` on `surface-200` (2.29, needs 3.0).
- Contrast fixes, applied to `tokens/tokens.json`, the Design System artifact, the flows canvas and `ux-flows/`: light `sage` `#6F9160` → `#557848`; new `on-sage` token (light `#FFF8F0`, dark `#2E2018`) for text and checks on sage, replacing `on-accent` there; dark `cocoa` `#7A5240` → `#A8826A`. All 14 pairs now pass in both themes.

## v0 — 2026-12-04 (draft)

- Initial tokens from the requirements interview: coral/cream palette, plum/sky/sage session colors, Nunito type scale, 4pt spacing, generous radii.
- Contrast pass: labels on coral use dark text (white fails AA); light `timer.work` moved to coral 600; dark-mode soft tints moved to new 900 steps so badge text passes 4.5:1.
- Awaiting the Claude Design build; values may change on reconciliation.
