# Shortcut Learning and Race Encoding in Chest X-ray Models

Course project for AI in Healthcare (UT Austin MSAI, Fall 2026). Do chest X-ray classifiers rely on shortcuts
(view position, support devices) and encode patient race, and can mitigation reduce subgroup gaps?

## Data
MIMIC-CXR-JPG + MIMIC-IV (PhysioNet, credentialed access). **No data or images are in this repo** and none may be
shared (PhysioNet DUA). To reproduce you need your own credentialed access and a Google Cloud billing project
(set `PROJECT_ID` in notebook 01).

## Notebooks (run in Colab, in order)
1. `code/notebooks/01_cohort_and_download.ipynb`: BigQuery cohort build, one-time image download, 256x256 packing.
2. `code/notebooks/02_explore_and_split.ipynb`: demographics/confound analysis, metadata-only race baseline, patient-level split.
3. Baseline, probes, mitigation notebooks: in progress.

## Figures
`figures/workflow_v1.png|pdf` (source: `code/figures/make_workflow_figure.py`).

Report, slides, and video links will be added here at submission.
