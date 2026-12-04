# Workout Thang — UX Flows (v1)

**Source of truth:** the Workout Thang UX Flows canvas in Claude Design. This file describes the *behavior* the screens show. The screens themselves are exported to [`ux-flows/`](ux-flows/), one `.dc.html` file per screen, built with the components in [`DESIGN_SYSTEM.md`](DESIGN_SYSTEM.md). The previous draft (strength, intervals and cardio runner, with a four-tab shell) is kept at [`archive/UX_FLOWS-v0.md`](archive/UX_FLOWS-v0.md).

Two use cases are in scope:

1. **PT recovery:** "I'm in physical therapy recovery and I want to set up and track my exercise routine for the week, with YouTube example videos as a reference for correct form."
2. **Accountability buddies:** "When I'm doing my workouts, I want a notification (within the app) to go out to my accountability buddies to let them know I'm working out."

## Flow 1 — PT recovery: set up and track the week

```mermaid
flowchart TD
    Setup[1. Set up your week<br/>pick days, see PT plan] -->|Add an exercise| Add[2. Add exercise<br/>sets, reps, YouTube link, PT notes]
    Add -->|Add to my week| Setup
    Setup -->|Save my week| Week[3. Your week<br/>day strip, sessions done, today's list]
    Week -->|Start today's session| Do[4. Doing an exercise<br/>form video, sets, how did it feel]
    Do -->|Pause| Week
    Do --> Feel{How did that feel?}
    Feel -- Easy / Just right / Hard --> Next[Next exercise]
    Feel -- Painful --> Flag[Stop this exercise,<br/>flag it for the PT]
    Flag --> Next
    Next --> Done[5. Session done<br/>streak, progress, note for PT]
    Done -->|Back to my week| Week
```

| # | Screen | File | What it does |
|---|---|---|---|
| 1 | Set up your week | `Main.dc.html` | Toggle training days (Mon/Wed/Fri by default) and list the exercises from the PT plan, each marked when it has a form video. |
| 2 | Add exercise | `AddExercise.dc.html` | Name, sets, reps, a YouTube link with a preview card, and optional notes from the PT. |
| 3 | Your week | `WeekPlan.dc.html` | Seven-day strip (done, today, planned, rest), a "Sessions this week" progress bar, and today's exercises with a Start button. Also links to buddy settings. |
| 4 | Doing an exercise | `DoExercise.dc.html` | A form-video card that opens YouTube, the PT's cue, one `SetRow` per set, and a "How did that feel?" check. |
| 5 | Session done | `Done.dc.html` | Streak card, weekly progress, a session summary, and a note to save for the next PT visit. |

Rules:
- Form videos open YouTube (in the app or the player) instead of embedding. The link is whichever video the PT shared.
- Answering "Painful" suggests stopping that exercise and flags it so the person can raise it with their PT. The app never gives medical advice.
- Bodyweight exercises log reps only (`SetRow` with no weight).
- Notes for the PT are saved with the session they were written in.

## Flow 2 — Accountability buddies

```mermaid
sequenceDiagram
    actor Alex as Alex (working out)
    participant App as Workout Thang
    actor Sam as Sam (buddy)
    Alex->>App: Choose buddies, workout name hidden by default (A)
    Alex->>App: Start workout, "Let my buddies know" on (B)
    App-->>Alex: "Sam and Priya know you are working out"
    App->>Sam: In-app alert: "Alex just started a workout" (C)
    Sam->>App: Send a cheer ("You got this")
    App-->>Alex: Cheer banner during the workout (D)
    Alex->>App: Dismiss banner, keep logging sets
```

| # | Screen | File | What it does |
|---|---|---|---|
| A | Your buddies | `BuddySettings.dc.html` | Turn notifications on or off per buddy, invite a buddy, and choose whether the alert includes the workout name. A live preview shows exactly what buddies will see. |
| B | Start workout | `StartNotify.dc.html` | Shows who will be notified. A "Let my buddies know" checkbox skips it for this workout only. After starting, a confirmation says who got the heads-up. |
| C | Buddy's alert | `BuddyAlert.dc.html` | On the buddy's phone: an in-app alert with three one-tap cheers, then a "Sent" confirmation, plus a buddy activity list. |
| D | Cheer received | `CheerReceived.dc.html` | During the workout, the cheer appears as a dismissible banner above the current exercise. |

Rules:
- Notifications are in-app only, not push or SMS.
- By default buddies see that a workout started, not which one. Sharing the workout name ("Knee rehab · Day 3") is an opt-in, because PT details are health information.
- Skipping the notification for one workout does not change the buddy settings.
- Cheers are short preset messages. There is no free-text chat in this scope.

## Open questions

- Should a buddy also get a "finished" alert, or only "started"? **Decided (2026-12-04):** "started" only.
- How should the streak count rest days in a PT plan (three sessions a week)? The screens show a day streak, which may read oddly when rest days are planned. **Decided (2026-12-04):** the streak counts planned sessions in a row. Planned rest days don't break it; skipping a planned session does. The `StreakCard` copy and its `days` prop need a matching change in Claude Design ("6 sessions in a row").
