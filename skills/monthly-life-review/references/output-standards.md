# Output, File & Privacy Standards (通用输出与隐私规范)

Apply these standards across **all four domains** and **monthly syntheses**.

## 1. Read-Only Vault & File Safety

- **Never write to raw note vaults** (e.g., Obsidian): Do not create `AGENTS.md`, reports, temp files, or configs inside the user's diary/notes vault.
- **Chat-first delivery**: Deliver analysis directly in the conversation by default. Only save `.md` files when the user explicitly asks, and only into their designated log/archive directories.
- **Clean monthly naming**: When saving full monthly reports, name them `YYYY-MM.md` (zero-padded month, no domain suffix—each domain lives in its own folder, e.g., `Financelog/2026-10.md`).

## 2. Formatting & Highlighting

- **No `==...==` highlight syntax in outputs**: State key numbers and conclusions cleanly in plain prose or standard Markdown bold/tables.
- **Reading historical highlights**: When reading the user's *archived* past reports, any existing `==...==` highlights represent conclusions the user manually endorsed—prioritize them as confirmed context, while still reading unhighlighted sections.
- **Language**: Respond in the user's preferred language (default: Chinese if prompted in Chinese, English if prompted in English).
- **No grammar/language policing**: If the user writes bilingual notes or English goals/entries, do not proofread, redline, or list grammar mistakes.

## 3. Honesty & Evidence Rules

- **State data boundaries**: Always declare the exact date range, record count, active days, and any missing fixed costs or incomplete exports up front.
- **Never fabricate or extrapolate**: If a month has 4 days without expense logs, report "26 of 30 days had expense records"—do not claim "zero spending on those 4 days."
- **Respect prior user overrides**: If the user has rejected an analytical angle in `user-profile.md` or past reviews, never re-introduce it under generic best-practice pretexts.
