# Notes for Claude

This repository is a static UPPCS Prelims mock test site served by GitHub Pages from `main`.

- `index.html` is the entire app (plain HTML/CSS/JS, no build step). The UI language is English.
- Tests are JSON files in `tests/`, named `YYYY-MM-DD_short-name.json`. The format is defined in `FORMAT.md`. Follow it exactly: every question needs a unique `no`, one of the five `type` values, one of the listed `subject` keys, exactly 4 `options` (optional for `assertion_reason`), and `answer` as "A"–"D".
- Questions should match the UPPCS pattern: mostly statements, assertion–reason, match the following and chronology, with plausible distractors and a short explanation for each.
- Validate every new test file (JSON parses, field rules above) before committing.
- `attempts/` and `progress/summary.json` are written by the site. Never edit, rewrite or delete them unless the owner asks.
- Never commit tokens or credentials.
