# UPPCS Prep

A UPPCS Prelims preparation site that runs on GitHub Pages, with three sections: **Notes**, **Mock** and **PYQs**. Tests are JSON files in `tests/`, study notes are Markdown files in `notes/`, and attempts and reading progress are saved to a Google Sheet.

Site: https://greatdevd.github.io/uppcs_mock/

## What it does

- Lists every test in `tests/` automatically. A new file shows up on the site within a minute of being committed. Each test is labelled **Full Length**, **Sectional** or **Subject-wise**, and the list can be filtered by type.
- Runs a timed test in UPPCS formats: statements, assertion–reason, match the following, chronology and single-answer questions. It has a question palette, mark for review, negative marking and auto-submit when time runs out.
- Saves every attempt to a Google Sheet: one row per attempt and one row per question, with the answer chosen and the time spent on it. Every test can be retaken, and each attempt is numbered.
- Review shows the correct answer, the chosen answer and the explanation for each question of any attempt.
- The progress board shows full-length mocks out of 100, results by test type, score trend, subject and question-type accuracy, daily activity, and attempts per test.

## Notes

The **Notes** tab lists every page in `notes/`, grouped as subject › topic › subtopic. Pages can have images, tables, exam-trap and memory-trick boxes, an optional Hindi version, a link to a practice test, and Mark as read / Revise later buttons (saved per person). See [NOTES_FORMAT.md](NOTES_FORMAT.md).

## One-time setup

1. **Turn on GitHub Pages:** go to Settings → Pages, choose "Deploy from a branch", branch `main`, folder `/ (root)`, then Save.
2. **Connect the Google Sheet:** follow [SHEETS_SETUP.md](SHEETS_SETUP.md) and put the web app URL in `config.json`.

No login or token is needed on the device used to take tests.

## People

When the site opens, it asks who is taking tests (names come from `users` in `config.json`). Each person sees only their own attempts, reviews and progress; the device remembers the choice, and the name at the top right switches it.

## Adding a test

Use [PROMPT_TEMPLATE.md](PROMPT_TEMPLATE.md) to have any AI turn a set of questions into a test file. Add the JSON file to `tests/`, named like `2026-12-19_polity-01.json`. The full format is in [FORMAT.md](FORMAT.md), and `tests/2026-12-18_demo-test.json` is a complete example.

## Files

| Path | Contents |
|---|---|
| `index.html` | The whole site |
| `tests/` | Test files: questions, answers and explanations |
| `notes/` | Study notes and their images |
| `config.json` | Google Sheet web app URL |
| `google-apps-script/Code.gs` | Script to paste into the Google Sheet |

The repository is public, so anyone who opens a test file can see its answers.
