# Workout Thang — Proof-of-concept build plan (Flutter, iOS first)

## Context

Workout Thang is a warm, encouraging workout tracker for its author and a few friends. Design review in Claude Design (v1, 2026-12-04) narrowed the first build to two use cases:

1. **PT recovery.** Someone in physical therapy (PT) sets up their exercise routine for the week, with YouTube videos from their PT as a reference for correct form, and tracks each session: sets done, how each exercise felt, and notes to bring to the next PT visit.
2. **Accountability buddies.** When they start a workout, the app tells their chosen buddies, inside the app, and buddies can send back a one-tap cheer that shows up mid-workout.

The goal is a demo-ready proof of concept (PoC) on the iOS Simulator, built agentically: Claude builds through to the demo on its own and stops only for blockers or decisions the user must make. The earlier v0 scope (strength, interval, and cardio runners with timers) is archived in `design/archive/` and is not part of this build.

## Technical Design

**Stack.** Flutter (Dart), iOS only for now. Two kinds of data, kept apart on purpose:

- **On the device (drift, a typed SQLite library):** the exercise plan, the week, sets, "how did that feel" answers, pain flags, and notes for the PT. This is health information, and none of it leaves the phone.
- **In Firebase (Google Cloud):** just enough to make buddies work: display names, buddy links, invites, "started a workout" alerts, and cheers. It gives sign-in and a realtime database without us writing or hosting a server.

```
┌──────────── iPhone (Alex) ────────────┐
│  Flutter app                          │
│  ├─ thang_design  (tokens → theme,    │
│  │                 components)        │
│  ├─ PT plan + logs ──▶ drift (SQLite) │   health data:
│  │                     on device only │   never uploaded
│  └─ BuddyService ─────────┐           │
└───────────────────────────┼───────────┘
                            ▼
              ┌─ Firebase (GCP) ──────────┐
              │ Auth: anonymous + name    │
              │ Firestore: buddies,       │
              │   invites, alerts, cheers │
              │ Security rules: buddies   │
              │   read only their alerts  │
              └───────────┬───────────────┘
                          ▼ realtime listener
              ┌─ iPhone (Sam, buddy) ─────┐
              │ in-app alert → cheer      │
              └───────────────────────────┘
```

**How a buddy alert travels.** Alerts are in-app only, so no push notifications and no Apple Push setup. A buddy sees the alert the next time their app is open, or right away if it already is.

```mermaid
sequenceDiagram
    participant A as Alex's app
    participant F as Firestore
    participant S as Sam's app
    A->>F: Write alert (from Alex, to [Sam, Priya], workout name only if opted in)
    F-->>A: Write accepted (rules: sender is Alex, every recipient is Alex's buddy)
    F-->>S: Listener delivers the alert (rules: Sam is a recipient)
    S->>F: Write cheer (to Alex, preset message, about this alert)
    F-->>A: Listener delivers the cheer
    A->>A: Show dismissible cheer banner above the current exercise
```

**Why these choices:**
- *Firebase over our own AWS backend:* the buddy feature is a few small collections and realtime listeners. Firebase covers sign-in, storage, and realtime delivery with no server to write or run. The trade-off is a vendor SDK, contained behind a `BuddyService` interface.
- *Anonymous sign-in plus a display name:* Sign in with Apple needs a paid Apple Developer account, and email sign-in adds screens nobody designed. The catch is that deleting the app loses the identity. That's fine for a PoC with friends, and listed as a known gap.
- *Firebase Local Emulator Suite for all development and tests:* the agent can build and test the whole buddy flow, security rules included, without a live project, and demo it with two simulators signed in as two people. The live project is only needed for real phones.
- *Generated theme over a hand-written one:* `design/tokens/tokens.json` is regenerated into Dart, so the next Claude Design change is one regenerate plus a golden-test diff.
- *Form videos open YouTube instead of embedding:* this matches the v1 screens, avoids videos that block embedding, and drops the embedded-player dependency.
- *The streak counts planned sessions in a row:* rest days in a three-day PT week don't break it (decided 2026-12-04).

