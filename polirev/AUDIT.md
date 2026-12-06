# Final memorization-scope audit

## Scope and outcome

The final work uses the uploaded reviewer alone. Existing cards, features, and earlier primary-authority links were retained; no new outside sources were consulted in this phase. A full 260-page PDF text scan identified **378 lines beginning “MEMORIZE”** on **205 pages** in the reviewer's body. All 378 markers are present in `memorize-coverage.csv` and available in the website under **Source inventory → Browse MEMORIZE → Read marked passage**. The Part XI material was also expanded into **61 additional curated cards and 13 additional questions**, including the reviewer's notes distinguishing its corrections from the lecturer's account.

The site now has **814 cards, 154 questions, and 46 comparisons**. Existing cards stayed in their original order; the new Part XI cards were appended, preserving existing browser progress keys. The original PDF, recitation and local-only scheduling remain available.

## What “all 378” means — and what it does not

Each marker has its own record and a linked extracted source passage from that marker up to the next marker or the end of the same part, including intervening pages. This provides the marked material in the reviewer’s own words, rather than assuming that a short card covers every bullet. It also captures intervening unmarked text and can run several pages. The passage may omit relevant **preceding** text, and extraction does not preserve a PDF table’s layout; use the original-page links and surrounding pages. A source correction or qualification may be outside the passage boundary. The source is reproduced for study, not independently verified legal advice.

**This is not a claim that each of the 378 passages has been manually checked against all cards, that every detail has been converted into a flashcard, or that the reviewer's law has been independently validated.** Older heuristic links remain *partial*: a related card may omit a listed item, exception or correction. The complete marker-by-marker CSV records the marker, part, page, extracted passage page span and related card numbers. It is an automated traceability manifest, not a manual completeness certification. Cards in Parts I–X retain prior work and prior qualifications; Part XI additions were based on the reviewer, including its explicit notes and corrections. For reliable study, use both cards and full source passages.

| Part | Detected markers |
|---|---:|
| I | 30 |
| II | 25 |
| III | 29 |
| IV | 37 |
| V | 33 |
| VI | 43 |
| VII | 42 |
| VIII | 37 |
| IX | 38 |
| X | 35 |
| XI | 29 |
| **Total** | **378** |

The separate automated inventory has 1,624 candidate blocks: **1,618 partially linked** and **6 unmapped**, including unmarked material. All 378 marker blocks have at least one related card, but this is only a heuristic cross-reference and does not prove full detail coverage. Inventory classifications are imperfect and are not a complete count of all legal propositions.

## Verification performed

Independent per-page extraction counted marker lines and reconciled them to the inventory on each page; `build_memorize.py` stops each passage at the next marker or the part boundary and generates the CSV and site data. Script validation checked JavaScript syntax. Browser-like interaction tests checked all 378 passage panels and their PDF links, all 73 Part XI cards, all 16 Part XI quiz questions, inventory filters and cross-links, existing progress preservation, recitation, charts, and dark mode. Earlier Part X interaction tests were also rerun. These tests validate access and mechanics, not the substantive completeness of every existing card.

## Historical work and prior-source caveats

The following earlier audit is retained for provenance. **Its old card, quiz, inventory and completion counts are historical and superseded by the final status above.** Its previous references to future work do not set the current scope. Some cards already contained primary authority links and legal distinctions from earlier work; they were retained as requested.

---

# Historical audit through Part X (superseded counts and status)

## Status: partial conversion — not complete

The supplied reviewer has 260 pages, including contents and a cover. The source index processes all 257 body pages (PDF pp. 4–260). The website now has **753 curated flashcards**, **141 quiz questions**, including **119 added application scenarios**, and **46 interactive comparison charts**. Oral recitation mixes flashcards and application scenarios across parts or within the current deck. The original PDF remains linked.

These are useful additions, but **they do not convert every rule, exception, list, case, flag, or correction**. No claim of full coverage or comprehensive legal verification is justified.

## What was inventoried

