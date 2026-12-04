# Workout Thang — UX Flows (draft v0)

These flows are the proof-of-concept scope. Claude Design is the source of truth for screens; this file is the source of truth for *behavior*, and the screens should match it. Scope: strength, intervals, and cardio sessions; a manual weekly planner; on-device data; one YouTube demo per exercise. Recovery sessions are a later phase.

## 1. Navigation map

Four tabs. The session runner is full-screen and sits above the tabs, so a workout in progress is never one mis-tap from being lost.

```mermaid
flowchart TD
    Launch([App launch]) --> First{First launch?}
    First -- yes --> Units[Pick units: lb/kg, mi/km]
    Units --> Today
    First -- no --> Today

    subgraph Tabs
        Today[Today]
        Week[Week planner]
        Library[Library: workouts and exercises]
        Settings[Settings]
    end

    Today -- Start workout --> Runner[[Session runner, full-screen]]
    Week -- Tap day --> DayDetail[Day detail]
    DayDetail -- Assign workout --> Picker[Workout picker]
    Library -- New or edit workout --> Builder[Workout builder]
    Builder -- Add exercise --> ExercisePicker[Exercise picker]
    ExercisePicker -- New exercise --> ExerciseEditor[Exercise editor, with YouTube link]
    Runner -- Finish --> Summary[Session summary]
    Summary --> Today
```

## 2. Plan the week ahead

The planner always shows the next seven days, starting today. "Copy last week" makes a repeated routine a single tap.

```mermaid
flowchart TD
    A[Open Week tab] --> B{Week already planned?}
    B -- no --> C[Empty state: Plan your week]
    C --> D{How?}
    D -- Copy last week --> E[Duplicate last week's assignments]
    D -- Start fresh --> F[Seven empty days]
    B -- yes --> G[Week strip with assigned workouts]
    E --> G
    F --> G
    G --> H[Tap a day]
    H --> I{Choose}
    I -- Assign workout --> J[Pick from library or create new]
    I -- Mark rest day --> K[Day shows rest]
    I -- Clear --> F2[Day is unplanned]
    J --> G
    K --> G
    F2 --> G
```

Rules:
- A day holds zero or one workout, or is marked as rest. More than one workout a day is out of scope.
- Editing a workout template changes future planned days, never sessions already completed: each completed session keeps a copy of what was performed.

## 3. Build a workout

A workout is an ordered list of blocks. Each block is one exercise with targets that depend on its type.

| Block type | Targets the user sets | What the runner does |
|---|---|---|
| Strength | sets, reps, weight, rest seconds | Logs each set, then starts the rest timer automatically |
| Intervals | rounds, work seconds, rest seconds | Runs the phases with countdown cues |
| Cardio | target duration and/or distance | Counts elapsed time; distance is entered at the end |

Each exercise may carry one YouTube link, which plays inline from the exercise row and in the runner.

## 4. Run today's session

```mermaid
stateDiagram-v2
    [*] --> Ready
    Ready --> Block: Start (screen kept awake)
    state Block {
        [*] --> Choose
        Choose --> StrengthSet: strength
        Choose --> IntervalWork: intervals
        Choose --> CardioRunning: cardio

        StrengthSet --> Resting: Log set (haptic)
        Resting --> StrengthSet: Rest ends or Skip
        Resting --> BlockDone: Last set logged

        IntervalWork --> IntervalRest: Work ends (beep and haptic)
        IntervalRest --> IntervalWork: Next round
        IntervalRest --> BlockDone: Last round

        CardioRunning --> CardioEntry: Stop
        CardioEntry --> BlockDone: Enter distance
    }
    Block --> Block: Next block
    Block --> Paused: Pause
    Paused --> Block: Resume
    Block --> Summary: Last block done
    Paused --> Summary: End early (confirm)
    Summary --> [*]: Save (celebration)
```

Runner rules:
- Timers keep correct time across app backgrounding and screen lock: each timer stores its end time rather than counting ticks.
- Countdown cues: a beep and a light haptic at 3, 2, and 1 seconds, then a heavy haptic when the phase changes.
- The demo video opens in a sheet over the runner, and pauses the timer only when the user chooses to.
- Ending a session early keeps whatever was logged.

## 5. Settings (PoC)

- Units: weight in lb or kg, distance in mi or km. Values are stored in metric and converted for display.
- Sounds on/off and haptics on/off.
- Theme follows the iOS system setting (light or dark).
