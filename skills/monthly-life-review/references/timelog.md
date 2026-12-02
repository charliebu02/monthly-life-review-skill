# Time Log Analysis Methodology (时间记录月度分析方法)

## 1. Data Structure & Parsing Rules

- Typical input: Continuous 24-hour time-block CSV exports (e.g., `Start`, `Duration` in minutes, `Event Type`, optional `Event Object`, `Comment`, `Tag`, `Status`).
- **Cross-midnight splitting**: When computing daily totals or day-by-day distributions, split any block that crosses `00:00` proportionally by exact minutes into its respective calendar dates.
- **Snapshot verification**: Confirm total minutes per day (~1,440 min) and note any genuine unlogged gaps neutrally.

## 2. "By Design" Lightweight Logging Contracts

Lightweight time tracking only survives long-term if logging friction stays near zero. Treat the following patterns as **intentional design choices**, never as data flaws:

1. **Empty `Event Object` is normal**: An empty object simply means the activity is self-explanatory from its `Event Type`. Never complain that "X% of records have empty objects" or suggest filling them in.
2. **Empty `Tag` / `Unclassified` hierarchy is intentional**: Do not suggest building a deeper taxonomy or adding tags.
3. **Low daily entry count ≠ incomplete logging**: Fewer entries on a given day usually mean large, uninterrupted time blocks spent on a single activity. Never label this "logging collapse" or "loss of structure."
4. **Necessary errands (`other` / chores) are not "time waste"**: Commuting, grocery runs, housework, and errands belong here. Never call this category a "black hole" or advise eliminating it.
5. **Intent-based categorization**: Some categories (such as `relationship` or `family`) are classified by *who the time is for*, not the surface activity (e.g., helping a partner with errands or job prep counts under `relationship`). Do not flag these as misclassified.
6. **Unstructured rest (`decompression` / leisure)**: Keeping rest free of sub-tags or trigger labels is intentional to avoid turning rest into homework. Do not suggest sub-categorizing decompression.

## 3. Core Analytical Focus

Shift attention away from field completeness and toward **structure, rhythm, and trade-offs**:

- **Category structure**: Monthly total hours and daily averages across all active categories, compared against the prior 1–2 months.
- **Time-of-day distribution & circadian drift**: Wake/sleep window shifts, late-night creep, and where key activities (deep work, study, workouts, decompression) actually land in the day.
- **Trade-offs & cannibalization**: Which categories expanded at the expense of others (e.g., decompression expanding when study or workout drops).
- **Multi-day streaks & behavioral regimes**: Identify multi-day clusters (e.g., travel weeks, recovery slumps, high-focus stretches) rather than over-indexing on single outlier days.

## 4. Actionable Advice Scope

- Recommendations must target **time allocation trade-offs and schedule design** (e.g., protecting one intentional block per day, anchoring wake-up/evening wind-down, reducing friction to start a priority activity).
- **Never** recommend changes to the logging method itself.
