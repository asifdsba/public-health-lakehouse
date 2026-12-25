# Audit protocol (DRAFT): How is COPD defined in NHANES studies?

Version 0.1. Freeze and register (e.g. on OSF) before the formal search.

## Question
How consistently do published studies using NHANES 2013-2018 define self-reported COPD,
and how well is the definition reported?

## Disclosure
A pilot look at 11 papers (from web search results, not full text) preceded this protocol.
The pipeline's prevalence comparison was also run before it.

## Search
Database: PubMed (add Scopus if available). Record the search date and hit count.

    (NHANES[tiab] OR "National Health and Nutrition Examination Survey"[tiab])
    AND (COPD[tiab] OR "chronic obstructive pulmonary disease"[tiab]
         OR "Pulmonary Disease, Chronic Obstructive"[Mesh])
    AND 2015/01/01:2026/12/31[dp]

## Inclusion
- Original, peer-reviewed research in English
- Uses at least one NHANES cycle from 2013-2014, 2015-2016 or 2017-2018
- COPD (self-reported) is an outcome, exposure or population-defining variable

## Exclusion
- Reviews, editorials, abstracts only, preprints
- COPD defined only by spirometry or mortality codes
- Only pre-2013 or post-2018 cycles

## Screening
Two reviewers, independently: title/abstract, then full text. Resolve disagreements by
discussion. Report agreement (Cohen's kappa) and a PRISMA flow diagram.
If only one reviewer is available, a second person re-checks a random 20%.

## Sampling
Decide before screening: all eligible papers, or a random sample (e.g. 100) with a fixed
random seed if there are too many.

## Data extraction (one row per paper)
- ID: PMID, year, journal
- Cycles used, age range, sample size
- COPD variables: MCQ160G, MCQ160K, MCQ160O, other (medication, ICD, spirometry)
- Category: any of G/K/O | O only | G/K only | other | unclear
- Do the text and the variable codes agree? (yes / no / not checkable)
- Is the definition reproducible from the paper and supplement? (yes / no)
- Survey weights and design used? (yes / partly / no / unclear)
- Sensitivity analysis on the definition? (yes / no)
- Main reported estimate (for later replication)
- Quoted location (page or section) supporting each entry

## Analysis
- Proportion of papers in each category, with 95% confidence intervals
- Proportion with text-code mismatch and with unclear definitions
- Replication: choose 3-5 papers by a rule fixed in advance (e.g. random draw among those
  with enough detail). Reproduce the main estimate, then change only the COPD definition.
  Report estimates, intervals and whether the conclusion changes.

## Interpretation rule
A narrower definition is not automatically an error: it may suit the study's aim.
Call it an error only when the paper's stated definition and its variables disagree.
