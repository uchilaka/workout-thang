# Workout Thang — Design System (v1)

**Source of truth:** the Workout Thang Design System in Claude Design. This file is an export of it. The same tokens, in W3C Design Tokens (DTCG) format, are in [`tokens/tokens.json`](tokens/tokens.json). Run `python3 tool/check_contrast.py` to check them. A copy of its tokens and component code, as installed on the UX flows canvas, lives in [`ux-flows/ds/workoutthang/`](ux-flows/ds/workoutthang/). The previous draft is kept at [`archive/DESIGN_SYSTEM-v0.md`](archive/DESIGN_SYSTEM-v0.md).

Workout Thang is a warm, encouraging workout tracker. It should feel like a friendly gym buddy, not a drill sergeant.

## Content fundamentals

- Speak to the person as "you", in short, encouraging sentences: "Nice work. Three sets down." "Ready when you are."
- Sentence case everywhere. No ALL CAPS, no emoji as decoration. Celebrate with words and the `accent` color.
- Numbers are the heroes: weights, reps and streaks are set in `stat`.
- Never shame a missed day: "Welcome back" beats "You missed 3 days".
- Physical therapy (PT) copy defers to the person's physical therapist: "If something feels sharp or wrong, stop and check in with them."

## Visual foundations

### Color

Two themes, light and dark. The dark theme is a warm cocoa, never pure black.

| Token | Light | Dark | Use |
|---|---|---|---|
| `surface-100` | `#FBF5EC` | `#211812` | Page background |
| `surface-200` | `#F3E8D8` | `#2E2219` | Cards and raised panels |
| `ink` | `#2E2018` | `#F6EBDD` | Body and heading text |
| `ink-muted` | `#6B5546` | `#CBB8A3` | Secondary text, captions, hints |
| `brand` | `#B84A24` | `#E8805A` | The one primary action per screen, key numbers |
| `on-brand` | `#FFF8F0` | `#2A1308` | Text and icons on `brand` |
| `accent` | `#E9A23B` | `#F0B658` | Streaks, celebrations, highlights. Never text |
| `on-accent` | `#2E2018` | `#2E2018` | Text and icons on `accent` (dark in both themes) |
| `sage` | `#557848` | `#9DBB8C` | Progress, completed sets, recovery. Always with a label or check |
| `on-sage` | `#FFF8F0` | `#2E2018` | Text and icons on `sage` (avatar initials, done days, set checks) |
| `cocoa` | `#4A2F22` | `#A8826A` | Anchor blocks, control borders, dividers. Not body text. In dark it is a light tan, so text on a `cocoa` fill is `surface-100` |
| `focus-ring` | `#2E2018` | `#F6EBDD` | 2px keyboard focus outline, 2px offset |

Rules:
- Text is `ink` or `ink-muted` on `surface-100` or `surface-200`.
- Text never takes `accent`, `sage` or `cocoa` as its color. On those fills use `on-accent`, `on-sage` and `surface-100`.
- Every text pair meets 4.5:1 and every border, fill and icon 3:1, in both themes. `python3 tool/check_contrast.py` enforces this.
- Color never carries meaning alone. Progress shows its count ("Sets: 3 of 5"), and a done set shows a check mark.

### Typography

Two Google Fonts: Fraunces for headlines and Nunito for everything else. They fall back to Georgia and system-ui.

| Style | Family | Size / line | Weight | Use |
|---|---|---|---|---|
| `display-lg` | Fraunces | 48 / 48 | 700 | Screen heroes |
| `heading` | Fraunces | 24 / 30 | 600 | Section and card titles |
| `body` | Nunito | 16 / 24 | 400 | Default text |
| `label` | Nunito | 13 / 18 | 700 | Field labels, small headers |
| `stat` | Nunito | 32 / 36 | 800 | Weights, reps, streak counts |

### Space and shape

- **Spacing:** `space-1` 4px (icon to label), `space-2` 8px (tight stacks), `space-3` 16px (card padding, list gaps), `space-4` 24px (screen gutters, section gaps), `space-5` 40px (between major sections).
- **Radius:** `radius-sm` 8px (inputs, chips), `radius-md` 16px (cards, buttons), `radius-lg` 24px (hero cards, sheets), `radius-pill` 999px (pills, progress bars, toggles).
- **Depth:** tonal surfaces (`surface-200` on `surface-100`), not drop shadows.
- **Touch targets:** at least 44px.

### Iconography

No icon set has been chosen yet. Use rounded line icons with a 2px stroke that take their color from `ink`. Action icons always come with a text label, and icon-only buttons carry an accessible label.

## Components

```
┌──────────── Actions ────────────┐ ┌──────────── Feedback ───────────┐
│ Button                          │ │ ProgressBar                     │
│  primary · secondary · quiet    │ │  label + count, sage fill       │
├──────────── Logging ────────────┤ ├────────── Celebration ──────────┤
│ SetRow                          │ │ StreakCard                      │
│  weight × reps, or reps only    │ │  sunflower card, day count      │
└─────────────────────────────────┘ └─────────────────────────────────┘
```

| Component | Props | Guidance |
|---|---|---|
| `Button` | `variant` (`primary`, `secondary`, `quiet`), `disabled`, `type`, `onClick`, `children` | One `primary` per screen ("Start workout"). `secondary` for alternatives, `quiet` for low-key links ("Skip"). Sentence-case, verb-first labels. Never fill a button with `accent` or `sage`. |
| `ProgressBar` | `value`, `max`, `label` | The text always states the count ("Sets: 3 of 5"). Sage fill on a `surface-200` track with a `cocoa` hairline. |
| `SetRow` | `number`, `reps`, `weight?`, `unit?` (`lb`, `kg`, `bodyweight`), `done`, `onToggle` | For bodyweight and PT exercises, leave out `weight` (or set `unit` to `bodyweight`) and the row shows "15 reps". The done toggle is a 44px round button that fills sage with a check mark and sets `aria-pressed`. |
| `StreakCard` | `days`, `message?` | Once per screen, near the top. Text is `on-accent`. Hide it at zero days. After a break, say "Welcome back", never a guilt trip. |

The components are plain React 18 (`window.WorkoutThang`), with their styles in `bundle.css`. See [`ux-flows/ds/workoutthang/components/`](ux-flows/ds/workoutthang/components/).
