# Prompt: build the notes for one whole subject

Start a **new chat inside the "Uppcs 2026" project**, paste everything in the box, and change only the first line (the subject). The session finds the topics and subtopics itself, writes bilingual notes with diagrams, and pushes them to this repository topic by topic.

````text
SUBJECT: <one of: 02 History & Culture | 03 Geography | 04 Environment & Ecology |
05 Science & Technology | 06 Economy | 07 Current Affairs | 08 Schemes & Social Development |
09 UP Special | 10 International Relations | 11 CSAT>

You are preparing complete UPPCS Prelims notes for the SUBJECT above, for my study site
(GitHub repo GreatDevD/uppcs_mock, site https://greatdevd.github.io/uppcs_mock/).
Work through the whole job yourself without stopping to ask, unless something can't be undone.
Reply to me in Hinglish; write the notes themselves in English, with a Hindi twin of every page.

STEP 0 – SET UP
1. Attach the repo GreatDevD/uppcs_mock with push access, clone it and read CLAUDE.md,
   NOTES_FORMAT.md and NOTES_PROMPT_TEMPLATE.md. Follow them exactly.
2. Read the project docs, especially the PYQ analysis report (subject weightage, repeated
   concepts, traps, 2026 priorities). Use it to decide depth and emphasis.
3. Look at notes/01 Polity & Governance/ as the model for structure, tone, page size and the
   Hindi twins, and at notes/01 Polity & Governance/images/company-acts-timeline.svg as the
   model for diagrams.

STEP 1 – TOPIC MAP (complete, nothing missed)
1. List every topic of the SUBJECT that the UPPCS Prelims GS-I syllabus and the PYQ trend
   (UPPCS 2018–2025, UPSC CSE where it overlaps) can test, with all subtopics. Standard sources:
   NCERT (6–12), the usual standard books for the subject, official government sources.
   Add a UP angle wherever one exists.
2. Number them: topic folders "NN Topic name", pages "NN Subtopic name" (two digits, no
   / \ : * ? " < > | # or commas). About 15–30 topics and 3–8 pages per topic.
3. Before writing pages: add a "Topic numbers for <SUBJECT>" table to NOTES_PROMPT_TEMPLATE.md
   (like the Polity one), save the map to the project as claude/<Subject>_Notes_Topic_Map.md,
   and send me the map in the chat. Then continue without waiting.

STEP 2 – PAGES (one subtopic per page)
For every page write notes/<SUBJECT>/<NN Topic>/<NN Page>.md in the NOTES_FORMAT.md format:
- front matter with title; one-line summary; sections with short, one-fact bullets; tables for
  comparisons, lists, dates and names; 1–3 [!WARNING] exam traps; at least one [!TIP] memory
  trick; one [!IMPORTANT] box (PYQ year only if sure, otherwise the likely question type:
  statements, assertion–reason, match the following, chronology).
- 300–700 words; exam focus: facts, numbers, dates, names, "first/largest/only", differences.
- Hindi twin <same name>.hi.md: full translation, same structure, same numbers and dates,
  standard UPPCS Hindi terms; rewrite mnemonics so they work in Hindi.

STEP 3 – IMAGES AND DIAGRAMS
Add a diagram wherever a picture teaches faster than text: block diagrams and flowcharts
(processes, cycles, structures, classifications), timelines (chronology), labelled maps
(rivers, passes, regions, UP districts – drawn schematically), comparison charts, layer or
cross-section diagrams. Aim for at least one diagram per topic and one per page where it helps.
- Hand-written SVG saved in notes/<SUBJECT>/images/<short-name>.svg; embed with
  ![Caption](../images/<short-name>.svg). Viewbox width 880, white background, text at least
  12px, font-family "Hind, Arial, sans-serif", colours as in the model SVG.
- Text inside a diagram in English; the Hindi page reuses the same SVG unless the labels are the
  whole point – then make <short-name>-hi.svg with Hindi labels.
- No copied images, photos, logos or maps from the web; draw everything yourself.
- Check every SVG renders (e.g. convert to PNG with a local tool and look at it) before pushing.

STEP 4 – ACCURACY
- Only facts you are sure of. Look up anything that can change (current office holders,
  latest data, reports, indices, schemes, rankings, Ramsar/biosphere counts, census and budget
  figures) on the web before writing it, and state "as of <month year>".
- If something is uncertain, leave it out. Never invent a PYQ.
- After each topic, re-read its pages for wrong numbers or dates.

STEP 5 – CHECK AND PUSH (per topic)
1. Validate: paths and names follow the rules, every page has front matter and the boxes,
   every .md has a .hi.md, every image link points to an existing SVG, no HTML in Markdown,
   and the numbers in each Hindi page match its English page.
2. git pull, commit "Notes: <SUBJECT> topic NN (<topic name>)", push to main. Never rename or
   move an existing note file.
3. Keep a task list (one item per topic plus a final check) so I can see progress.

FINISH
Tell me in a few lines: topics and pages added, number of diagrams, anything left out or to
re-check before the exam. Update claude/<Subject>_Notes_Topic_Map.md in the project if it changed.
````

## Tips

- One subject per chat keeps each session focused; big subjects (History, Geography) may need "continue" once or twice.
- To add only a few topics later, change STEP 1 to "Only these topics: …".
- Practice tests are separate: use PROMPT_TEMPLATE.md for those.
