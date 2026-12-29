# Youth Rights Index 2026.2

When can young people work, keep their pay, choose how they learn or sign a lease independently? The Youth Rights Index compares 184 jurisdictions using 24 legal facets and eight core inputs. The dataset includes scores, ranks, coverage, legal observations, core inputs, home education classifications and a formula workbook.

[Explore the rankings](https://mycroftroark.github.io/youth-rights-index/) · [Trace a legal score](https://mycroftroark.github.io/youth-rights-index/sources.html) · [Scoring rules](METHODOLOGY.md) · [Data dictionary](DATA_DICTIONARY.md)

[Does economic freedom go hand in hand with youth rights?](https://mycroftroark.github.io/youth-rights-index/economic-freedom.html) Compare the two rankings in 184 jurisdictions or [download the paired scores and coverage](https://mycroftroark.github.io/youth-rights-index/freedom-and-youth.csv). [Run the analysis in Colab](https://colab.research.google.com/github/MycroftRoark/youth-rights-index/blob/main/freedom-and-youth.ipynb).

[How much can one indicator change a ranking?](https://mycroftroark.github.io/youth-rights-index/rank-sensitivity.html) Leave out one measure for all 184 jurisdictions. Explore 32 Youth Rights Index tests and 60 Global Liberty Index tests, [download the 16,928 results](https://mycroftroark.github.io/youth-rights-index/rank-sensitivity.csv) or [get the offline explorer and replication files](https://mycroftroark.github.io/youth-rights-index/rank-sensitivity.zip). These simulations leave the published rankings unchanged.

[Who stays ahead?](https://mycroftroark.github.io/youth-rights-index/who-stays-ahead.html) Try several weight changes at once. In the youth index, the UK and South Africa switch places when the comparison uses only shared inputs, across all 6,561 settings in the ±20% grid. [See the 521 pairs with opposite leaders](https://mycroftroark.github.io/youth-rights-index/opposite-leaders-20.csv) or [download the study, eight tables and code](https://mycroftroark.github.io/youth-rights-index/who-stays-ahead.zip).

[Where do children live in the rankings?](https://mycroftroark.github.io/youth-rights-index/population.html) Count children in each quarter of the ranking using UN population projections.

[How do five missing scores move 83 ranks?](https://mycroftroark.github.io/youth-rights-index/earnings.html) Switch each new earnings finding on or off and compare all 184 ranks. [Download the inputs, comparison and Python code](https://mycroftroark.github.io/youth-rights-index/earnings.zip).

## Sources and coverage

The [revised tables](https://github.com/MycroftRoark/youth-rights-index/blob/b133d690d91677455489837ee7e96ba287bd6adc/YRI_2026.2.zip) cover **4,201 of 4,416** legal facets with **94.70%** mean weighted coverage. The [original Zenodo release](https://doi.org/10.5281/zenodo.25167772) covered 4,196 of 4,416 and 94.55%. Five additional observations cover control of earnings.

[Download the evidence](https://mycroftroark.github.io/youth-rights-index/evidence.zip) to trace each score to its workbook row, check related records and compare the two snapshots. A related link can refer to an exception or a previous decision. Run `python check_evidence.py` in a checkout to recompute both coverage figures. [Compare 167 working ages with the US Department of Labor reports](https://mycroftroark.github.io/youth-rights-index/work-ages.html).

The [source browser](https://mycroftroark.github.io/youth-rights-index/sources.html) also checks full activity names. This locates 124 additional records with related links beyond the 346 found using facet codes alone. Join [the source index](source-index-2026.2.csv) to the legal table by score cell within the revised edition.

Start with GLI_Youth_Rights_2026.csv. Join the core, legal and homeschooling tables by ISO3. Preserve blanks as unknown. A zero records a scored restriction. Use weighted legal coverage alongside rank, especially for close comparisons. Coverage measures the share of legal weight observed. It does not measure confidence.

The files retain their original GLI names for reproducibility. The rankings and underlying data match the [Global Liberty Index tables](https://mycroftroark.github.io/global-liberty-index/youth.html). Youth rights contribute 10% of the GLI at full coverage.

Global Liberty Index (2026). Youth Rights Index 2026 — Legal Autonomy in 184 Jurisdictions (Version 2026.2) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25167772

See RIGHTS.md for the parent release's source acknowledgements. CC BY 4.0 applies to original material. Verify integrity with sha256sum -c SHA256SUMS.txt.
