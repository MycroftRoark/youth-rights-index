# Youth Rights Index 2026.2

## GLI_Youth_Rights_2026.csv

| Field | Unit / interpretation | Source worksheet column |
|---|---|---|
| iso3 | Identifier (text) | Main C |
| country | Display name (text) | Main B |
| `youth_rank` | Competition rank (integer; 1 = highest) | Rankings (standalone Youth workbook) A |
| `youth_score` | 0–10 score | Youth Rights C |
| `legal_facets_scored` | Count (integer) | Youth Rights E |
| `weighted_legal_coverage` | Fraction 0–1 | Youth Rights F |
| `established_legal_findings` | Count (integer) | Youth Rights D |
| `core_score` | 0–10 score | Youth Rights AH |
| `core_inputs_scored` | Count (integer) | Youth Rights AJ |
| `legal_weighted_contribution` | Contribution in points to the final youth score (0–7 at defaults) | Youth Scores AE |
| `employment_score` | 0–10 score | Youth Rights P |
| `schooling_score` | 0–10 score | Youth Rights V |
| `homeschooling_score` | Score 0–10; blank if unclassified | Youth Rights U |
| `civil_capacity_score` | 0–10 score | Youth Rights AE |
| `voting_score` | 0–10 score | Youth Rights AG |
| `light_work_score` | 0–10 score | Youth Scores C |
| `apprenticeship_score` | 0–10 score | Youth Scores D |
| `restricted_work_score` | 0–10 score | Youth Scores E |
| `general_contract_score` | 0–10 score | Youth Scores F |
| `employment_service_contract_score` | 0–10 score | Youth Scores G |
| `work_entry_score` | 0–10 score | Youth Scores H |
| `working_hours_score` | 0–10 score | Youth Scores I |
| `business_formation_score` | 0–10 score | Youth Scores J |
| `earnings_control_score` | 0–10 score | Youth Scores K |
| `bank_payments_score` | 0–10 score | Youth Scores L |
| `property_disposal_score` | 0–10 score | Youth Scores M |
| `borrowing_credit_score` | 0–10 score | Youth Scores N |
| `residential_lease_score` | 0–10 score | Youth Scores O |
| `independent_residence_score` | 0–10 score | Youth Scores P |
| `curfew_freedom_score` | 0–10 score | Youth Scores Q |
| `passport_travel_score` | 0–10 score | Youth Scores R |
| `contest_guardianship_score` | 0–10 score | Youth Scores S |
| `self_directed_schooling_score` | 0–10 score | Youth Scores T |
| `medical_consent_refusal_score` | 0–10 score | Youth Scores U |
| `medical_confidentiality_score` | 0–10 score | Youth Scores V |
| `civil_litigation_score` | 0–10 score | Youth Scores W |
| `digital_autonomy_score` | 0–10 score | Youth Scores X |
| `truancy_score` | 0–10 score | Youth Scores AA |
| `home_alone_score` | 0–10 score | Youth Scores AB |
| `daytime_movement_score` | 0–10 score | Youth Scores AC |
| `truancy_coverage` | Fraction 0–1 | Youth Scores AF |
| `home_alone_coverage` | Fraction 0–1 | Youth Scores AG |
| `daytime_movement_coverage` | Fraction 0–1 | Youth Scores AH |
| legal_score | Legal model before blending, rounded to three decimals for display | Rankings G |

## GLI_Homeschooling_2026.csv

Final consolidated home-education evidence snapshot; historical stage ledgers are not part of the public release.

| Field | Unit / interpretation | Source |
|---|---|---|
| `iso3` | Identifier (text) | Youth Rights B |
| `country` | Display name (text) | Youth Rights A |
| `homeschooling_category` | Categorical legal classification, including Unknown | Youth Rights T |
| `homeschooling_score` | 0, 1, 2, 5 or 10; blank means unclassified | Youth Rights U |
| `compulsory_school_years` | Years of legally compulsory schooling; blank if unavailable | Youth Rights Q |
| `source_note` | Current workbook source and scope note | Youth Rights S |
| `review_finding` | Latest relevant targeted review finding and caveats, if available | Consolidated research records |
| `source_urls` | Links extracted from the current note and relevant review evidence; pipe separated, may be blank | Current source notes and research records |
| `evidence_status` | Review disposition; not a quantitative confidence grade | Consolidated research records |

The file records classifications and evidence, not an additional index component. Some legacy entries lack dedicated source URLs or independently reverified findings.


### GLI_Youth_Core_2026.csv

One row per ISO3. `employment_age`, `majority_age`, `consent_age`, `driving_age`, `purchase_age` and `voting_age` use years. `school_years` gives compulsory duration. `school_years_score`, `majority_score`, `consent_score`, `driving_score` and `purchase_score` are 0–10. `home_category` is the workbook classification. `purchase_regime` is blank for the ordinary age rule, RETAIL_BAN for zero, NO_AGE_MINIMUM for ten, MIXED for the documented `mixed_purchase_score`, and MIXED_UNRESOLVED or UNVERIFIED for unresolved observations. `core_rank` ranks the eight-input aggregate. See Youth Rights columns O to AI and AS to AT. A legal threshold is an index input, not advice about any individual case.

