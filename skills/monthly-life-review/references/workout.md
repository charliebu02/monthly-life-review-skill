# Workout & Body Measurement Analysis Methodology (健身月度分析方法)

## 1. Data Structure & Known Quirks

- Typical inputs:
  - Set-level workout log CSV (`title`, `start_time`, `end_time`, `exercise_title`, `set_index`, `set_type`, `weight_kg`, `reps`, `distance_km`, `duration_seconds`, `rpe`). Multiple sets sharing the same `start_time` belong to one session.
  - Body measurement CSV (weight, body fat %, circumferences).
- **Mandatory data hygiene before computing stats**:
  1. **Deduplicate identical sets**: Remove exact duplicate rows (same session, exercise, set, weight, reps) before counting total sets or volume.
  2. **Group by exercise, not session `title`**: Session titles (e.g., "Morning workout", "Upper", "Walk") are often inconsistent; classify muscle groups and training splits by `exercise_title`.
  3. **Handle mixed kg/lbs conversions**: Be alert to decimal weights like `6.8`, `9.07`, `11.34` kg (which are 15 / 20 / 25 lbs conversions) or single-dumbbell vs. combined-pair logging. Do not connect mixed-unit entries into a naive strength progression curve without noting the unit shift.
  4. **Trailing empty fields & sparse optional columns**: Handle CSV rows where trailing columns exceed the header or where `rpe` / `notes` / `superset_id` are empty—do not treat empty optional fields as a "new finding."

## 2. Core Analytical Dimensions

1. **Consistency & Frequency**: Total sessions, sessions per week, longest gap between sessions, and comparison against prior months.
2. **Volume & Muscle-Group Balance**: Working sets per muscle group / movement pattern (horizontal push, vertical push, horizontal pull, vertical pull, quad-dominant, hinge/hamstring, core, cardio).
3. **Progression & Intensity**: Track load × reps trends on key compound and isolation movements, noting RPE / proximity to failure when recorded. Flag signs of plateaus or excessive RPE 9.5–10 junk volume.
4. **Body Measurements (with humility)**: If measurements are sparse, explicitly state the sample-size limitation. Never infer muscle gain or fat loss from isolated scale-weight fluctuations alone.

## 3. Safety, Injury & Equipment Constraints

- Always check `user-profile.md` for:
  - **Injury history or joint sensitivities** (e.g., lower back, shoulders, knees): Never recommend movements that conflict with stated constraints. Prioritize joint-friendly alternatives with controllable loading.
  - **Gym equipment availability**: Tailor exercise substitutions to the equipment the user actually has access to (e.g., cable/band alternatives when a specific machine is unavailable).
- **Medical boundary**: If logs or notes mention radiating pain, numbness, weakness, or progressively worsening pain, advise professional medical/physio evaluation rather than programming through it.

## 4. Actionable Advice Scope

- Give concrete, low-friction programming adjustments (e.g., double progression targets, rep ranges, RPE caps, swapping a fatiguing variation for a stable alternative).
- Keep the plan realistic to the user's actual weekly session frequency rather than prescribing an idealized 6-day split.
