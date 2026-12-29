# Youth Rights Index 2026.2

Higher scores indicate greater independent choice on a scale from zero to ten. This edition reproduces the youth model in Global Liberty Index 2026.2. The release year does not imply every observation dates to 2026.


The same calculation is used in the Global and standalone Youth Rights workbooks. At the release defaults, a detailed legal component receives 70% of the final score and the original eight-core component receives 30%, when sufficient legal evidence exists. A minimum of three scored legal facets with positive weights is required. If the threshold is not met or legal coverage is zero, the original core score supplies the final score. The final youth score requires a numeric core score and is rounded to three decimals. The overall legal allocation is not reduced merely because some legal facets are missing; the usable legal weights are renormalized within their own component.

### Original eight-core component

| Pillar | Core weight | Inputs and internal weights |
|---|---:|---|
| Employment autonomy | 15% | Employment minimum age; curved scale |
| Schooling autonomy | 25% | Compulsory schooling years 85%; home education 15% |
| Civil capacity | 58% | Majority 45%; consent age 35%; driving 12%; drinking 8% |
| Voting autonomy | 2% | Voting age |

The employment scale is 10 × (1 − (age / 18)^1.5) within the modeled bounds. Other age and year measures use fixed best/worst anchors, not sample extremes. Settings records the anchors: compulsory schooling 0–15 years, majority 14–22, consent age 12–20, driving 14–20, drinking 16–23, voting 16–22.

Home education categories map to 10, 5, 2, 1 or 0 (freely permitted, regulated, exceptional, severely restricted, prohibited); unknown is excluded. Home education coverage is 130/184 (70.65%); the remaining 54 are blank.

