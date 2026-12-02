# Finance Analysis Methodology (财务月度分析方法)

## 1. Data Integrity & Snapshot Verification

- **Always recompute from the latest export**: Do not reuse historical totals blindly. Export snapshots often contain newly backfilled entries for earlier dates.
- **ID-based reconciliation**: When a previous export exists, compare record `ID`s to verify:
  - Whether any historical records were deleted or modified.
  - Whether any new records were backfilled into prior months.
- **Expense-only vs. Cashflow mode**:
  - Default (or when configured in `user-profile.md` as *expense-only*): Analyze `Expense` rows strictly. Exclude `Income` and inter-account `Transfer` rows from totals, daily averages, and category shares. Do not compute savings rate, surplus ratio, or income coverage unless the user explicitly enables cashflow mode.

## 2. Three-Lens Accounting (三套口径并行)

Never judge a month by its raw total alone. Always report spending through three lenses:

1. **Monthly Total (当月总支出)**: All `Expense` records in the target month, including major one-off events.
2. **Daily Baseline (日常支出基线)**: Exclude project-based or one-off lumpy items (e.g., moving/relocation, travel, major gifts/relationship milestones, medical emergencies). Report both the baseline total and the daily average (using full calendar days, while noting active spending days).
3. **Cross-Month Projects (跨月事件合并)**: When a single event (such as a multi-day trip or relocation) spans a month boundary, aggregate all related records across months into a single project cost so the calendar boundary does not distort monthly comparisons.

## 3. Granular Meal Breakdown (三餐拆分口径)

Do **not** lump all food/meal spending together as "dining out" ("外食"). Split the `Meals` / `三餐` category into three distinct buckets using the user's configured subcategory/merchant mapping (from `user-profile.md`):

- **Groceries (买菜 / 生鲜采购)**: Supermarket and fresh-produce purchases.
- **Delivery (外卖)**: Food delivery platforms and designated fast-food delivery merchants.
- **Restaurants / Other (餐厅 / 其它)**: Dine-in restaurants, cafeterias, and uncategorized meal entries.

Report **total amount, transaction count, and average ticket size** for each bucket. When a large social dinner or celebration skews the restaurant bucket, call it out separately so routine daily meal costs remain visible.

## 4. Apples-to-Apples Month-over-Month Comparison

- Prioritize comparing:
  1. Monthly total vs. Daily baseline & daily average.
  2. Meal breakdown (Groceries / Delivery / Restaurants) and order frequency vs. basket size (e.g., bulk grocery restocking vs. frequent small orders).
  3. Recurring discretionary habits (e.g., coffee/snacks) reported factually.
  4. Fixed costs (housing, utilities, telecom, subscriptions) and notable outliers.
- **Explicitly flag coverage & fixed-cost gaps**: If a month has fewer recorded days or is missing recurring fixed costs (e.g., rent paid quarterly, utilities not billed this month), state this clearly—never misinterpret missing fixed costs as a "spending drop."
- **Cash-basis utilities**: Treat utility payments (water, electricity, gas) as actual expenditure in the month paid; do not question whether they are "prepayments" or advise switching to accrual/bill-based accounting.

## 5. Anti-Nagging Rules (Default Negative Constraints)

Unless the user explicitly requests otherwise in `user-profile.md`, do **not**:

- Run day-of-week or weekday-vs-weekend spending analyses (usually low-signal noise).
- Criticize or lecture the user about logging habits (no "log at a fixed time," "daily check-in," or "reconcile every Sunday"). Simply note blank days as coverage scope.
- Impose arbitrary hard caps on small recurring pleasures (e.g., no monthly coffee limit, no "bring your own tumbler / buy coupons" suggestions).
- Suggest tracking income or calculating savings rates when the user operates in expense-only mode.

## 6. Actionable Advice Scope

Keep recommendations strictly focused on **spending structure**:
- Separating one-off events/projects from routine baseline.
- Completing or clarifying the fixed-cost baseline (rent, utilities, recurring bills).
- Resolving ambiguous category/merchant mappings so cross-month trends stay clean.
- Highlighting structural trade-offs (e.g., bulk grocery shopping vs. quick casual meals) without moralizing.