**Agentic iteration loop.** Each milestone repeats this until its exit criteria pass:

```mermaid
flowchart LR
    Spec[Read UX_FLOWS, DESIGN_SYSTEM and the screen export] --> Test[Write tests first]
    Test --> Build[Implement]
    Build --> Check{flutter analyze, flutter test and rules tests green?}
    Check -- no --> Build
    Check -- yes --> Sim[Run on the Simulator and screenshot]
    Sim --> Look{Matches the dc.html screen and the flow?}
    Look -- no --> Build
    Look -- yes --> Commit[Conventional commit]
    Commit --> Next([Next milestone])
```

## Execution Steps

0. **Design review:** done. Claude Design v1 is exported to `design/`, and contrast passes in both themes.
1. **M0 Toolchain and scaffold:** the user installs Xcode. The agent installs Flutter (mise), CocoaPods, a JDK and the Firebase CLI (for the emulators); creates the app and the `thang_design` package; picks the icon set; and adds `make check` and a repo `CLAUDE.md`.
2. **M1 Design system in code:** generate Dart from the tokens (light and dark); bundle the Fraunces and Nunito fonts; build `Button`, `ProgressBar`, `SetRow`, `StreakCard` and the screen-level pieces the exports use (day strip, toggle, chip, avatar, banner, video card), each with golden tests in both themes. Screen-level pieces not in the design system get flagged for Claude Design.
3. **M2 Local data:** drift schema; week plan with training days; session and set logs; feel and pain answers; PT notes; streak calculation; a seed PT plan (heel slides, straight leg raises, mini squats).
4. **M3 Flow 1, setup:** screens 1–3 (set up your week, add exercise with the YouTube preview, your week).
5. **M4 Flow 1, tracking:** screens 4–5 (doing an exercise with the form video, sets, and feel check; pain flag; session done with streak, progress, and PT note).
6. **M5 Buddies backend:** Firestore data model and security rules, with tests on the emulator; anonymous sign-in and display name; invite codes; `BuddyService` with Firebase and fake implementations; screen A (your buddies).
7. **M6 Flow 2:** screens B–D (start with "Let my buddies know", buddy's alert with cheers, cheer banner mid-workout). Demo with two simulators on the emulator, then point at the live project.
8. **M7 Demo polish:** demo seed data for both people, Dynamic Type and dark-mode pass, a scripted walkthrough with screenshots, and a known-gaps list.

---

## Reference: Execution Details

### Decisions

| Topic | Decision | Since |
|---|---|---|
| Audience | The author and a few friends | Interview |
| Use cases | PT recovery week; accountability buddies | v1 design |
| Strength, intervals, cardio runners | Archived, not in this build | v1 design |
| Video | YouTube link per exercise, opens YouTube | v1 design (was: embedded) |
| Planning | Training-day toggles plus a PT exercise list | v1 design |
| Local data | On device (drift) | Interview |
| Buddy data | Firebase: Auth + Firestore, in-app alerts only | 2026-12-04 |
| Buddy alerts | "Started" only; workout name hidden unless opted in | 2026-12-04 |
| Streak | Planned sessions in a row | 2026-12-04 |
| Look | v1: terracotta brand, sunflower accent, sage, cocoa on cream; Fraunces and Nunito | v1 design |
| Themes and a11y | Light and dark, Dynamic Type, WCAG AA (`tool/check_contrast.py`) | Interview |
| Units | lb/kg per set row (`SetRow` `unit`), bodyweight shows reps only | v1 design |
| Source of truth | Claude Design for looks; `design/UX_FLOWS.md` for behavior | Interview |
| Repo | Local only, `~/code/workout-thang` | Interview |
| Autonomy | Fully autonomous to the demo | Interview |

### Screens → milestones

| Screen | Export | Milestone |
|---|---|---|
| 1 Set up your week | `design/ux-flows/Main.dc.html` | M3 |
| 2 Add exercise | `design/ux-flows/AddExercise.dc.html` | M3 |
| 3 Your week | `design/ux-flows/WeekPlan.dc.html` | M3 |
| 4 Doing an exercise | `design/ux-flows/DoExercise.dc.html` | M4 |
| 5 Session done | `design/ux-flows/Done.dc.html` | M4 |
| A Your buddies | `design/ux-flows/BuddySettings.dc.html` | M5 |
| B Start workout | `design/ux-flows/StartNotify.dc.html` | M6 |
| C Buddy's alert | `design/ux-flows/BuddyAlert.dc.html` | M6 |
| D Cheer received | `design/ux-flows/CheerReceived.dc.html` | M6 |

### Packages (versions pinned and checked in M0)

| Need | Package |
|---|---|
| State | `flutter_riverpod` |
| Routing | `go_router` |
| Local storage | `drift`, `drift_flutter` |
| Firebase | `firebase_core`, `firebase_auth`, `cloud_firestore` (set up with the FlutterFire CLI) |
| Open YouTube | `url_launcher` |
| Icons | To choose in M0: rounded 2px line icons per `DESIGN_SYSTEM.md` (candidate: Lucide) |
| Haptics | Flutter SDK `HapticFeedback` (set done) |
| Rules tests | `@firebase/rules-unit-testing` (Node, against the emulator) |

### Local data model (drift, draft)

| Table | Key columns |
|---|---|
| `exercises` | id, name, sets, reps, weight, unit (lb/kg/bodyweight), youtube_url, pt_notes |
| `plan` | id, training_days (weekday set), exercise order |
| `sessions` | id, date, started_at, ended_at, status, pt_note |
| `set_logs` | id, session_id, exercise_id, set_number, reps, weight, done |
| `exercise_feedback` | session_id, exercise_id, feel (easy/just_right/hard/painful), flagged_for_pt |

### Firestore model (draft)

| Collection | Fields | Read / write rule |
|---|---|---|
| `users/{uid}` | display_name, share_workout_name | Owner writes; buddies read the name |
| `invites/{code}` | from_uid, created_at, accepted_by | Creator writes; any signed-in user can accept once |
| `buddies/{pairId}` | uids [a, b], notify {uid: bool} | Only the two members |
| `alerts/{id}` | from_uid, to_uids[], workout_name?, created_at | Sender writes; only `to_uids` read |
| `cheers/{id}` | alert_id, from_uid, to_uid, preset, created_at | Buddy writes; only `to_uid` reads |

### Blockers and open questions

| Item | Owner | Status |
|---|---|---|
| Install Xcode (App Store), then `sudo xcode-select -s /Applications/Xcode.app` | User | Open, blocks M0 |
| Create the Firebase project (Google account) | User | Open, blocks real-device demo only, not M0–M6 on the emulator |
| JDK for the Firestore emulator (none installed) | Agent | M0 |
| `StreakCard` copy and `days` prop → sessions in a row | User, in Claude Design | Open, does not block |
| Screen-level pieces (day strip, toggle, chip, avatar, banner, video card) aren't design system components | User, in Claude Design | Flagged in M1 |
| Anonymous sign-in loses identity on reinstall | — | Known gap for the PoC |
| Getting it onto friends' phones (TestFlight needs a paid Apple Developer account) | User | After the PoC |

### Verification commands

| Check | Command |
|---|---|
| Token contrast | `python3 tool/check_contrast.py` |
| Static analysis | `flutter analyze` (M0+) |
| Unit, widget, and golden tests | `flutter test` (M1+) |
| Security rules tests | `firebase emulators:exec --only firestore "npm test"` (M5+) |
| Simulator screenshot | `xcrun simctl io booted screenshot <file>.png` (M1+) |
