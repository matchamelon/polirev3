# Recall — Political Law Review

Run `python -m http.server 4173` in this folder and visit http://localhost:4173. The original PDF, cards, quizzes, recitation, visual library, source inventory and source reader work from the same folder.

## MEMORIZE material

Open **Source inventory**, select **Browse MEMORIZE**, then expand **Read marked passage**. All 378 detected markers have source text from that marker to the next marker or the end of its part, with links to the original PDF pages. This includes intervening text; it is not a manually curated boundary around each topic. Check the original PDF and surrounding pages, especially for tables, text preceding a marker and corrections. The downloadable `memorize-coverage.csv` lists every marker and related cards; those links are partial, not proof every detail was converted.

The site contains **814 curated cards, 154 questions and 46 comparisons**. The final Part XI additions and all new source-passage access use only the uploaded reviewer; earlier work and existing primary-authority links are preserved. Read `AUDIT.md` for methodology, counts, limitations and historical work. The material is not legal advice and is not independently verified in the final phase.

## Review scheduling

Progress stays in browser localStorage. “Again” is due immediately, “Got it” after one day and “Easy” after four days. Switching browsers/devices or clearing browser data resets progress. Card ordering was preserved; new Part XI cards were appended. Space flips a card and arrow keys navigate when focus is not on a control.

`inventory.csv` is the heuristic source-block inventory. `build_inventory.py` and `build_memorize.py` require PyMuPDF if regenerating the data files.

## Case practice

Open **Case practice** from the menu. Answer the single displayed question, read the rule-first explanation and application, and press **Next**. You can filter by Part or restart the selection. This question bank uses the uploaded reviewer only. The 16 new objective reviewer-note questions ask about source context when a case citation is uncertain or lacks sufficient facts; they do not invent holdings. It currently contains **328 questions** and is **not a complete conversion of every case mentioned**. `CASE-AUDIT.md`, `case-question-index.csv`, `case-coverage.csv`, `case-unresolved-register.csv`, `CASE-COUNT-REVIEW.md`, `case-v-occurrence-audit.csv` and `case-mentions-extraction.csv` explain the scope and support further checking. Case-session progress is stored separately from flashcard scheduling.
