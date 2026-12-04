# Workout Thang — Proof-of-concept build plan (Flutter, iOS first)

## Context

Workout Thang is a personal workout app for its author and a few friends. It plans a week of workouts ahead and then runs each day's session: strength sets with rest timers, timed intervals with audio and haptic cues, and cardio. Each exercise carries an optional YouTube demo. Recovery sessions (mobility, stretching) are deliberately left for a later phase.

The goal of this first build is a demo-ready proof of concept on the iOS Simulator, built agentically: after the design review, Claude builds through to the demo on its own and stops only for blockers or decisions the user must make. The design system comes first so every screen is built from the same tokens and components rather than being restyled later.

## Technical Design

**Stack.** Flutter, in Dart, targeting iOS only for now. All data stays on the device: no accounts, no backend, nothing to host. That keeps the PoC clear of hosting questions.

**Source-of-truth split.** Claude Design owns how the app looks. The repo owns how it behaves, and the code that implements both.

```
 Claude Design ──export──▶ design/claude-design-export/
                                  │ reconcile (agent)
                                  ▼
 design/tokens/tokens.json ──generate──▶ packages/thang_design
   (DTCG, contrast-checked)               (ThemeData + extensions,
                                           components, goldens)
                                  │
 design/UX_FLOWS.md ─────────────▶ app/  (features, state, data)
   (behavior contract)                    │
                                          ▼
                                  drift (SQLite, on device)
```

**Why these choices:**
- *Generated theme over a hand-written one:* when the Claude Design export changes a value, the update is one regenerate and nothing gets edited by hand. A golden-test diff shows exactly what moved.
- *drift (typed SQLite) over key-value storage:* week plans, templates, and set logs are relational, and history queries ("last time I did goblet squats") need joins.
- *Riverpod for state:* a widely used Flutter choice, it makes timers and session state testable without widgets.
- *Timers store end times, not tick counts:* this keeps them correct across screen lock and backgrounding, the classic failure in workout timers.
- *Embedded YouTube iframe player with an "Open in YouTube" fallback:* some videos block embedding, and the official iframe player is the supported route.

**Agentic iteration loop.** Each milestone runs the same loop until its exit criteria pass:

```mermaid
flowchart LR
    Spec[Read UX_FLOWS and DESIGN_SYSTEM] --> Test[Write widget and unit tests first]
    Test --> Build[Implement]
    Build --> Check{flutter analyze and test green?}
    Check -- no --> Build
    Check -- yes --> Sim[Run on iOS Simulator and screenshot]
    Sim --> Look{Matches the design and flow?}
    Look -- no --> Build
    Look -- yes --> Commit[Conventional commit]
    Commit --> Next([Next milestone])
```

## Execution Steps

0. **Design review (now):** the user reviews this plan and the design artifacts, then builds the system in Claude Design from `design/CLAUDE_DESIGN_BRIEF.md`.
1. **M0 Toolchain and scaffold:** the user installs Xcode from the App Store. Claude installs Flutter (via mise), CocoaPods, and the iOS simulator runtime; creates the Flutter app and the `thang_design` package; and adds lint, CI-style `make check`, and a repo `CLAUDE.md` for agent conventions.
2. **M1 Design system in code:** token-to-Dart generator; light and dark `ThemeData` plus `ThemeExtension`s; the 16 PoC components, each with golden tests; a dev-only gallery route for simulator screenshots. Reconcile the Claude Design export as soon as it lands; this does not block later milestones.
3. **M2 Data layer:** drift schema, repositories, metric storage with unit conversion, and a seed library of about 15 exercises with YouTube links.
4. **M3 Library and builder:** exercise editor with a YouTube preview; workout builder with reorderable strength, interval, and cardio blocks.
5. **M4 Week planner:** seven-day strip, assigning a workout or rest to a day, copy last week.
6. **M5 Session runner:** strength logging with an auto rest timer, interval engine with cues, cardio timer, wakelock, haptics and sounds, video sheet, pause and end-early.
7. **M6 Summary and settings:** session summary with the celebration, simple history on Today, units, sounds, and haptics toggles, onboarding unit picker.
8. **M7 Demo polish:** demo seed data, Dynamic Type and dark mode pass, a scripted demo walkthrough with simulator screenshots, and a known-gaps list.

---

## Reference: Execution Details

### Decisions from the interview (2026-12-04)

| Topic | Decision |
|---|---|
| Audience | The author and a few friends |
| Session types | Strength, intervals (HIIT/EMOM), cardio |
| Recovery | Later phase |
| Video | One YouTube link per exercise, plays in-app |
| Planning | Manual weekly builder |
| Data | On-device only |
| Look | Warm and friendly: peach/coral and cream |
| Themes and a11y | Light and dark, Dynamic Type, lb/kg and mi/km toggle |
| In-session | Haptics and sounds, keep screen awake, inline video, auto rest timer |
| DS artifacts | Tokens and Flutter theme package; UX flows and DS in Claude Design as source of truth |
| DS sync | Agent drafts the brief → user builds in Claude Design → export → agent reconciles |
| Repo | Local only, `~/code/workout-thang` |
| Autonomy | Fully autonomous to demo, after the design review |
| Toolchain | User installs Xcode; agent installs the rest |

### Packages (versions to pin and verify in M0)

| Need | Package |
|---|---|
| State | `flutter_riverpod` |
| Routing | `go_router` |
| Storage | `drift`, `drift_flutter`, `sqlite3_flutter_libs` |
| YouTube | `youtube_player_iframe` |
| External links | `url_launcher` |
| Screen awake | `wakelock_plus` |
| Sounds | `audioplayers` (bundled beep assets) |
| Icons | `phosphor_flutter` |
| Haptics | Flutter SDK `HapticFeedback` (no package) |

### Data model (draft)

| Table | Key columns |
|---|---|
| `exercises` | id, name, type (strength/intervals/cardio), youtube_url, default_targets_json |
| `workouts` | id, name, notes |
| `workout_blocks` | id, workout_id, exercise_id, position, targets_json |
| `plan_days` | date (PK), workout_id nullable, is_rest |
| `sessions` | id, date, workout_id, started_at, ended_at, status, snapshot_json |
| `set_logs` | id, session_id, block_position, set_index, weight_kg, reps, duration_s, distance_m |
| `settings` | weight_unit, distance_unit, sounds_on, haptics_on |

### Repo layout (target)

```
workout-thang/
├── design/            tokens, DS doc, UX flows, Claude Design brief/export
├── packages/
│   └── thang_design/  generated theme + components + goldens
├── app/               Flutter iOS app (features/, data/, routing/)
├── tool/              check_contrast.py, token generator
└── CLAUDE.md          agent conventions (M0)
```

### Blockers and open questions

| Item | Owner | Status |
|---|---|---|
| Install Xcode (App Store, Apple ID), then `sudo xcode-select -s /Applications/Xcode.app` | User | Open, blocks M0 |
| Claude Design build and export | User | Open, does not block M0–M1 |
| Getting it onto friends' phones (TestFlight needs a paid Apple Developer account) | User | Open, after the PoC |
| Nunito tabular figures | Agent | To verify in M1 (fallback: Inter numerals) |
| Git remote | User | Deferred (local only for now) |

### Verification commands

| Check | Command |
|---|---|
| Token contrast | `python3 tool/check_contrast.py` |
| Static analysis | `flutter analyze` (M0+) |
| Unit, widget, and golden tests | `flutter test` (M1+) |
| Simulator screenshot | `xcrun simctl io booted screenshot <file>.png` (M1+) |
