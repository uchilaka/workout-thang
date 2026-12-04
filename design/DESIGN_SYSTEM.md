# Workout Thang — Design System (draft v0)

**Status:** draft. Claude Design is the visual source of truth; it gets built from `CLAUDE_DESIGN_BRIEF.md`. Its export is reconciled into `tokens/tokens.json`, and the Flutter theme is generated from that file. Until the export lands, the values here are the starting point.

## Principles

1. **Warm, not loud.** Coral and cream, soft corners, friendly copy. Encouraging, never drill-sergeant.
2. **Readable mid-set.** Anything you look at during a set (timer, reps, weight) is large, bold, and in tabular numerals, so digits don't jump around as they change.
3. **One thumb, sweaty hands.** Primary actions sit in the bottom third of the screen, with tap targets of at least 44pt and generous spacing between destructive and primary actions.
4. **Color carries meaning, never alone.** Each session type has a color, an icon, and a label.
5. **Calm by default, celebrate the finish.** Motion stays quiet until a set is logged or a workout is done.

## Tokens

Defined in [`tokens/tokens.json`](tokens/tokens.json) in W3C Design Tokens (DTCG) format. There are two layers:

```
primitive.color.coral.400  ─┐   raw palette; never used by
primitive.color.cream.50   ─┤   widgets directly
                            ▼
semantic.{light,dark}.accent.default   what widgets use;
semantic.{light,dark}.bg.canvas        one name, two modes
```

### Color roles

| Role | Light | Dark | Use |
|---|---|---|---|
| `bg.canvas` | cream 50 | cream 950 | Screen background |
| `bg.surface` | white | cream 900 | Cards, sheets |
| `bg.surfaceSunken` | cream 100 | cream 850 | Inputs, wells, list groups |
| `accent.default` | coral 400 | coral 400 | Primary button fill, selection |
| `text.onAccent` | cream 950 | cream 950 | Label on coral (dark text: white on coral fails contrast) |
| `text.accent` | coral 700 | coral 300 | Links, accent text |
| `session.strength` | coral | coral | Strength badge, icon |
| `session.intervals` | plum | plum | Intervals badge, icon |
| `session.cardio` | sky | sky | Cardio badge, icon |
| `session.rest` | sage | sage | Rest day |
| `timer.work` / `timer.rest` | coral / sage | coral / sage | Timer ring phases |
| `status.*` | sage / amber / berry | lighter steps | Success, warning, danger |

Every session color has a `…Soft` partner used as its background tint.

**Contrast:** `python3 tool/check_contrast.py` checks 26 foreground/background pairs in both modes (WCAG AA: 4.5:1 for text, 3:1 for rings, borders, and large text) and exits non-zero on any failure. All pairs currently pass.

### Typography

Nunito, bundled as an asset (rounded, friendly, open source under the SIL Open Font License). Numbers that change during a session use tabular figures. **To verify in M1:** Nunito's tabular-figure support. If it falls short, numerals switch to Inter.

| Style | Size/Line | Weight | Use |
|---|---|---|---|
| `display.timer` | 80/84 | 800, tabular | Countdown in the runner |
| `display.lg` | 40/44 | 800 | Summary hero numbers |
| `title.lg` | 28/34 | 800 | Screen titles |
| `title.md` | 22/28 | 700 | Section headers, card titles |
| `title.sm` | 18/24 | 700 | List group headers |
| `body.lg` | 17/24 | 500 | Default body |
| `body.md` | 15/22 | 500 | Secondary body |
| `label.lg` | 17/22 | 800 | Primary buttons |
| `label.md` | 15/20 | 700 | Secondary buttons, chips |
| `label.sm` | 13/18 | 700 | Badges, tab labels |
| `caption` | 12/16 | 600 | Metadata |
| `numeric.md` | 22/28 | 800, tabular | Weight, reps, and distance in set rows |

**Dynamic Type:** body, label, and title styles scale with the iOS text size setting. `display.timer` is clamped at 1.3× so the ring layout holds. Layouts must survive the largest accessibility size without truncating set data; rows wrap to two lines instead.

### Space, shape, elevation, motion

- **Space:** 4pt grid (`space.1`=4 … `space.16`=64). Screen side padding is `space.5` (20); spacing between cards is `space.3` (12).
- **Radius:** `sm` 10 (chips, inputs), `md` 16 (cards), `lg` 24 (sheets), `xl` 32 (hero cards), `pill` (buttons, badges). Corners are generous on purpose, to match the warm direction.
- **Elevation:** light mode uses warm-tinted shadows (`card`, `raised`); dark mode uses surface steps and no shadows.
- **Motion:** `fast` 120ms (press), `base` 200ms (transitions), `slow` 320ms (sheets), `celebrate` 600ms with the `bounce` curve (set logged, workout done). Reduce Motion replaces bounce and scale effects with fades.
- **Haptics:** `selection` → selectionClick, `setLogged` → medium impact, `countdownTick` → light impact, `phaseChange` and `sessionComplete` → heavy impact. Haptics can be turned off in Settings.

## Components (PoC inventory)

```
┌──────────────── Foundations ─────────────────┐
│ AppButton  NumberStepper  SegmentedControl   │
│ TextField  SessionTypeBadge  EmptyState      │
├──────────────── Planning ────────────────────┤
│ WeekStrip ─▶ DayCell   WorkoutCard           │
│ ExerciseRow (with VideoThumb)                │
├──────────────── Running ─────────────────────┤
│ TimerRing  IntervalTimeline  SetRow          │
│ RestTimerSheet  VideoSheet  CelebrationBurst │
├──────────────── Shell ───────────────────────┤
│ TabBar (Today · Week · Library · Settings)   │
└──────────────────────────────────────────────┘
```

| Component | Variants / states | Notes |
|---|---|---|
| `AppButton` | primary, secondary, ghost, destructive × md(48)/lg(56); pressed, disabled, loading | Pill shape; primary has a coral fill with a dark label |
| `NumberStepper` | weight, reps, seconds | Big tabular value, −/+ at 44pt, long-press to repeat, tap the value to type |
| `SegmentedControl` | 2–3 segments | Units toggle, session type filter |
| `SessionTypeBadge` | strength, intervals, cardio, rest | Icon, label, and soft tint; color is never the only signal |
| `DayCell` | unplanned, planned, rest, today, completed, missed | Weekday letter and date; a dot or badge shows the type |
| `WeekStrip` | seven `DayCell`s, scrollable | Today highlighted with a coral ring |
| `WorkoutCard` | compact (in the week), expanded (Today) | Title, type badge, block count, estimated duration, Start CTA |
| `ExerciseRow` | view, edit (drag handle) | Name, targets summary, video thumbnail if a link is set |
| `SetRow` | upcoming, active, logged | Weight × reps steppers and a check button; logged rows show a sage check |
| `TimerRing` | work, rest, paused | `display.timer` digits; ring color from `timer.*` |
| `IntervalTimeline` | horizontal segments | Shows round progress and the next phase |
| `RestTimerSheet` | running, ending (last 3s) | Auto-opens after a set; +15s, Skip |
| `VideoSheet` | loading, playing, unavailable | Inline YouTube player; "Open in YouTube" fallback for videos that block embedding |
| `EmptyState` | week, library, history | Friendly illustration slot, one sentence, one CTA |
| `CelebrationBurst` | set, session | Confetti or a sage pulse; respects Reduce Motion |

## Voice

Second person, short, upbeat: "Nice. 3 sets down." / "Rest up — 45s." / "No plan yet. Let's build your week." Avoid shame language for missed days ("Missed" → "Skipped").
