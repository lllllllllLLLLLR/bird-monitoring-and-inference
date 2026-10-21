# Statistical Inference Labs — MLE, CI & Hypothesis Testing

Notebook solutions for the **Applied Statistics** M1 course — random variables, Gaussian confidence intervals, maximum-likelihood estimation, hypothesis testing, and a group final project on cleaning + modelling an indicators dataset.

## Highlights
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
pj1-tp1/                  Kaggle-style TP1 notebook + TP1.py
final-project/
  data-cleaning/          main.ipynb + indicator_functions.py
  sections-2-3/           main.ipynb + Report.ipynb + indicator_functions.py
subjects/                 Worked exercise notebooks (easy/ subfolder)
```

## Notes
- Coursework / lab exercises for the Applied Statistics M1 course at Université Paris-Saclay.
- The final project was done in a small group; notebooks and helper code are committed as-is.
- `pj1-tp1/` expects the `learntools` package (Kaggle Learn) which is not redistributed here; the notebook cells can still be read as solutions.
- `lifetimes.txt` is a small sample dataset shipped with the lab.
- Excluded: lecture / exercise PDFs, the final-project Excel data files, the `.zip` archive, and the downloaded `learntools/` package.
