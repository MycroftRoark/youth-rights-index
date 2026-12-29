# Reading the supplementary evidence

Youth Rights Index 2026.2 · Revised web tables · References checked 29 December 2026 UTC

The [source browser](https://mycroftroark.github.io/youth-rights-index/sources.html) shows the published grade, its workbook location and a separate set of references. These range from statutory provisions to historical comparisons. A matching age can hide a different legal rule. A difference can indicate a change in the law or a difference in scope.

## What changed on 29 December 2026 UTC

The [revision table](revision.csv) gives both grades, the old finding, the reason for each decision and two sources per record. The [four revised rows](https://mycroftroark.github.io/youth-rights-index/sources.html?status=revised) affect three jurisdictions. Compared with the preceding web tables, 14 youth ranks change. Legal coverage stays the same.

- **Albania, I73.** The daily maximum for employees under 18 changes the grade from 9 to 6. See the two paragraphs of Article 78 below.
- **Hungary, P165.** [Civil Code §4:152(4)](https://net.jogtar.hu/jogszabaly?docid=a1300005.tv#pr2992id) and [Decree 149/1997 §22](https://njt.jog.gov.hu/jogszabaly/1997-149-20-22) allow an application at 16 to live away from home without parental consent. The grade rises from 0 to 0.750. The authority can refuse, so the grade stays below the unrestricted benchmark of 1.111. Nicaragua and Equatorial Guinea also receive 0.750 for conditional routes at 16.
- **Uzbekistan, C150 and H150.** [Labour Code Article 118](https://www.lex.uz/mact/6257291) places student light work at 15 with written consent, moving the light-work grade from 2.222 to 1.667. Earlier permissions are limited to certain activities. The general threshold of 16 replaces an older open-ended category for employment entry. That grade stays at 1.111. Youth Method D22 and D27 treat the light-work exception separately.

## Three examples

- **Albania, I73.** The earlier “8+ hours” agrees with the [historical school-day map](https://www.worldpolicycenter.org/policies/how-many-hours-are-16-year-olds-legally-protected-from-working-on-a-school-day). Article 78 of the [Labour Code](https://inspektoriatipunes.gov.al/wp-content/uploads/2024/08/Kodi-i-punes-perditesuar-2024.pdf#page=29) gives the general ceiling in paragraph 1 and a six-hour limit for employees under 18 in paragraph 3. Under the index's ordinary daily hours rule, six hours maps to 6. The old grade of 9 used the eight-hour category. Read the [Labour Inspectorate summary](https://inspektoriatipunes.gov.al/wp-content/uploads/2025/04/WORKING-CONDITIONS-11.3.2025.pdf#page=1) alongside the statute.
- **Senegal, C115.** The [ILO profile](https://webapps.ilo.org/clodashboard/country/1A/SEN) and [US Labor Department report](https://www.dol.gov/agencies/ilab/resources/reports/child-labor/senegal) both give 12 for light work. The [September 2026 Labour Code, Article 281](https://eliteservicesenegal.com/wp-content/uploads/2026/11/CODE-DU-TRAVAIL-2026-09-03.pdf#page=104) allows a ministerial exception at 13–15 and sets a general threshold of 16 including apprentices. The workbook already uses 13. Check the applicable order for which activities are authorised.
- **Ukraine, E151.** A [US report](https://www.dol.gov/agencies/ilab/resources/reports/child-labor/ukraine) gives 18 for hazardous work. The [ILO](https://webapps.ilo.org/clodashboard/country/1A/UKR) infers 14 for a vocational training exception. The [general ban](https://zakon.rada.gov.ua/laws/show/322-08) and [Order 46, section 2.3](https://zakon.rada.gov.ua/laws/show/z0176-94#Text) concern different situations. The exception does not spell out a threshold of 14.

## What the counts mean

The revised release has 4,600 activity rows. The 220 blanks remain unscored. Of 4,380 scored entries, 2,708 have a URL in the legal table, 470 have only a related workbook link, and [1,202 have neither](https://mycroftroark.github.io/youth-rights-index/sources.html?status=none). The supplementary file covers all 1,202, including 912 on work or schooling. It also includes 53 other scored entries and three unscored entries with external age data.

That gives **1,579 reference rows for 1,258 activities** across 184 jurisdictions. Several references can point to one score cell. They may rely on the same underlying law. An agreement or difference by itself never triggers a change to a grade. The workbook link counts exclude the supplementary file.

| Source | References | What to check |
| --- | ---: | --- |
| ILO Child Labour Observatory | 575 | Work ages or ranges reported for four activities |
| WORLD Policy Analysis Center | 499 | Matches to historical map categories in the workbook |
| US Department of Labor | 167 | Light and hazardous work ages from the 2025 reports |
| Statutory checks | 81 | Legislation and procedural rules with article numbers |
| EU Agency for Fundamental Rights | 80 | Scope and exceptions in the European comparisons |
| Guidance and reports | 64 | Agency instructions, court materials and commentary |
| Age Matters | 38 | Historical ages and footnotes on exceptions |
| Child Rights International Network | 34 | Historical country reports on access to justice |
| OHADA | 17 | A common commercial rule and its national limits |
| Earlier workbook records | 16 | Matching older labels outside the original lookup |
| Six detailed legal notes | 8 | Six entries with additional authority links for two of them |

[Six review notes](https://mycroftroark.github.io/youth-rights-index/sources.html?status=review) identify particular scope or scoring issues. These notes cover selected cases only. The [different ages filter](https://mycroftroark.github.io/youth-rights-index/sources.html?status=different) returns 51 activities in 43 jurisdictions. These comprise 46 differences between single ages and five involving the lower bound of a historical category. The ILO and US comparisons flag 21 and 32 differences respectively. Two overlap, in Senegal and El Salvador. These sets can also overlap the review notes.

## How to check a record

1. Open the [evidence download](https://mycroftroark.github.io/youth-rights-index/evidence.zip). In `evidence.csv`, select the jurisdiction and activity. Match `score_cell` to `source-checks.csv` in the same edition. Confirm the ISO3, facet and source row. Supervision has two activities, so joining by jurisdiction and facet alone can be ambiguous.
2. Read the original finding, scope, age and conditions. Follow the cited law or report at the provision in `label`. Where an ILO link opens the top of a profile, search that page for the activity. The second link usually leads to a comparison table or the source PDF.
3. Check publication and commencement dates, geographic coverage, the work or transaction in question, consent, exceptions and the age to which the provision applies. A rule on compulsory schooling does not establish enforcement. An instruction to bring a guardian’s ID does not by itself establish legal incapacity.
4. Run `python source_checks.py` with Python 3.10 or later from the extracted folder. It reconstructs the reference table and checks the joins and counts without network access. The `--build` option writes a new copy of that table. In the repository, `python check_evidence.py` also compares the workbook, archived evidence, both coverage summaries, browser counters and file hashes. These checks reproduce the comparison from saved inputs. They cannot detect a new statute or an unavailable third-party site.

### Field definitions

- `iso3`, `facet_code`, `score_cell` and `source_row` identify the observation. Use the source sheet in `evidence.csv` to interpret the row number. Cells can move between releases.
- `source` is a short category. `label` names the reference or provision. `url` and optional `second_url` point to a source and additional context. Some older references can move or require a browser. URLs from historical workbook records are preserved even where the destination has changed.
- `recorded` gives the index age or category being compared, where available. `reported` gives a source age or range. A blank in either field can accompany a precise statutory note. Use `scope` to read qualifications.
- `same age` and `different age` compare single ages. A proxy result compares a number with the lower end of an open category such as “16 or older”. `same category` identifies matching survey categories. `context`, `statute`, `related` and `review` distinguish background, legal texts, older records and selected review notes. `revised` identifies a decision in `revision.csv`, including one unchanged grade. `unscored` retains a blank grade. Neither a dash nor a range is converted to a birthday.
- The browser export adds `check_count` and parallel `check_*` lists separated by a space, a vertical bar and a space. Empty positions are retained. For analysis, the separate `source-checks.csv` has one row per reference and preserves individual fields.

## Collection and limitations

**International Labour Organization.** The [Child Labour Observatory](https://www.ilo.org/resource/news/ilo-launches-child-labour-observatory-new-global-hub-support-evidence-based) reports country profiles and global tables for [general entry](https://webapps.ilo.org/clodashboard/section/2A), [light work](https://webapps.ilo.org/clodashboard/section/2B), [apprenticeship](https://webapps.ilo.org/clodashboard/section/2E) and [hazardous work](https://webapps.ilo.org/clodashboard/section/2F). `ilo-ages.csv` arranges these four factual fields by ISO3. The profile and table readings agreed for all 708 fields in the 177 matched jurisdictions. Both views come from the same source. Seven index codes had no matching profile in this comparison (BTN, FSM, LIE, PRK, TWN, USA, XKX). The raw file retains 70 “No” and 63 “N/A” entries. Neither is an age or proof of free access. Of 575 ages and ranges, 502 agree on a single age, 17 differ, 45 compare against a band floor, eight provide context and three concern unscored rows. The general employment field can differ from an entry route that requires permission.

Data © International Labour Organization, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [ILO data terms](https://www.ilo.org/rights-and-permissions). The index selected and rearranged the fields, mapped jurisdictions and made the comparisons. The ILO has not reviewed or endorsed this work. For some profiles the law field cites a proposal or omits a legal provision. Read the source text before relying on any age.

**US Department of Labor.** [Selection and transcription notes](https://mycroftroark.github.io/youth-rights-index/work-ages.html) accompany `work-ages.csv`. The supplementary table uses all 167 comparisons. The numeric comparison here distinguishes open categories from exact ages. The original file groups them together.

**WORLD Policy Analysis Center.** The October 2016 public maps cover [employment including parental permission](https://www.worldpolicycenter.org/policies/what-is-the-minimum-age-for-admission-to-employment), [light work](https://www.worldpolicycenter.org/policies/what-is-the-minimum-age-for-light-work) and [hours on a school day at 16](https://www.worldpolicycenter.org/policies/how-many-hours-are-16-year-olds-legally-protected-from-working-on-a-school-day). The February 2026 [schooling comparison](https://www.worldpolicycenter.org/policies/do-national-policies-laws-or-constitutions-make-education-compulsory) covers compulsory education guarantees. The references match 147, 51, 151 and 150 existing workbook labels respectively. Follow each link to compare the jurisdiction and map legend. The hours measure in the index concerns an ordinary working day for older youth outside class time. A school-day category cannot settle that question. The source data remain with WORLD.

**Other comparisons.** Reports from the EU Agency for Fundamental Rights on [passports and travel](https://fra.europa.eu/en/publication/2017/mapping-minimum-age-requirements/applying-passport), [treatment](https://fra.europa.eu/en/publication/2017/mapping-minimum-age-requirements-concerning-rights-child-eu/consenting-medical-treatment-without-parental-consent), [confidential advice](https://fra.europa.eu/en/publication/2017/mapping-minimum-age-requirements-concerning-rights-child-eu/seeking-medical-advice-without-parental-involvement) and [civil proceedings](https://fra.europa.eu/en/content/age-which-child-plaintiff-can-bring-civil-case-court-their-own) address distinct rights. [Age Matters](https://www.agemattersnow.org/) includes [flags and exceptions](https://www.agemattersnow.org/methodology/#notation). The [CRIN country reports](https://home.crin.org/issues/access-to-justice/country-reports) are historical. See the [collection dates](https://home.crin.org/issues/access-to-justice/access-for-children-data-and-methodology). For [OHADA members](https://www.ohada.org/presentation-generale/), check [Uniform Act on General Commercial Law, Article 7](https://www.ohada.org/wp-content/uploads/2016/05/4.pdf#page=6) and the applicable national rules on emancipation.

`legal-notes.csv` retains the manually reviewed notes and the grade they describe. `additional-sources.csv` contains six longer notes presented in the browser. The 16 earlier records were identified by inspecting older field names and are explicitly paired with workbook rows in the script. The original lookup stays narrow so it can be repeated without subjective matching.
