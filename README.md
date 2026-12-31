# Youth Rights Index 2026.2

When can young people work, keep their pay, choose how they learn or sign a lease independently? The Youth Rights Index compares 184 jurisdictions using 24 legal facets and eight core inputs. The dataset includes scores, ranks, coverage, legal observations, core inputs, home education classifications and a formula workbook.

[Explore the rankings](https://mycroftroark.github.io/youth-rights-index/) · [Trace a legal score](https://mycroftroark.github.io/youth-rights-index/sources.html) · [Scoring rules](METHODOLOGY.md) · [Data dictionary](DATA_DICTIONARY.md)

[What the age of majority misses](https://mycroftroark.github.io/youth-rights-index/age-of-majority.html) In 550 of 648 pairs with the same age of majority and employment contract grade, control of earnings scored differently. [Compare the records](https://mycroftroark.github.io/youth-rights-index/age-of-majority.html#age-compare), [read the paper](https://mycroftroark.github.io/youth-rights-index/age-of-majority.pdf), [cite it](https://doi.org/10.5281/zenodo.25825653) or [reproduce the results](https://mycroftroark.github.io/youth-rights-index/age-of-majority.zip).

[Does economic freedom go hand in hand with youth rights?](https://mycroftroark.github.io/youth-rights-index/economic-freedom.html) Compare the two rankings in 184 jurisdictions or [download the paired scores and coverage](https://mycroftroark.github.io/youth-rights-index/freedom-and-youth.csv). [Run the analysis in Colab](https://colab.research.google.com/github/MycroftRoark/youth-rights-index/blob/main/freedom-and-youth.ipynb).

[How much can one indicator change a ranking?](https://mycroftroark.github.io/youth-rights-index/rank-sensitivity.html) Leave out one measure for all 184 jurisdictions. Explore 32 Youth Rights Index tests and 60 Global Liberty Index tests, [download the 16,928 results](https://mycroftroark.github.io/youth-rights-index/rank-sensitivity.csv) or [get the offline explorer and replication files](https://mycroftroark.github.io/youth-rights-index/rank-sensitivity.zip). These simulations leave the published rankings unchanged.

[Who stays ahead?](https://mycroftroark.github.io/youth-rights-index/who-stays-ahead.html) Try several weight changes at once. In the youth index, the UK and South Africa switch places when the comparison uses only shared inputs, across all 6,561 settings in the ±20% grid. [See the 521 pairs with opposite leaders](https://mycroftroark.github.io/youth-rights-index/opposite-leaders-20.csv) or [download the study, eight tables and code](https://mycroftroark.github.io/youth-rights-index/who-stays-ahead.zip).

[Where do children live in the rankings?](https://mycroftroark.github.io/youth-rights-index/population.html) Count children in each quarter of the ranking using UN population projections.

[How do five missing scores move 83 ranks?](https://mycroftroark.github.io/youth-rights-index/earnings.html) Switch each new earnings finding on or off and compare all 184 ranks. [Download the inputs, comparison and Python code](https://mycroftroark.github.io/youth-rights-index/earnings.zip).

## Sources and coverage

The [latest web tables](https://mycroftroark.github.io/youth-rights-index/YRI_2026.2.zip) cover **4,201 of 4,416** legal facets with **94.70%** mean weighted coverage. The [original Zenodo release](https://doi.org/10.5281/zenodo.25167772) covered 4,196 of 4,416 and 94.55%. Five additional observations cover control of earnings.

The [first review of 29 December](revision.csv) changed three grades from the [previous web tables](https://github.com/MycroftRoark/youth-rights-index/blob/b133d690d91677455489837ee7e96ba287bd6adc/YRI_2026.2.zip) and adds a statutory citation to a fourth. It affected 14 youth ranks. The research exercises above use their original inputs. The population and earnings studies compare the archived release to the web tables of 27 December.

The [second review of 29 December 2026 UTC](provisions.csv) covers [66 more records](https://mycroftroark.github.io/youth-rights-index/sources.html?status=provisions) in ten jurisdictions. [Nineteen grades changed](https://mycroftroark.github.io/youth-rights-index/sources.html?status=adjusted) relative to the [preceding web tables](https://github.com/MycroftRoark/youth-rights-index/blob/005e0f381df33a54325631a98162b18aeee05860/YRI_2026.2.zip), affecting 39 Youth ranks. Coverage stays the same. The [review notes](SOURCE_CHECKS.md) explain the age rules, exceptions and comparator choices.

[Download the evidence](https://mycroftroark.github.io/youth-rights-index/evidence.zip) to trace each score to its workbook row, check related records and compare the two snapshots. A related link can refer to an exception or a previous decision. Run `python check_evidence.py` in a checkout to recompute both coverage figures. [Compare 167 working ages with the US Department of Labor reports](https://mycroftroark.github.io/youth-rights-index/work-ages.html).

The [source browser](https://mycroftroark.github.io/youth-rights-index/sources.html) and evidence download use the same records. Join [the source index](source-index-2026.2.csv) to the legal table by score cell within the revised edition.

All 1,161 scored observations missing links in both workbook lookups have a [separate reference or comparison](SOURCE_CHECKS.md). The [comparison table](source-checks.csv) contains 1,579 rows for 1,258 observations, including three unscored cases. Look at [findings under review](https://mycroftroark.github.io/youth-rights-index/sources.html?status=review) and [51 differences in working ages](https://mycroftroark.github.io/youth-rights-index/sources.html?status=different) before interpreting close comparisons. An age difference alone does not determine the grade.

Start with GLI_Youth_Rights_2026.csv. Join the core, legal and homeschooling tables by ISO3. Preserve blanks as unknown. A zero records a scored restriction. Use weighted legal coverage alongside rank, especially for close comparisons. Coverage measures the share of legal weight observed. It does not measure confidence.

The files retain their original GLI names for reproducibility. The rankings and underlying data match the [Global Liberty Index tables](https://mycroftroark.github.io/global-liberty-index/youth.html). Youth rights contribute 10% of the GLI at full coverage.

For a specific score, cite the relevant table and cell. [Dated dataset and workbook](https://raw.githubusercontent.com/MycroftRoark/youth-rights-index/30371f1f33f8ba97d003aba9dbbe58dcb70370e6/YRI_2026.2.zip) · [BibTeX](YRI_2026.2_2026-12-29.bib).

Global Liberty Index (2026). Youth Rights Index 2026 — Legal Autonomy in 184 Jurisdictions (Version 2026.2-20261229) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25825816

See RIGHTS.md for the parent release's source acknowledgements. CC BY 4.0 applies to original material. Verify integrity with sha256sum -c SHA256SUMS.txt.
