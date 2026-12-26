# Prompt template: turn a study session into a notes page

Use this in any chat (another Claude session, ChatGPT, Gemini) after you have studied a topic there. Copy everything inside the box, fill the **PAGE DETAILS**, and send. The reply gives you the file path and the file content, ready to add to the repository.

````text
Turn what we studied in this chat into ONE notes page for my UPPCS Prelims notes
website. Follow the format below exactly.

PAGE DETAILS
- Subject folder: <pick one exactly: 01 Polity & Governance | 02 History & Culture |
  03 Geography | 04 Environment & Ecology | 05 Science & Technology | 06 Economy |
  07 Current Affairs | 08 Schemes & Social Development | 09 UP Special |
  10 International Relations | 11 CSAT>
- Topic folder: <NN Topic name, e.g. 02 Constituent Assembly>
- Page file: <NN Subtopic name, e.g. 01 Formation and composition>
- Hindi version: <yes | no>
- Practice test file (optional): <e.g. 2026-12-18_subject-polity-01.json>

OUTPUT (nothing else, in this order)
1. A line "Path: notes/<Subject folder>/<Topic folder>/<Page file>.md"
2. The page in one ```markdown code block
3. If Hindi version is yes: a line "Path: notes/<...>/<Page file>.hi.md" and the
   full Hindi page in a second ```markdown code block (same structure, same
   numbers and dates; keep English for proper names only where Hindi is unusual)
4. If you suggest a diagram: a line "Image: notes/<Subject folder>/images/<name>.svg"
   and the SVG in a ```svg code block (white background, text at least 12px,
   width about 880px). Otherwise skip this.

FILE NAMES
- Two-digit number, a space, then the name: "01 Regulating Act 1773".
- No / \ : * ? " < > | # characters, and no commas.

PAGE FORMAT
---
title: <Proper title, commas allowed, e.g. Regulating Act, 1773>
test: <practice test file, or delete this line>
---

<One-line summary of the subtopic.>

![<caption>](../images/<name>.svg)        ← only if there is an image

## <Section heading>
- Short exam-focused points. One fact per bullet.
- Bold only the key word or number.

| <Column> | <Column> |                   ← use a table for comparisons,
|---|---|                                    provisions, lists of dates/names
| ... | ... |

> [!WARNING]
> <An exam trap: a confusable fact, date, number or name.>

> [!TIP]
> <A memory trick or mnemonic.>

> [!IMPORTANT]
> <Where this was asked in UPPCS/UPSC, or what kind of question to expect.>

> [!NOTE]
> <Any side note.>

RULES
- 300–700 words. Cover only this subtopic.
- Prelims focus: facts, dates, articles, numbers, names, "first/only/largest",
  and the differences UPPCS likes to test.
- Include 1–3 exam traps and at least one memory trick.
- Only mention a PYQ year if you are sure it was asked; otherwise describe the
  likely question type.
- Use standard Markdown only. No HTML.
- Check every fact. If something is uncertain, leave it out.
````

## Adding the page to the site

**Option 1: send it to me (Claude in the session connected to the repository).** Paste the reply and say "add these notes". I will check the format and the file names, save any image, and push it. The page appears under Notes within a minute or two.

**Option 2: add it yourself on GitHub.**
1. Open the repository, go into `notes/`, then the subject folder.
2. Click **Add file → Create new file**.
3. Type the path after the subject folder, e.g. `02 Constituent Assembly/01 Formation and composition.md` (typing `/` creates the folder).
4. Paste the markdown and click **Commit changes**.
5. For an image, create `images/<name>.svg` in the subject folder the same way and paste the SVG.

## Topic numbers for Polity

These follow the 20-day Polity plan, so notes and tests stay in the same order:

| No. | Topic folder |
|---|---|
| 01 | Historical background |
| 02 | Constituent Assembly |
| 03 | Sources and salient features |
| 04 | Preamble |
| 05 | Union and its territory |
| 06 | Citizenship |
| 07 | Fundamental Rights |
| 08 | DPSP and Fundamental Duties |
| 09 | Amendment and basic structure |
| 10 | Parliamentary system and federalism |
| 11 | Centre-State relations |
| 12 | Emergency provisions |
| 13 | President and Vice-President |
| 14 | PM and Council of Ministers |
| 15 | Governor and State executive |
| 16 | Parliament |
| 17 | State legislature |
| 18 | Judiciary |
| 19 | Panchayati Raj |
| 20 | Municipalities |
| 21 | UTs and special areas |
| 22 | Constitutional bodies |
| 23 | Non-constitutional bodies |
| 24 | Elections and parties |
| 25 | Governance |
| 26 | Official language and Schedules |

Other subjects get their own list when their notes start.

## Topic numbers for Geography

Physical → world → India → Uttar Pradesh, so notes and tests stay in the same order:

| No. | Topic folder |
|---|---|
| 01 | Solar system and Earth |
| 02 | Interior of the Earth and rocks |
| 03 | Plate tectonics and endogenic landforms |
| 04 | Exogenic processes and landforms |
| 05 | Atmosphere and winds |
| 06 | Weather systems and climate |
| 07 | Oceanography |
| 08 | World physical geography |
| 09 | World human and economic geography |
| 10 | India location and physiography |
| 11 | Passes peaks and hill ranges of India |
| 12 | Drainage system of India |
| 13 | Climate of India |
| 14 | Soils of India |
| 15 | Natural vegetation of India |
| 16 | Agriculture and irrigation of India |
| 17 | Mineral resources of India |
| 18 | Energy resources of India |
| 19 | Industries of India |
| 20 | Transport of India |
| 21 | Population and settlement of India |
| 22 | Geography of Uttar Pradesh |

## Topic numbers for Economy

Topics are numbered as book chapters come in:

| No. | Topic folder |
|---|---|
| 01 | Basics of economy |
| 02 | Growth development and happiness |