### GLI_Youth_Legal_2026.csv

4,600 rows. Use `iso3`, `facet_code` and `activity` together as key. The 24 codes correspond to Settings A93 to A116. SUPERVISION has separate home and daytime rows. `score` is 0–10 or blank. `nominal_weight` is the fraction before coverage, splitting supervision equally. `coverage` is one, zero or a fractional geographic share. `effective_weight` normalizes nominal weight times coverage within each country. `points_in_youth` equals 0.70 times the score times its effective weight. These contributions sum to the legal contribution in the Youth table. Unscored rows have zero effective weight and blank points.

`score_cell` addresses Youth Scores. `source_sheet` and `source_row` locate the principal record at the saved sort order. `source_urls` lists extracted links from selected locator and narrative fields, separated by a vertical bar. The literal workbook citation controls if punctuation, a redirected link or an encoded URL complicates extraction. A missing URL can coexist with a named statute or a supplementary record. The 4,048 current classifications, supplementary notes, activity data and digital records remain in both workbooks.

### source-index-2026.2.csv

This companion table follows all 4,600 legal observations in the revised rankings. Join it to GLI_Youth_Legal_2026.csv on `score_cell` in this edition. Cells move between editions. For comparisons over time, use the three-part legal observation key above. The [source browser](https://mycroftroark.github.io/youth-rights-index/sources.html) joins the tables and adds country and a link to the full Global Liberty Index record.

- `note_cell` points to the finding within the specified sheet. Youth Sources uses F. Youth Digital Model uses O. Attendance and Care uses N for attendance or home, O for daytime and J when the activity note is blank. An empty note cell means no finding was located in those fields. Check the original workbook in its saved order.
- `link_status` is direct if the original legal CSV lists a URL, related if only the lookup below yielded a URL, and none otherwise. Unscored observations can have links. A blank score indicates an unscored record. Zero is numeric.
- `supporting_cells` and `supporting_urls` are parallel lists separated by a vertical bar with a space on each side. Each URL retains its cell in Youth Sources, repeated when that cell contains several links. The lookup checks column L of “Supporting legal source” rows for ordinary Youth Sources classifications with the same ISO3 and either the exact facet code in C or the full activity name in C or D ignoring letter case. Other notes, inferred aliases and historical adjustments fall outside this lookup.
- `same_finding_cells` lists supporting URL cells whose row reproduces the entire classification finding in F exactly. The 4,380 scored records include 2,763 with direct URLs and 456 with related links alone, of which 182 have a verbatim finding. The remaining 1,161 have no URL under either rule. Notes can still identify a statute. Neither a link nor a repeated finding establishes independent confirmation.

Run `python build_sources.py` with Python 3 and `openpyxl` to verify the three inputs against the pinned hashes, check every score and principal locator, recompute coverage and rebuild the source index. Preserve original line endings.

### Supplementary evidence

[revision.csv](revision.csv) records four decisions from 29 December 2026 UTC. Join by `score_cell`. `previous_score` refers to the preceding web data. In `evidence.csv`, `original_score` refers to the earlier Zenodo study inputs.

[provisions.csv](provisions.csv) covers the second review of 29 December. Join on the score cell. The preceding web grade follows the four decisions in revision.csv. The revised score is the current value. Each decision identifies its authority, application, limits, previous link status and up to three URLs. The first two references are the current principal links. The optional additional check can point to earlier rules, comparators or guidance. A short earlier label is preserved where it is needed for a dated comparison. Some source fields state explicit limits on applicability. A direct URL identifies a workbook location and does not imply an unqualified legal finding.

[source-checks.csv](source-checks.csv) contains 1,579 reference rows for 1,258 observations. Join by `score_cell` within the revised edition, allowing multiple references per cell. The keys `iso3`, `facet_code` and `source_row` make the join checkable. Each record identifies the source, label, result, recorded and reported values where available, a scope note and up to two links. The original `link_status` excludes these references. See [comparison rules](SOURCE_CHECKS.md) for the source categories, limitations and browser export fields.

[ilo-ages.csv](ilo-ages.csv) preserves the four reported work-age fields for 177 matched country profiles. [legal-notes.csv](legal-notes.csv) records individual readings and the score cell and grade they address. Run `python source_checks.py` in the repository or the extracted evidence download to reproduce the comparisons.

[additional-sources.csv](additional-sources.csv) contains six supplementary checks on records without a link in the workbook lookup. Join by score cell in the revised 2026.2 workbook. The finding and scope fields give the supplementary analysis. Each numbered authority is paired with its corresponding link. The published grade remains the original value. The source reader also includes these notes in the comparison fields.
