# Personal Monthly Review Profile (Template)

> Copy this file to `user-profile.md` (already gitignored) and customize it with your own paths, category mappings, and boundaries. Never commit your filled-in profile to a public repository.

## 1. Local Data Paths (All Read-Only)

- **Diary Vault (Read-Only)**: `/path/to/your/ObsidianVault/Diary`
- **Finance Exports**: `/path/to/your/Financelog`
- **Time Logs**: `/path/to/your/Timelog`
- **Workout & Body Logs**: `/path/to/your/Workoutlog`
- **Archived Monthly Reports**: `/path/to/your/Reviews` (files named `YYYY-MM.md`)

## 2. Finance Configuration

- **Mode**: `expense-only` *(options: `expense-only` | `full-cashflow`)*
- **Currency**: `CNY` *(or `USD`, `EUR`, etc.)*
- **Lumpy / One-Off Event Categories** *(excluded from Daily Baseline)*:
  - `Housing / Relocation` (`住房` / `搬家`)
  - `Travel` (`旅行`)
  - `Major Gifts / Milestones` (`大额礼赠`)
- **Meal Sub-Category Mapping** *(splits `Meals` / `三餐` into 3 buckets)*:
  - **Groceries (买菜)**: `["Supermarket A", "Fresh Market B"]`
  - **Delivery (外卖)**: `["Delivery Platform", "Fast Food Chain A", "Fast Food Chain B"]`
  - **Restaurants / Other (餐厅/其它)**: All remaining `Meals` entries
- **Excluded Advice (Do Not Suggest)**:
  - No day-of-week / weekday-vs-weekend spending analysis
  - No coffee/tea budget caps or "bring your own tumbler" advice
  - No nagging about logging frequency or fixed reconciliation days
  - No income-tracking or savings-rate advice *(when in `expense-only` mode)*

## 3. Time Log Configuration

- **Tracked Categories**: `sleep`, `decompression`, `other`, `work_or_living`, `relationship`, `study`, `workout`
- **Intent-Based Rules**:
  - `other` = necessary errands (commuting, groceries, chores) — do not treat as waste.
  - `relationship` = categorized by *who* the time is for, not the surface task.
  - `decompression` = intentionally un-tagged rest — do not suggest sub-categories.

## 4. Workout & Health Constraints

- **Injury / Joint Sensitivities**: *(e.g., "Mild lower-back sensitivity — avoid heavy conventional barbell deadlifts; prefer hip-hinge variations with controllable load.")*
- **Gym Equipment Notes**: *(e.g., "Home gym with adjustable dumbbells up to 24 kg + pull-up bar + resistance bands; no leg-curl machine.")*
- **Current Progression Focus**: *(e.g., "Double progression on incline press: reach 3×10 at RPE ≤ 8.5 before increasing load.")*

## 5. Diary & Output Preferences

- **Language**: `zh-CN` *(or `en`)*
- **Highlight Syntax**: Never use `==...==` in generated outputs.
- **Language Policing**: Do not correct grammar/spelling in bilingual entries.
- **Delivery**: Chat-only by default; save to `YYYY-MM.md` only when explicitly asked.
