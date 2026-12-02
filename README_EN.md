# Monthly Life Review Skill

> **A local-first, anti-nagging AI Agent Skill for monthly personal reviews across Finance, Time, Workout, and Diary.**
> Built from months of real-world monthly retrospectives—designed to make your AI an honest, evidence-driven review partner instead of a generic life coach.

[中文文档](./README.md) | [English](./README_EN.md) | [Fictionalized Sample Report (CN)](./examples/2026-10-sample-report.md)

---

## Why This Skill Exists

When you hand your personal ledgers, time logs, workout exports, and diary entries to a generic AI prompt, the same frustrations always appear:

- **Finance**: It panics over one-off trips or moving costs, lumps groceries and food delivery into "dining out," and lectures you to cap your coffee budget.
- **Time**: It criticizes your lightweight logging habits ("77% empty tags!"), instead of analyzing how your actual hours shifted.
- **Workout**: It misreads duplicate sets, mixed kg/lbs weights, and inconsistent session titles—and ignores your joint sensitivities or gym equipment limits.
- **Diary**: It turns a "read every entry carefully" request into a tedious day-by-day recap padded with toxic positivity.

**`monthly-life-review`** encodes hard-won negative constraints, exact accounting definitions, and a diary-led synthesis structure into a portable Agent Skill compatible with **Antigravity, Claude Code, Cursor, Codex**, and other `SKILL.md`-compatible agents.

---

## Core Design Principles

1. **Anti-Nagging ("By Design" Contracts)**: Respects lightweight logging. Empty tags, unlogged blank days, and unstructured rest (`decompression`) are treated as intentional—never lectured about.
2. **Three-Lens Financial Accounting**: Always separates **Monthly Total**, **Daily Baseline** (excluding lumpy events like relocation/travel/major gifts), and **Cross-Month Projects**; splits meals cleanly into **Groceries / Delivery / Restaurants**.
3. **Recompute from Latest Snapshots**: Includes zero-dependency Python stdlib scripts to verify ledger `ID` continuity (catching backfilled entries) and split cross-midnight time blocks accurately.
4. **Diary as Protagonist, Data as Mirror**: In the full monthly synthesis, the **Diary** drives the narrative; Finance, Time, and Workout data cross-check frequencies and blind spots without hijacking the review.
5. **Read-Only Vault & Local Privacy**: Never writes files into your Obsidian vault or raw data folders. Personal paths, merchant mappings, and injury constraints stay in a gitignored local `user-profile.md`.

---

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/charliebu02/monthly-life-review-skill.git

# 2. Install into your agent's skills directory
# Antigravity (global):
cp -r monthly-life-review-skill/skills/monthly-life-review ~/.gemini/config/skills/

# Project-local (Antigravity / Claude Code / Cursor / Codex):
mkdir -p .agents/skills
cp -r monthly-life-review-skill/skills/monthly-life-review .agents/skills/

# 3. Create your local profile (gitignored)
cp skills/monthly-life-review/templates/user-profile.example.md user-profile.md
```

### Example Prompts
- **Finance**: *"Use `monthly-life-review` to verify my latest ledger export and analyze my October spending structure compared to September."*
- **Time**: *"Analyze my October time-log CSV against September, focusing on sleep drift and category trade-offs."*
- **Workout**: *"Review my October workout and measurement CSVs with my injury and equipment constraints in mind."*
- **Full Synthesis**: *"Read all my October diary entries carefully and produce a full monthly review using my October finance, time, and workout findings as cross-references."*

---

## Zero-Dependency Helper Scripts

Pure Python 3 standard library (no `pandas` or `openpyxl` required):

```bash
python3 skills/monthly-life-review/scripts/verify_ledger.py --file latest.xlsx --prev prev.xlsx --month 2026-10
python3 skills/monthly-life-review/scripts/parse_timelog.py --file export.csv --month 2026-10
```

## License

[MIT](./LICENSE)
