---
name: monthly-life-review
description: >-
  Run a local-first, privacy-preserving monthly personal review across four
  pillars: Finance, Time, Workout, and Diary. Supports single-domain deep dives
  as well as a cross-domain monthly synthesis led by the diary. Use when the
  user asks to analyze monthly expenses, time logs, workout/body data, or diary
  entries, or asks for a monthly review/retrospective.
---

# Monthly Life Review (个人月度四维复盘)

A structured, anti-nagging workflow for analyzing **Finance**, **Time**, **Workout**, and **Diary** logs locally, culminating in a diary-led monthly synthesis.

## Core Principles

1. **Read-Only Raw Data**: Never create, edit, or delete files inside the user's raw data directories (especially note vaults like Obsidian). Deliver analysis in chat by default; only write files when explicitly requested and only to designated output/log folders.
2. **Respect Lightweight Logging ("By Design" Contracts)**: Never criticize the user for minimal tagging, empty optional fields, or skipped logging days. Analyze what is recorded; note coverage gaps neutrally without lecturing about logging habits.
3. **Rule Priority**:
   1. Explicit instructions in the current prompt.
   2. User's personal profile / local rules (`user-profile.md` or project `AGENTS.md`).
   3. Domain references in this skill (`references/*.md`).
   4. General analytical conventions.
4. **Evidence Over Flattery**: Distinguish clearly between *facts*, *subjective feelings*, *inferences*, and *actionable suggestions*. Avoid empty encouragement, generic life-coach clichés, or pathologizing transient emotions.

## Supported Modes

Determine which mode the user needs, then load **only** the corresponding reference file(s):

| User Request | Mode | Reference to Read |
|---|---|---|
| Monthly expenses / ledger analysis | **Finance** | [references/finance.md](./references/finance.md) |
| Monthly time usage / schedule review | **Time** | [references/timelog.md](./references/timelog.md) |
| Monthly training / body measurements | **Workout** | [references/workout.md](./references/workout.md) |
| Monthly diary review or full 4-pillar synthesis | **Diary & Synthesis** | [references/diary-synthesis.md](./references/diary-synthesis.md) |
| Formatting, naming, and tone rules (always apply) | **Output Standards** | [references/output-standards.md](./references/output-standards.md) |

## Workflow

### Step 1: Load User Profile & Scope
- Check if the user has a local `user-profile.md` (see [templates/user-profile.example.md](./templates/user-profile.example.md)) or project-level `AGENTS.md` defining their data paths, custom categories, excluded advice, and personal constraints (e.g., injuries, expense-only mode).
- Identify the target month (`YYYY-MM`) and comparison baseline (typically the prior 1–2 months' archived reports, named `YYYY-MM.md`).

### Step 2: Inspect & Recompute from Latest Raw Exports
- Always recompute metrics from the **latest** full export rather than blindly trusting prior summaries (new exports may contain backfilled records).
- Where helpful, use the zero-dependency helper scripts:
  - Ledger verification & breakdown: [scripts/verify_ledger.py](./scripts/verify_ledger.py)
  - Time log midnight-splitting & summary: [scripts/parse_timelog.py](./scripts/parse_timelog.py)
- For qualitative data (Diary), if the user requests a thorough/line-by-line review ("逐篇逐句"), read **every single entry** in full (including merged or backfilled dates), then synthesize **by theme** rather than producing a day-by-day log.

### Step 3: Execute Domain Analysis or Cross-Domain Synthesis
- **Single-Domain Mode**: Follow the exact definitions, edge-case handling, and negative constraints in the relevant `references/<domain>.md`.
- **Full Monthly Synthesis Mode**:
  - Keep the **Diary** as the narrative protagonist.
  - Use Finance, Time, and Workout data strictly as cross-references to verify frequency, magnitude, or blind spots—do not turn the diary review into four separate technical reports.
  - Follow the **"Free-form first → Framework second → Open-ended gap-fill → Concise Summary"** structure defined in [references/diary-synthesis.md](./references/diary-synthesis.md) and [templates/monthly-review-template.md](./templates/monthly-review-template.md).

### Step 4: Output Quality Check
Before responding, verify against [references/output-standards.md](./references/output-standards.md):
- Zero violations of the user's excluded-advice list (no unsolicited caps, no nagging about logging habits, no language/grammar nitpicking).
- No highlight syntax (`==...==`) in generated output.
- Coverage gaps or missing fixed costs are stated explicitly when comparing months.
- Raw data directories remain untouched.
