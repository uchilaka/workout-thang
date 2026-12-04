# Workout Thang

A warm, friendly iOS app (Flutter) for planning a week of workouts ahead and running each day's session: strength, intervals, and cardio, with a YouTube demo per exercise.

**Status:** design system draft v0. Awaiting design review and the Claude Design build. No app code yet.

## Design system

| File | What it owns |
|---|---|
| [`design/tokens/tokens.json`](design/tokens/tokens.json) | Token values (DTCG). Reconciled from the Claude Design export |
| [`design/DESIGN_SYSTEM.md`](design/DESIGN_SYSTEM.md) | Principles, token roles, type scale, component inventory |
| [`design/UX_FLOWS.md`](design/UX_FLOWS.md) | Behavior contract: navigation, planning, session runner |
| [`design/CLAUDE_DESIGN_BRIEF.md`](design/CLAUDE_DESIGN_BRIEF.md) | Prompt for Claude Design, plus the export reconciliation checklist |
| [`design/CHANGELOG.md`](design/CHANGELOG.md) | What changed in the design system and why |

Check token contrast (WCAG AA, light and dark):

```bash
python3 tool/check_contrast.py
```

## Plan

The build plan lives outside the repo at `~/project-plans/workout-thang/poc-build-plan.md`.
