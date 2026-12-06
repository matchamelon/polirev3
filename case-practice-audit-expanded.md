# Case-practice coverage and limitations

The new Case practice tab contains **244 independently authored multiple-choice fact patterns** (the original 167 plus 77 appended questions), distributed across Parts I–XI. Each uses the uploaded reviewer as its only source in this phase. Parties are anonymized in the fact patterns; institution names and the case names in the feedback are retained to explain the legal basis. Feedback presents the case and rule first, followed by a short application. It appears only after an answer is selected; the Next button is locked until then. Each question links to the relevant original PDF page. The earlier site and its earlier external links are retained but are not sources for the new questions.

**Not yet a complete case-by-case conversion of everything mentioned in the reviewer.** The source has cases in formal headings, multiple cases under one heading, notes, illustrations, recitation summaries, and passing citations. Some citations have no stated facts or only a limited holding, and several source notes correct the lecturer's case attribution. The present questions cover many cases and case issues, but we have not verified every distinct mention or created a question for every mentioned case. Do not infer complete substantive coverage from the number of questions.

## Indexes

- `case-question-index.csv`: one row for each actual new question, including the reviewer page and the case named in the explanation.
- `case-coverage.csv`: 165 **automatically detected CASE/CASES heading blocks**, approximately cross-referenced to related questions. The matching is mechanical, not a legal or completeness assessment. A single heading may name several distinct cases, and a matched question may cover only one of them; duplicate discussions and cases cited only in body text are not a unique case count.
- `case-mentions-extraction.csv`: a broad, unverified text-pattern extraction of possible inline `v.` citations. It includes duplicates, distorted names, hypothetical citations and other false positives, and misses citations that use different formatting or wrap oddly. It is a navigation aid, not an exhaustive or validated list of distinct cases.

The source's own qualifications are retained where material, such as the corrections in *Caballero*, *Gonzales*, *Araneta*, *GIOS-Samar*, *Aytona* and *Romualdez-Marcos*. Some hypotheticals simplify the facts, so compare the source page before relying on a distinction. No outside legal research was performed for this tab. The practice is not legal advice, and this phase does not establish the current law.

## Test and progress

The original 167 records, IDs, answer positions and ordering are unchanged. The 77 new questions are appended, including within filtered part lists, so a saved position still points to the same earlier question. An earlier completed session can resume at the new questions; filtering or restarting resets the session.

The case tab uses its own browser-local key `recall-case-practice-v1`; existing study-card progress keys and indices were not changed. Filtering by part or restarting resets the current case session. The browser interaction test checks the single-question layout, answer feedback, unlocking Next, PDF links, finishing, filters and continued access to the original features. Browser data clearing or switching devices removes local progress.

## Expansion notes

The additional questions address case mentions in notes and body text as well as cases grouped in headings, including the reviewer’s corrections and qualifications on *Gonzaga*, *Jacomille*, *Ampong*, *Keppel*, *Amutan*, *Palencia* and *Campol*. Part totals I–XI: 15, 24, 16, 24, 19, 19, 34, 25, 27, 30 and 11. A few additional prompts test distinctions within already covered cases; 77 new questions does not mean 77 new unique cases. An uncertain source identification remains explicitly labeled as tentative.

Further case-by-case verification remains necessary, including citations without usable factual detail and those that may have been missed by extraction. Neither the question count nor the heading and mention indexes establishes full coverage.
