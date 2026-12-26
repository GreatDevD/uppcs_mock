# Test file format

Each test is one JSON file in the `tests/` folder. The site lists every `.json` file in that folder automatically, so a new file is a new test.

## File name

`YYYY-MM-DD_short-name.json`, for example:

| Test | File name |
|---|---|
| Full Length (weekly, 150 questions) | `2026-12-20_full-length-01.json` |
| Previous year paper (use the exam date) | `2025-10-12_pyq-uppcs-2025-gs1.json` |
| Sectional (a few subjects together) | `2026-12-19_sectional-history-geography-01.json` |
| UPSSSC VDO/VPO mock (100 questions, 120 min) | `2026-12-25_upsssc-vpo-vdo-full-01.json` |
| Subject-wise (one subject, daily) | `2026-12-19_subject-polity-01.json` |

The Mock section groups tests by category (Full Length, Sectional, then one group per subject) and names them from the file name: `subject-history-03-vedic-age` → **History 3 · Vedic Age**, `subject-polity-03` → **Polity 3**, `full-length-02` → **Full Mock 2**, `sectional-history-geography-01` → **History & Geography 1**. Each subject test gets its own number: `subject-<subject>-<NN>-<chapter-words>`, numbered 01, 02, 03 … per subject without repeats, with one to three words of the chapter after the number. The site shows it as **<Subject> <N> · <Chapter words>**, e.g. `2026-12-26_subject-history-03-vedic-age.json` → **History 3 · Vedic Age**, so tests of one subject never share a name. Starting with the date keeps the newest test at the top. Put the type in the name as well; if `kind` is missing, the site guesses it from the words `full`, `sectional` or `subject` in the name.

## Test fields

| Field | Required | Meaning |
|---|---|---|
| `id` | no | Defaults to the file name without `.json`. Attempts are stored under `attempts/<id>/`, so do not change it after the test has been attempted. |
| `title` | yes | Shown on the site. |
| `kind` | yes | `full` (Full Length), `sectional` (Sectional), `subject` (Subject-wise), `practice`, `upsssc` (shown in its own **UPSSSC Mock VDO/VPO** group; use `durationMinutes` 120, `marksPerQuestion` 1, `negativeFraction` 0.25), or `pyq` (a previous year paper, shown in the **PYQs** section instead of Mock). Only `full` counts toward the 100 full-length mocks. |
| `year` / `exam` | no | For `pyq` papers, e.g. `2025` and `UPPCS Prelims GS-I`. |
| `subject` | no | Default subject for questions that do not set their own. |
| `date` | no | `YYYY-MM-DD`. |
| `durationMinutes` | no | Defaults to 0.8 min per question (150 questions = 120 min). |
| `marksPerQuestion` | no | Default `1.3333` (200 marks / 150 questions). |
| `negativeFraction` | no | Default `0.3333` (one-third of the marks). |
| `instructions` | no | Text shown before the test starts. |
| `questions` | yes | List of questions (below). |

## Question fields (all types)

| Field | Required | Meaning |
|---|---|---|
| `no` | yes | Question number. Must be unique within the test; reviews match responses by it. |
| `type` | yes | `mcq`, `statements`, `assertion_reason`, `match` or `chronology`. |
| `subject` | yes | One of: `polity`, `history`, `geography`, `environment`, `science`, `economy`, `current_affairs`, `schemes`, `up_special`, `international_relations`, `csat`, `rural_development`, `data_interpretation`, `general_hindi`, `computer`, `general`. |
| `options` | yes* | Exactly 4 strings, in order A, B, C, D (5 strings, A to E, in `upsssc` tests; the fifth is "None of the above"). *Optional for `assertion_reason`, which uses the standard four options. |
| `answer` | yes | `"A"`, `"B"`, `"C"` or `"D"` (or `"E"` when there are 5 options). |
| `explanation` | no | Shown in review after the test. |
| `question` | depends | Main question text. Required for `mcq`. Optional for others (a standard line is used). |
| `prompt` | no | Line shown after the list, e.g. "Which of the statements given above is/are correct?" |

## Type-specific fields

**statements**: `statements`: list of strings, numbered 1, 2, 3 on screen.

