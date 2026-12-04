# Claude Design brief — Workout Thang

How this works: paste the prompt below into a new Claude Design project and attach `design/tokens/tokens.json`, `design/DESIGN_SYSTEM.md`, and `design/UX_FLOWS.md`. Iterate visually there. When you're happy, export a handoff (tokens and screens, in whatever formats Claude Design offers) and drop it in `design/claude-design-export/`. The agent reconciles `tokens.json` from it and records what changed in `design/CHANGELOG.md`.

Claude Design owns **how it looks**. `UX_FLOWS.md` owns **how it behaves**. If a design implies a behavior change, update `UX_FLOWS.md` in the same pass.

---

## Prompt (paste this)

> Design a warm, friendly iOS workout app called **Workout Thang** for a small group of friends. It plans a week of workouts ahead and runs each day's session. Attached are draft design tokens (DTCG JSON), a design-system doc, and UX flows. Treat them as the starting point: you may refine the palette, type, and shapes, but keep the token *names* and roles so the app can consume your output.
>
> **Direction:** peach/coral and cream, sage for success, plum for intervals, sky for cardio. Rounded font (Nunito), generous corner radii, soft warm shadows. Encouraging and playful, like a supportive friend, not a drill sergeant. Must look great in both light and dark mode.
>
> **Hard constraints:**
> - iPhone, portrait, 393×852 frames (iPhone 15/16 size), safe areas respected.
> - Tap targets ≥ 44pt; primary actions in the bottom third.
> - Numbers that change mid-workout (timer, reps, weight) are huge, bold, and tabular, readable at arm's length.
> - WCAG AA contrast. Labels on coral fills are dark, not white.
> - Session types are distinguishable by icon and label, not by color alone.
> - Show one screen at the largest Dynamic Type size to prove the layouts reflow.
>
> **Deliverables, in order:**
> 1. **Foundations page:** color roles (light and dark), type scale, spacing, radii, elevation.
> 2. **Components page:** every component in the inventory table with all listed states: AppButton, NumberStepper, SegmentedControl, SessionTypeBadge, DayCell, WeekStrip, WorkoutCard, ExerciseRow, SetRow, TimerRing, IntervalTimeline, RestTimerSheet, VideoSheet, EmptyState, CelebrationBurst, TabBar.
> 3. **Screens (light, then dark):**
>    - Today: a planned workout card with Start; also a rest-day variant and a nothing-planned variant
>    - Week planner: a seven-day strip plus day detail; also the empty "Plan your week" state with "Copy last week"
>    - Workout builder: an ordered list of strength, interval, and cardio blocks; the add-exercise flow
>    - Exercise editor: name, type, default targets, YouTube link with a thumbnail preview
>    - Runner (strength): current exercise, set rows, the active set with steppers, then the rest timer sheet
>    - Runner (intervals): the big timer ring in the work phase and the rest phase, with the interval timeline
>    - Runner (cardio): elapsed time, then the distance-entry step
>    - Video sheet over the runner
>    - Session summary with the celebration moment
>    - Settings: units (lb/kg, mi/km), sounds, haptics
> 4. **Flow prototype** linking Today → Runner → Summary and Week → Day → Assign workout, following `UX_FLOWS.md`.
>
> **Out of scope:** recovery/mobility sessions, accounts, social features, Apple Health, Apple Watch.

---

## Reconciliation checklist (agent side, after export)

- [ ] Export saved under `design/claude-design-export/` (raw, unedited)
- [ ] `tokens.json` updated: same names, new values; any new token named by role, not by appearance
- [ ] `python3 tool/check_contrast.py` passes
- [ ] `DESIGN_SYSTEM.md` tables match the tokens
- [ ] `UX_FLOWS.md` updated if the screens changed behavior
- [ ] `design/CHANGELOG.md` entry: what changed and why