The home education rubric uses these distinctions. Ordinary home instruction without material approval or oversight is 10; an ordinary regulated route is 5; restricted exceptional routes are 2 (or 1 where severely restricted); a compulsory institutional-enrollment duty without an identified elective family-instruction route is 0 where sufficiently established. A school-provided medical home instruction program is not an elective family-led route. General discretionary exemption provisions alone are not taken as proof of a lawful home-education route. Contradictory or inadequate evidence remains blank. The category scale is coarse, including for devolved or mixed national regimes; some legacy and provisional classifications have not been individually reverified. The accompanying GLI_Homeschooling_2026.csv consolidates the final classifications, reviewed evidence, source notes and unresolved cases. Secondary statutory reviews include Homeschool Map (https://homeschoolmap.org/) and HSLDA (https://hslda.org/); Global Liberty Index assigns its own categories. Source scope and provisional interpretations appear in Youth Rights column S. Mixed legal regimes and country-specific scope adjustments are documented in the workbook. France and Switzerland are classified as exceptional (2) to align with other restricted access routes; Switzerland has substantial cantonal variation. Papua New Guinea has zero compulsory schooling years under the reviewed national framework (government and ILO sources cited in the workbook); its provisional home-education grade of 10 remains unchanged. Conditional educational duties or obligations for already-enrolled pupils are separate from compulsory school enrollment. These are legal indicators, not judgments that every activity is safe, advisable or suitable at every age.

### Detailed legal component (24 facets)

The release weight for Digital Autonomy is 20% of legal weight, or 14% of the full Youth Rights score at complete coverage. The other 23 facets retain their relative weights, scaled proportionally to a combined 80%. The following weights are percentages of the legal component, rounded for display only. Exact inputs are in Settings rows 93–116.

| Facet | Legal weight (%) |
|---|---:|
| Light-work minimum age | 0.9843 |
| Apprenticeship entry age | 0.9843 |
| Restricted-work minimum | 0.7383 |
| General contract capacity | 5.9061 |
| Employment/service contracts | 3.6913 |
| Work-entry threshold, including authorized employment | 0.9843 |
| Ordinary daily hours in youth employment | 0.9843 |
| Business formation and trade | 5.1678 |
| Control of earnings | 5.1678 |
| Bank accounts and payments | 2.9530 |
| Transfer/dispose of property | 5.1678 |
| Borrowing and credit | 2.9530 |
| Residential leases | 2.9530 |
| Independent residence | 5.9061 |
| Freedom from curfews (all ages included) | 4.9217 |
| Passport and travel consent | 3.6913 |
| Contest guardianship | 5.1678 |
| Self-directed schooling / exit | 3.6913 |
| Medical consent and refusal | 3.6913 |
| Medical data confidentiality | 2.9530 |
| Civil litigation standing | 5.1678 |
| Digital autonomy and online expression | 20.0000 |
| Enforcement of enrolled attendance | 2.6461 |
| Independent supervision at home and in public | 3.5281 |

Direct age-based facets use the applicable fixed-age benchmark (often 10 × (18 − age) / 18), while qualitative facets use legal scope, independence, exceptions, third-party permission and documented comparators. Where an otherwise equivalent unrestricted right has an identifiable age-based benchmark, an additional substantive restriction must score below it. The workbook's Youth Method sheet gives the specific anchors and qualifications for each facet; an age of majority alone is not evidence of every legal capacity. The work-entry facet is a minimum-age proxy, not a finding of absence of guardian veto. Qualitative bands are descriptive and are not a substitute for a comparable age benchmark.

**Matched legal tests.** Compare the same act, age, scope, place, enforcement and decision-maker. A general independent entitlement at age 16 has an age-only service-contract benchmark of 1.111. The Netherlands meets that benchmark. Portugal’s legal-representative objection reduces the comparable grade to 0.889. Permission to take a job and independent authority to bind oneself are distinct measures. Age-only grades record a threshold, so they do not resolve all differences in permission conditions. Never award the independent benchmark merely for a signature subject to a veto. A narrower entitlement needs an evidence-based lower comparator. If none is defensible, retain the finding and omit the grade.

**Employment review.** The core uses a curved age scale. LIGHT and WORKPERMIT use the linear age scale. A narrow family, artistic or vocational exception cannot establish general unrestricted employment. When ordinary employment is allowed and no general earlier light route exists, its floor applies to light duties too. A permission without a measurable threshold can remain unscored. In The Gambia and Libya the detailed entry measure captures a documented limited route at 16 while the core general threshold is 18. Pakistan's core uses the ILO comparator of 14, with provincial divergence flagged and two detailed ages withdrawn.

The hours measure uses the documented ordinary daily maximum for older youth outside class time. At least eight hours receives 9, six to under eight receives 6, three to under six receives 3, and shorter or exceptional-only routes receive 1. Weekly limits, school terms and sector rules can differ. It measures one feature of the law.

Digital Autonomy measures restrictions on independent online accounts and publication, open websites, messaging, services, applications and related data access. The hidden Youth Digital Model preserves its functional and age/scope calculations. It assesses documented restrictions on access, not popularity or time spent online.

The attendance and supervision model uses equal weights across ages 0–17 in its age-and-activity calculations. Truancy concerns enforceable attendance or the documented conditional compulsory-enrollment proxy; ordinary daytime movement and home-alone supervision are separate activities sharing one supervision facet equally. Partial geography retains only the verified share of the activity's weight, using matched nominal GDP where available, with explicitly documented exceptions. Activity-mode scope weights are not estimated probabilities of behavior. Uncovered geography remains unknown. General harm or neglect laws alone do not establish a blanket minimum age for ordinary independence. Night travel is addressed by curfew, not ordinary daytime movement.

For legal observation j, let q_j be its usable evidence share (1 for fully scored ordinary facets, 0 for absent inputs, and the recorded geographic fraction for activities). The weighted legal coverage is C = sum(w_j q_j). Subject to the facet threshold, the legal contribution to the final score is 0.70 × sum(w_j q_j x_j) / C. The final score adds 0.30 × the core score. Home alone and daytime movement use half of the supervision weight each; both together count as one facet. In the revised web data, 4,201 of 4,416 legal facet slots have a numeric score in at least one activity, while mean weighted coverage is 94.70%. These are different measures.

The [original 2026.2 tables](https://doi.org/10.5281/zenodo.25167772) covered 4,196 of 4,416 slots and 94.55% of legal weight on average. Five additional earnings findings cover Burkina Faso, Fiji, Luxembourg, Papua New Guinea and Saint Vincent and the Grenadines. The [source download](https://mycroftroark.github.io/youth-rights-index/evidence.zip) includes both scores for each activity and a coverage comparison by jurisdiction.

The [source browser](https://mycroftroark.github.io/youth-rights-index/sources.html) and evidence download match the jurisdiction and either the facet code or full activity name in supporting records. Of 456 scored rows with related links alone, 338 match by code and 118 more by name. Links help readers check a grade. Their number has no effect on the score. [Isolate the effects of the five new earnings grades](https://mycroftroark.github.io/youth-rights-index/earnings.html).

On 29 December 2026 UTC the [first review](revision.csv) applied the existing rules to Albania’s six-hour maximum, Hungary’s conditional residence route at 16 and Uzbekistan’s light-work threshold of 15. Uzbekistan’s work-entry grade remains 1.111 because the same statute sets a general threshold of 16. Three grades changed. The five earlier earnings additions remain in place.

The [second review of 29 December](provisions.csv) checks 66 more records. Five grades change because the applicable work age differs. Thirteen use existing grades for comparable conditional rights. One narrows the credit for confidentiality to the service covered. The [review notes](SOURCE_CHECKS.md) give the specific comparators. The statutory thresholds, interpretive proxies and unchanged grades are identified separately. No adjustment is made for the number of links, the language of a source or the date of a comparative survey.

The [supplementary references](SOURCE_CHECKS.md) are separate from the workbook link lookup. They cover all 1,161 scored entries with neither type of link. A match to an older survey category does not establish the current legal position. For example, the WORLD map of work on a school day at 16 addresses a narrower question than the ordinary daily maximum for older youth. Compare the actual provision and its exceptions before using any historical match or reported difference to revise a grade.

Legal classifications without a numerical grade are not automatically treated as scored.


## Scoring narrow legal provisions


A narrow maritime route uses 0.375 times the ordinary age score. Wage allocation means directing pay to a nominated recipient. Receiving pay alone does not qualify. Corporate entry alone uses 0.5, a court or party-led change of custody uses 2, and assisted borrowing uses 1. The source notes identify the scope of each proxy. The proxy grade describes the documented route only. Measured coverage counts a graded facet at its scheduled weight even when the underlying route is narrow.