```json
{"no": 1, "type": "statements", "subject": "polity",
 "question": "Consider the following statements regarding the Finance Commission:",
 "statements": ["It is constituted under Article 280.", "Its recommendations are binding."],
 "prompt": "Which of the statements given above is/are correct?",
 "options": ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"],
 "answer": "A", "explanation": "..."}
```

**assertion_reason**: `assertion` and `reason`.

```json
{"no": 2, "type": "assertion_reason", "subject": "environment",
 "assertion": "Lichens are used as indicators of air pollution.",
 "reason": "Lichens are highly sensitive to sulphur dioxide.",
 "answer": "A", "explanation": "..."}
```

The standard options are:
A. Both A and R are true and R is the correct explanation of A
B. Both A and R are true but R is not the correct explanation of A
C. A is true but R is false
D. A is false but R is true

**match**: `listI` (lettered A, B, C, D) and `listII` (numbered 1, 2, 3, 4), with optional `listIHeading` and `listIIHeading`.

```json
{"no": 3, "type": "match", "subject": "history",
 "listIHeading": "Battle", "listIIHeading": "Year",
 "listI": ["First Battle of Panipat", "Battle of Khanwa", "Battle of Chausa", "Second Battle of Panipat"],
 "listII": ["1556", "1539", "1526", "1527"],
 "options": ["A-3, B-4, C-2, D-1", "A-4, B-3, C-2, D-1", "A-3, B-2, C-4, D-1", "A-1, B-4, C-2, D-3"],
 "answer": "A"}
```

**chronology**: `items`, numbered 1, 2, 3, 4 on screen.

```json
{"no": 4, "type": "chronology", "subject": "history",
 "question": "Arrange the following events in chronological order:",
 "items": ["Jallianwala Bagh massacre", "Partition of Bengal", "Lucknow Pact", "Simon Commission"],
 "options": ["2, 3, 1, 4", "3, 2, 1, 4", "2, 1, 3, 4", "1, 2, 3, 4"],
 "answer": "A"}
```

**mcq**: just `question` and `options`.

Any question may also have a `table` (list of rows, first row is the heading) with a Hindi twin `table_hi`; it is shown under the question, e.g. for data interpretation.

For `general_hindi` questions, the options are in Hindi.

Use `\n` inside a string for a line break.

## Hindi (bilingual questions)

Every text field of the question can have a Hindi twin with `_hi` added to its name. The site shows the whole question in English, then the whole question in Hindi, then the options. A button in the test switches between both, English only and Hindi only. **Options stay in English only.**

| English field | Hindi field |
|---|---|
| `question` | `question_hi` |
| `statements` | `statements_hi` (same number of items, same order) |
| `prompt` | `prompt_hi` |
| `assertion` / `reason` | `assertion_hi` / `reason_hi` |
| `listI` / `listII` | `listI_hi` / `listII_hi` (same order; leave out for numbers or years) |
| `listIHeading` / `listIIHeading` | `listIHeading_hi` / `listIIHeading_hi` |
| `items` | `items_hi` |
| `explanation` | `explanation_hi` |

Standard lines left out in English ("Consider the following statements:", "Which of the statements given above is/are correct?", the assertion–reason and match instructions) get their standard Hindi automatically.

```json
{"no": 2, "type": "assertion_reason", "subject": "environment",
 "assertion": "Lichens are used as indicators of air pollution.",
 "assertion_hi": "लाइकेन का उपयोग वायु प्रदूषण के संकेतक के रूप में किया जाता है।",
 "reason": "Lichens are highly sensitive to sulphur dioxide.",
 "reason_hi": "लाइकेन सल्फर डाइऑक्साइड के प्रति अत्यधिक संवेदनशील होते हैं।",
 "answer": "A"}
```

## Where attempts are saved

Attempts are saved to the Google Sheet set in `config.json` (see `SHEETS_SETUP.md`):

| Tab | Contents |
|---|---|
| **Attempts** | One row per attempt: test, type, attempt number, score, correct, wrong, unanswered, accuracy, time taken, subject and type breakdowns. |
| **Responses** | One row per question of every attempt: answer chosen, correct answer, status, marked for review, time spent. |

Reviews match responses to questions by `no`, so do not renumber questions in a test that has already been attempted.
