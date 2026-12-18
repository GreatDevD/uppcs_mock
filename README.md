# UPPCS Mock Tests

A mock test site for UPPCS Prelims that runs on GitHub Pages. Tests are JSON files in `tests/`; every attempt is saved back into this repository.

Site: https://greatdevd.github.io/uppcs_mock/

## What it does

- Lists every test in `tests/` automatically. A new file shows up on the site within a minute of being committed.
- Runs a timed test in UPPCS formats: statements, assertion–reason, match the following, chronology and single-answer questions. It has a question palette, mark for review, negative marking and auto-submit when time runs out.
- Saves each attempt to `attempts/<test id>/` and adds a line to `progress/summary.json`, including every response and the time spent on each question.
- Review shows the correct answer, the chosen answer and the explanation for each question of any attempt.
- The progress board shows full mocks out of 100, score trend, subject and question-type accuracy, daily activity, and attempts per test.

## One-time setup

1. **Turn on GitHub Pages:** go to Settings → Pages, choose Source "Deploy from a branch", branch `main`, folder `/ (root)`, then Save.
2. **Create an access token** so the site can save attempts. On GitHub, go to Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token.
   - Repository access: Only select repositories → `uppcs_mock`
   - Repository permissions → Contents: Read and write
3. **Add the token on each device:** open the site on every device used to take tests, go to **Settings** and paste the token. It is stored only in that browser.

## Adding a test

Add a JSON file to `tests/`, named like `2026-12-19_polity-01.json`. The full format is in [FORMAT.md](FORMAT.md), and `tests/2026-12-18_demo-test.json` is a complete example.

## Folders

| Folder | Contents |
|---|---|
| `tests/` | Test files (questions, answers, explanations) |
| `attempts/` | One file per attempt (written by the site) |
| `progress/summary.json` | Summary of all attempts (written by the site) |

The repository is public, so anyone who opens a test file can see its answers.
