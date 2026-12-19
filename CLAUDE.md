# Notes for Claude

This repository is a static UPPCS Prelims mock test site served by GitHub Pages from `main`.

- `index.html` is the entire app (plain HTML/CSS/JS, no build step). The UI language is English.
- Tests are JSON files in `tests/`, named `YYYY-MM-DD_short-name.json`. The format is defined in `FORMAT.md`. Follow it exactly: every question needs a unique `no`, one of the five `type` values, one of the listed `subject` keys, exactly 4 `options` (optional for `assertion_reason`), and `answer` as "A"–"D".
- Every test sets `kind` to `full` (Full Length, 150 questions), `sectional` (several subjects, shorter) or `subject` (one subject). Put the kind in the file name too, e.g. `2026-12-20_full-length-01.json`, `2026-12-19_sectional-history-geography-01.json`, `2026-12-19_subject-polity-01.json`.
- Questions are bilingual: every question text field has a Hindi twin ending in `_hi` (see FORMAT.md); options are English only. When validating a file, report questions missing Hindi.
- Questions should match the UPPCS pattern: mostly statements, assertion–reason, match the following and chronology, with plausible distractors and a short explanation for each.
- Validate every new test file (JSON parses, field rules above) before committing.
- Attempts are stored in the owner's Google Sheet via the Apps Script in `google-apps-script/Code.gs`; its URL is in `config.json`. Do not change the sheet's column layout without updating both the script and `index.html`.
- People who use the site are listed in `config.json` under `users`; each attempt carries a `user` field and each person sees only their own attempts.
- The owner prepares test JSON himself (see `PROMPT_TEMPLATE.md`). When he hands over a file, validate it, report problems, fix only formatting issues he approves, and add it to `tests/`. Do not write or change question content unless he asks.
- The sheet web app requires a PIN, stored only in the Apps Script's Script Properties (`PIN`) and in each browser's localStorage. All requests are POSTs with the PIN in the body. Never put the PIN in the repository.
- Study notes live in `notes/<NN Subject>/<NN Topic>/<NN Subtopic>.md` (format in `NOTES_FORMAT.md`), with an optional Hindi twin `<same name>.hi.md` and images in `notes/<NN Subject>/images/`. Subject folders and Polity topic numbers are fixed in `NOTES_FORMAT.md` / `NOTES_PROMPT_TEMPLATE.md`; reuse them. When the owner pastes a page made with `NOTES_PROMPT_TEMPLATE.md`, check its path, front matter and Markdown, save any SVG image, and push. When the owner asks to save something as notes, write a concise exam-focused page (summary line, sections, a table where useful, `[!WARNING]` exam traps, `[!TIP]` memory tricks, `[!IMPORTANT]` exam links), check facts, and do not rename existing note files (reading status is keyed by path).
- Never commit tokens or credentials.
- `notes/12 Constitution of India/` is the official text of the Constitution (as on 1 May 2026), generated from the Legislative Department PDF; the **Constitution** tab opens it. Never rewrite its wording by hand; to update it, regenerate from a newer official edition and keep the file names (reading status is keyed by path).