An automated extraction produced **1,624 candidate passages**, classified by textual cues and linked to a source page. These are candidates, not a definitive count of distinct legal propositions. Categories overlap:

| Tag | Tagged passages |
|---|---:|
| Memorize | 378 |
| Exam flag | 40 |
| Case heading | 165 |
| Rule / holding | 140 |
| Exception | 189 |
| Deadline / period | 458 |
| Numbered item | 328 |
| Note / opinion | 162 |

The counts refer to detected blocks, not a complete count of cases, corrections, rules, or numbered lists. For example, the “deadline” pattern can also pick up historical dates; a numbered item may be only one element of a list. Extracted text may preserve the lecturer's view, even when the document corrects it later. Tables and paragraphs that continue across pages can be split or read out of order. Section labels are approximate, derived from detected headings.

Six body pages have no tagged candidate: **20, 108, 109, 131, 177 and 201**. They are still accessible in the website's one-page-at-a-time source reader and original PDF. Their absence from the candidate list does **not** mean they have no examinable content. Important material may also be missed on other pages.

### Candidate counts by part

| Part | Candidate passages | “Memorize” tagged |
|---|---:|---:|
| I | 119 | 30 |
| II | 93 | 25 |
| III | 121 | 29 |
| IV | 145 | 37 |
| V | 125 | 33 |
| VI | 158 | 43 |
| VII | 162 | 42 |
| VIII | 143 | 37 |
| IX | 145 | 38 |
| X | 220 | 35 |
| XI | 193 | 29 |

## Conversion traceability and gaps

- The 753 cards and 141 quiz questions have PDF-page links. New cards explicitly identify selected document corrections, including the UNCLOS II correction (p. 5), the distinction between the lecturer's account and Arigo (pp. 4–5), and the 2025 RACCS charge distinction (pp. 251–252).
- Parts I–X (pp. 4–234) have been read against the source. Part I now has 55 cards and 11 quiz questions; Part II has 61 cards and 12 quiz questions; Part III has 57 cards and 12 quiz questions; Part IV has 69 cards and 12 quiz questions; Part V has 75 cards and 13 quiz questions; Part VI has 70 cards and 13 quiz questions; Part VII has 83 cards and 15 quiz questions; Part VIII has 87 cards and 15 quiz questions; Part IX has 83 cards and 15 quiz questions; Part X has 101 cards and 20 quiz questions. All 119 Part I, 93 Part II, 121 Part III, 145 Part IV, 124 of 125 Part V, 156 of 158 Part VI, 161 of 162 Part VII, all 143 Part VIII, all 145 Part IX, and all 220 Part X automatically extracted candidates are **partially linked** to one or more newly added cards in their respective parts. The one Part V candidate left unmapped (p105b7) is an incidental courtroom-practice anecdote, not converted to a rule card. Links are navigable in the website and shown in the CSV; “partially linked” means a related concept is covered, not that every detail in that source passage has been fully converted or independently verified. The two unmapped Part VI candidates are a warrant-search joke (p114b17) and the lecturer’s personal tobacco-practice anecdote (p128b11); they were not converted as rules. One Part VII candidate (p151b1) is an incidental practitioner anecdote and remains unmapped. In total 197 candidates remain **Unmapped**. This does not mean none of them is covered; it means individual coverage has not been traced.
- Outside Parts I–X, the keyword inventory has not been manually checked section by section against every source page. Unflagged rules, implicit exceptions, cases without a `CASE:` heading, tables, cross-page continuations, and lecturer opinions not introduced by a matching label can be missed.
- The 753 flashcards are selective rather than an item-by-item conversion of all 378 “MEMORIZE” passages. The source inventory is not a set of vetted flashcards and should not be treated as one.
- The selected correction cards do not guarantee that every lecturer opinion and document correction has been identified. For example, see the source's nuanced correction on back salaries at pp. 252–254 and its election-deadline notes at pp. 204–205 and 232.
- The 141 quiz questions and 46 charts do not exhaust all cases and doctrinal comparisons. The charts themselves say where they are a starter comparison.

## Part X source-quality cautions

