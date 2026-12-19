# Regenerating the Constitution section

The pages in `notes/12 Constitution of India/` were generated from the official PDF of the Legislative Department (diglot pocket edition, "as on 1st May, 2026").

1. `python3 coi_extract.py coi.pdf pages.json` – body text and footnotes (needs `pip install pymupdf`). Set `FIRST`/`LAST` to the Preamble page and the last page of the Twelfth Schedule.
2. `pdftotext -layout -f 3 -l 31 coi.pdf contents.txt`, then parse it into `contents.json` (`{"parts": [...], "arts": [[part, article], ...]}`) – the list of Articles used to check that none is missed.
3. `python3 coi_build.py pages.json contents.json out/coi` – one topic per Part, Schedules; it prints the Articles found vs expected.
4. `python3 coi_amend.py out/all_notes.json "out/coi/29 Amendments"` – amendment tables from the footnotes.

Page-specific fixes for the 2026 edition (missing headings for Part VII, Part VIII and the Second Schedule) are in the scripts. Keep file names unchanged when updating, because reading status is keyed by path.
