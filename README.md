# clientprojects
Client Project Data and Materials

This package documents the analysis steps and contains the Python scripts used to reproduce the quantitative and qualitative analyses for the project. The README explains data inputs, processing steps, mapping rules, statistical tests, and output files produced in the working directory by earlier analysis runs.

**Important note:** Some earlier interactive runs in this session experienced execution interruptions. The scripts included here are complete, runnable reproductions of the logic used (with the same mapping rules, bootstrap defaults, and random seed). Run them in a Python 3.9+ environment with the listed dependencies. They operate on the CSVs and transcript text files you uploaded (paths documented below).

---
## Folder layout used by the scripts (expected input locations)

Place your original survey CSV exports and transcript text files in the following locations (or update the paths in the scripts):
- `/mnt/data/presurvey year1.csv`
- `/mnt/data/presurveyyear2.csv`
- `/mnt/data/postsurveyyear1.csv`
- `/mnt/data/postsurveyyear2.csv`
- `/mnt/data/focus.wav.txt`
- `/mnt/data/focus25.wav.txt`
- `/mnt/data/quotes_table_keyword_assisted.csv` (if available)

The scripts will write outputs to these directories if they exist (or create them):
- `/mnt/data/recomputed_1to6_conditional/`
- `/mnt/data/final_analysis_package/`
- `/mnt/data/qual_results/`

---
## Requirements / dependencies

Install with pip:
```
pip install pandas numpy scipy scikit-learn
```

Recommended Python: 3.9 or newer.

---
## Overview of analyses

### Quantitative analysis (`quantitative_analysis.py`)
Main steps implemented:
1. **Load survey CSVs**: robust CSV reading (handles Qualtrics exports with header rows that include question text). The script standardizes column names and attempts to find `ResponseId` for pairing. If `ResponseId` is missing, synthetic IDs are created (note: pairing will not be valid across files then).
2. **Scale detection & mapping**: textual Likert responses are detected (e.g., "Strongly Disagree ... Strongly Agree" or "Not at all true ... Exactly true") and mapped to numeric 1--6 responses. Mapping functions are provided for both scale families.
3. **Item -> construct mapping**: maps QIDs to constructs (Enjoyment, Motivation, Self-Efficacy) using QID lists in the script. Reverse-coded items are reverse-coded by `7 - x` (since 6-point scale).
4. **Composite computation**: respondent-level composite = mean of items for each construct; a minimum of two valid items required to compute a composite.
5. **Descriptive statistics & CIs**: compute means, SDs, and 95% t-based CIs for each composite by cohort/timepoint.
6. **Inferential tests**:
   - Between-cohort: Welch two-sample t-test (unequal variances) and Mann–Whitney U for robustness.
   - Within-cohort: paired t-test and Wilcoxon where ResponseId pairing is available and counts match; otherwise Welch independent test.
7. **Effect sizes**: Cohen's d computed for independent contrasts (Year2 − Year1), plus bootstrap percentile CIs for Cohen's d (default 5000 resamples, seed = 12345).
8. **Internal consistency**: Cronbach's alpha (basic) and McDonald's ω computed where item-level data were sufficient. Omega uses eigen-decomposition of the item correlation matrix and the common-factor approximation (as in the session code).
9. **Pairing & audit**: matches pre/post by `ResponseId` where present; outputs paired test results, notes where pairing not possible.
10. **Outputs**: CSV composites, `inferential_tests_results.json`, `ci_results_1to6.json`, `boot_d_results.json`, `mcdonald_omega.json`, and LaTeX table snippets (optional).

Caveats:
- Small sample sizes: some Cronbach α estimates are unstable and may exceed 1; McDonald's ω is provided as a more stable alternative where possible.
- The mapping of QIDs is critical; the script includes the mapping used in this project and writes an audit CSV of QID→item text discovered in each CSV file.

### Qualitative analysis (`qualitative_analysis.py`)
Main steps implemented:
1. **Load transcripts and open-ended responses**: reads Whisper-generated transcript `.txt` files and open-ended response columns from survey exports.
2. **Keyword-assisted coding**: a codebook of theme→keywords is applied to extract candidate segments and map them to themes and constructs (enjoyment, motivation, self-efficacy).
3. **Prompt removal heuristics**: lines likely to be moderator prompts (question words at line start, short question-like lines, presence of "Moderator" or "Q:") are flagged and removed from the analyzed quote set.
4. **Filtering and representative quotes**: generates `filtered_quotes_final.csv` (candidate quotes after prompt removal) and `top_filtered_quotes.md` (top 5 example quotes per theme).
5. **Outputs**: `all_quotes_with_codes.csv`, `filtered_quotes_final.csv`, `theme_counts_extracted.csv`, `codebook_keyword_assisted.csv`, and a LaTeX snippet `qualitative_results_snippet.tex` describing methods.

Caveats:
- This is an automated pass to accelerate coding. Manual validation is recommended: review `filtered_quotes_final.csv` and accept/reject per-theme for publication use.

---
## How to run

From the folder containing these scripts, run:

```
python quantitative_analysis.py
python qualitative_analysis.py
```

Both scripts create output directories and write JSON/CSV/LaTeX files for audit and manuscript insertion. Look in `/mnt/data/final_analysis_package/` and `/mnt/data/qual_results/` for outputs.

---
## Random seeds and reproducibility

- Bootstrap seed: 12345 (pseudo-random generator). You can change the seed in the script `BOOTSTRAP_SEED` variable.
- Number of bootstrap iterations default: 5000. Reduce for faster runs (less accurate) or increase for more stable intervals (longer runtime).

---
## Files included in this package

- `quantitative_analysis.py` — script implementing the quantitative pipeline (composites, tests, bootstrap CIs, omega).
- `qualitative_analysis.py` — script implementing the qualitative keyword-assisted coding and prompt-filtering.
- `README.md` — this file.

---
## Contact / provenance notes

These scripts were used to reproduce the analyses performed in this session. Some interactive runs in the session were interrupted; the scripts include robust parsing and logging so they can be re-run end-to-end to reproduce the CSV/JSON outputs included in the reproducibility ZIPs in `/mnt/data`.