- **Quo warranto:** [Limkaichong](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/49500) placed the continuing citizenship challenge before the HRET, not a default Rule 66 proceeding. [Sereno](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/64003) separately addressed the State’s immunity from prescription and discovery; “one year from discovery” is not a universal Rule 66 rule. Identify the proper plaintiff, forum and applicable law. The election deadline notes remain historical summaries, not filing advice.
- [PGBI](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/53926) did not strike the entirety of Section 6(8): it distinguished the separate nonparticipation and electoral-result grounds and construed the latter in light of *BANAT*. [Abang Lingkod](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/56341) accepted the altered-photo finding but held the group track record immaterial in that particular proceeding; it did not legalize fraudulent statements generally. *Albano* invalidated the lost-bid bar, not every distinct nomination restriction.
- A Part IX primary-authority link labeled *Atong Paglaum* had pointed instead to *Abang Lingkod*. It now points to the [actual Atong Paglaum opinion](https://elibrary.judiciary.gov.ph/assets/pdf/philrep/2013/G.R.%20No.%20203766.pdf) in Part IX cards, quiz and this audit; Part X’s *Abang Lingkod* link is intentionally separate. The substantive sectoral nominee rule has not been changed.
- *Civil Liberties Union* struck down the challenged blanket authorization in E.O. 284. The covered official’s ex officio duty must be **required by** the primary functions, not merely related; it is without extra compensation. *Laurel* applied civil-service nepotism, not directly the presidential clause. The lecturer’s possible application to judicial relatives and GOCC directors is tentative, not settled here.
- *Aytona*’s majority did not expressly decide that the issue was a political question. *Velicaria-Garafil* includes a **vacant position**, which the lecturer omitted. *Aguinaldo* involved six new Sandiganbayan positions and upheld the appointments while invalidating restrictive clustering. The sample March cutoff is illustrative, not a current election calendar.
- The lecturer’s statement that **every** speech-curtailing law is presumptively unconstitutional and subject to strict scrutiny is overbroad; scrutiny depends on the speech, burden and regulation. A facial-challenge label does not grant standing to anyone, and actual justiciability is not a discretionary convenience. The [Universal Robina opinion](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/69084) was written by Justice Leonen, contrary to the reviewer’s attribution to Justice Lazaro-Javier. It discusses limited facial review and as-applied vagueness; ordinary penal laws are not immune from all due-process vagueness objections.
- *Malabang* did not preserve Balabagan as a de facto municipality. [Hacienda Luisita](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/32588) affirmed revocation of PARC’s stock-plan approval; it did not strike down Section 31 as unconstitutional. *Araullo* did not make a blanket finding of good faith for DAP authors. *FDCP* is a government agency; fiscal autonomy, not private status, was the constitutional issue. Operative fact recognizes selected effects and is not automatically a universal prospective-only rule.
- *Central Bank Employees* involved one 2004 decision, not a prior final decision reversed in a second case. The Part X conversion covers all 220 automatically flagged candidates only **partially**; incidental details and unflagged propositions may remain unconverted, and selected primary checks are not comprehensive verification.

## Part IX source-quality cautions

- **Imbong qualifications:** [the dispositive ruling](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/23/62275) invalidates the pro bono requirement *insofar as it affects conscientious objectors seeking PhilHealth accreditation*, and qualifies its spousal-consent ruling for emergencies or life-threatening cases. The source’s short “valid” summary on p. 181 misses the first qualification. The same ruling specifies the minor-parent and miscarriage exceptions it invalidated.
- *Oposa* is an environmental standing and intergenerational-responsibility case, not a general facial-challenge holding. The right’s self-executing status, the lecturer’s observation about implementing laws, standing, and the merits should not be collapsed into one question. The Bt talong [2016 reconsideration](https://elibrary.judiciary.gov.ph/assets/pdf/philrep/2016/G.R.%20No.%20209271.pdf) dismissed the cases as moot; its 2015 disposition is not the final procedural outcome.
- [Mangudadatu’s 2026 final clarification](https://sc.judiciary.gov.ph/press-briefer-august-27-2026/) limits the second-placer holding to covered local elective positions, including pending cases; it explicitly did not decide national offices. The lecturer’s congressional special-election answer is labeled his proposed application. Constitutional presidential succession is a separate matter.
- The 2025 [Amutan decision](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/70511) rejects automatic transfer of nuisance-candidate votes in automated elections, distinguishing genuinely ambiguous manual ballots; this updates the older *Santos* treatment on p. 195. Case finality and any later developments were not independently established here; verify before practical reliance.
- [Atong Paglaum](https://elibrary.judiciary.gov.ph/assets/pdf/philrep/2013/G.R.%20No.%20203766.pdf) allows a sectoral nominee to belong to the sector **or** have the requisite advocacy track record, and requires bona fide membership for national/regional nominees. A party fielding district candidates may participate through a separately registered sectoral wing; distinctions matter. R.A. 7941 requires an initial five nominees; later disqualification of some does not by itself mean the group is ineligible when a qualified nominee remains.
- *BANAT* allocation is summarized, not implemented as a calculator. Later clarifications and circumstances of actual allocations require careful review; fractional/whole-seat treatment and rankings should not be guessed. The [Araro decision](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/56434) discusses the ballot and notice facts relevant to the denominator, including votes for later-disqualified groups; consult later developments.
- All deadline cards are **historical study summaries, not filing advice**. The Section 78 five-day/25-day jurisprudential conflict remains unresolved here. HRET, SET, PET and COMELEC rules, citizenship exceptions, electronic receipt and effective dates must be checked for the particular case. [De Guzman-Lara](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/69634) addresses the whole-day meaning of the proclamation date under the rule at issue. *Reyes* POA is not a universal shortcut for every type of proceeding; the *Uy* majority and dissent differ on oath treatment.
- [Mercado](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/37660) distinguishes involuntary dual citizenship from dual allegiance; [Jacot](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/48021) explains that different requirements apply under R.A. 9225. Selected authority links and corrections do not establish that every Part IX statement is independently verified or current.

## Part VI source-quality cautions

- **Material conflict:** the reviewer at pp. 121 and 132 says an ad interim appointee may be reappointed after disapproval. [Matibag v. Benipayo](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/50648) distinguishes a bypass, which may be followed by a renewal, from disapproval, after which a new appointment cannot be extended to the disapproved appointee. The new card and quiz expressly flag the conflict and link the decision. The PDF reader necessarily retains the original uncorrected text.
- The lecturer’s view that the emergency-powers “next adjournment” means the next **regular** session is presented as his interpretation, not as an express holding on the 1987 Constitution in Araneta. The reviewer notes the earlier Constitution did not contain that wording. Guevara’s treatment of intervening special sessions concerns ad interim appointments.
- Article VI, Section 23(2) permits withdrawal of emergency powers by resolution; that does not necessarily repeal an entire enabling law. See [Ang Nars](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/66051) for the distinct issue of repealing or amending a statute by joint resolution.
- Local initiative timing is summarized with a link to [R.A. 6735, Section 16](https://lawphil.net/statutes/repacts/ra1989/ra_6735_1989.html); consult the statutory wording and applicable Local Government Code provision. The lecturer’s tobacco-ordinance answer and competing views about repeal of an initiative law are not presented as universally settled rules.
- These primary-authority checks are selective, not independent verification of every Part VI card or a current-law update.

## Part VII source-quality cautions

- The reviewer categorically treats a five-day certificate-of-candidacy petition cutoff as invalid. [Fermin](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/48279) rejected an older five-day-only rule and applied the statutory 25 days from filing, but later decisions including [Munder](https://lawphil.net/judjuris/juri2011/oct2011/gr_194076_2011.html) also recited a five-day-from-filing-deadline rule together with the 25-day limitation. This is flagged as a legal conflict requiring current-rule and precedent research, not resolved here. Do not use these study summaries for filing deadlines.
- Contrary to a universal reading of the reviewer’s ONAR statement, [Cawad v. Abad](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/62008) recognizes exceptions for genuinely interpretative and internal regulations. Applicable publication and filing requirements depend on the issuance, agency and governing law.
- [Abundo](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/55441) and [Tallado](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/65755) distinguish effective involuntary interruption from mere inability to perform duties. A preventive suspension alone does not automatically reset a term count. The reviewer’s death hypothetical is flagged rather than treated as an actual way for a deceased person to serve a new term.
- The lecturer’s switch from district to party-list House membership and his “always uphold the Supreme Court” examination strategy are labeled as his view or strategy, not settled holdings. The reviewer itself corrects details about Montebon, Naval, Tallado, Simon, SEC v. GMA, and Andal/Ampong; cards preserve those distinctions.
- Only selected Part VII authorities were checked independently. The cards and comparisons are not a comprehensive current-law review, and case and procedure changes require verification.

## Part VIII source-quality cautions

- The reviewer’s p. 162 states categorically that DENR must reaffirm land is no longer intended for public use before conveyance. For judicial confirmation under the relevant amended law, [Republic v. Pasig Rizal, as discussed by the Court](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/69073), explains that no additional express declaration of patrimonial status is required. Classification, possession, reservations and other statutory requirements still matter; this is not a general guarantee that any parcel can be acquired.
- The reviewer’s p. 157 statement that preferred shares do not count unless voting is overbroad. [Roy v. Herbosa](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/62643) upheld the SEC test applying Filipino ownership thresholds separately to director-voting shares and to all outstanding shares, including nonvoting stock. Apply the controlling standard to the particular activity and ownership structure.
- The blanket suggestion that no foreign corporation can participate in natural-resource agreements must be read alongside the Constitution’s separate qualifying technical or financial assistance route. [Ocampo](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/1/69215) invalidated the particular JMSU and explains that route and its safeguards.
- [R.A. 12252](https://www.lawphil.net/statutes/repacts/ra2025/ra_12252_2025.html) amended the Investors’ Lease Act in 2025, allowing qualifying foreign investors to lease private land for up to 99 years in aggregate subject to conditions. This is a qualified lease regime, not permission for foreign ownership.
- Liban’s 2011 resolution left the Red Cross charter valid; Torres’s case-by-case approach, the different outcomes in La Bugal and Resident Marine Mammals, and the procedural dismissal in Gios-Samar are preserved rather than repeating the lecture’s conflicting accounts. CARL valuation factors and the DAR formula require consideration, with reasoned, evidence-based departures where justified; the lecturer’s explanation is not the whole rule.
- Only selected Part VIII authorities have been independently checked. The 143 candidate links are partial topical links and do not establish complete coverage of the corresponding passages or a current-law audit.

## How to use the inventory

Open **Source inventory** in the website. Filter by part or category, or search the text. Review one candidate at a time and open its PDF page for surrounding paragraphs, corrections, and cross-page context. Choose **Open page reader** to inspect every source page, including the six with no detected candidates. The accompanying `inventory.csv` contains the same candidate IDs, page numbers, approximate section, tags, original extract, mapping status, and any related card numbers in that candidate’s part.

## Remaining work for a defensible completeness claim

1. Human-check every source page, including tables, case discussions, examples and corrections, against the index; add omitted items and fix split/misclassified items.
2. Break each substantive item into atomic rules, exceptions, elements, deadlines, lists, lecturer views and actual holdings; map each to a source page and a conversion status.
3. Write and review a source-linked question for each applicable item, explicitly contrasting exceptions and documenting corrected or disputed lecture statements.
4. Expand case hypotheticals and charts; validate answers and distractors against the source and relevant primary authorities.
5. Run a final item-to-card audit showing covered, intentionally excluded, and unresolved items. Even a completed audit cannot guarantee what an examiner will ask or replace checking current law.

## Review scheduling

“Again” is due immediately, “Got it” after one day, and “Easy” after four days. These fixed intervals are a simple self-rating schedule, not a validated adaptive spaced-repetition system. Progress is local to the browser and may be lost when site data is cleared.
