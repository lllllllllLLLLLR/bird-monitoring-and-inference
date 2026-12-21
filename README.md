# Statistical inference and French bird monitoring

A group analysis examines long-term trends and species dynamics in French bird monitoring data. Start with the [analysis report](final-project/sections-2-3/Report.ipynb) and trace its inputs back to the cleaning pipeline. Companion notebooks cover estimation, uncertainty and hypothesis tests.

## Do nominal 95% intervals cover the true parameters?

[Gaussian estimators](subjects/Inference%20Estimators.ipynb) samples independent normal observations in blocks. With 100 observations per trial and 10,000 trials, the Student t interval covered the population mean **95.11%** of the time. The chi-square interval covered the variance **95.16%** of the time. The notebook also compares the variance estimators and percentile bootstrap intervals. These are seeded simulations, separate from the bird monitoring analysis.

## Duration intervals

The second half of [Gaussian confidence intervals](lab1-random-variables/Gaussian%20Confidence%20Intervals.ipynb) runs independently on seeded synthetic durations by default. To analyze an authorized CSV, set `NYC_TAXI_CSV` before starting Jupyter. The analysis reports invalid rows and constructs a Student t interval on log seconds, then exponentiates its endpoints. This estimates a geometric mean under independent lognormal observations. The first section uses the separate survey data.

## Check the probability examples

After installing the requirements, run `python3 pj1-tp1/TP1.py`. This independent implementation replaces a failed download of an external grader. Run the companion notebook from `pj1-tp1/`. The final data examples use R datasets downloaded by statsmodels.

## What’s inside
- **Random variables & MLE** — hand-rolled estimators on the `lifetimes.txt` dataset, Gaussian confidence intervals, and non-parametric estimation.
- **Hypothesis testing lab** — z/t-tests, proportions, chi-squared, Fisher, Mann–Whitney, permutation tests, and multiple-comparison corrections (Bonferroni / Holm / BH).
- **Subject notebooks** — worked exercises on inference estimators, binary classification, and model fitting.
- **Final project (group)** — data-cleaning pipeline (`data-cleaning/`) plus sections 2 & 3 (modelling + `Report.ipynb`) with a shared `indicator_functions.py` helper.

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

## Layout
```
lab1-random-variables/   Random variables, Gaussian CIs, MLE (+ lifetimes.txt sample data)
lab2-hypothesis-testing/ Practical lab notebook + course README/material
pj1-mle/                  MLE / random-variable notebooks (early PJ1)
pj1-tp1/                  Probability notebook and local checks
final-project/
  data-cleaning/          main.ipynb + indicator_functions.py
  sections-2-3/           main.ipynb + Report.ipynb + indicator_functions.py
subjects/                 Worked exercise notebooks (easy/ subfolder)
```

## Notes
- The final project was done in a small group; notebooks and helper code are committed as-is.
- `pj1-tp1/` expects the `learntools` package (Kaggle Learn) which is not redistributed here; the notebook cells can still be read as solutions.
- `lifetimes.txt` is a small sample dataset shipped with the lab.
- Excluded: lecture / exercise PDFs, the final-project Excel data files, the `.zip` archive, and the downloaded `learntools/` package.
