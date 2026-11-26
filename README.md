# BEACON-NILM: cross-building NILM with a leakage-aware house-level benchmark

Code, configuration and results for the paper

> A. Sukkuea, N. K. Tharu and P. Akkajit, "BEACON: A Background-Swap, Event-Gated Network for Cross-Building
> Non-Intrusive Load Monitoring, Evaluated with a Leakage-Aware House-Level Benchmark", *Machine Learning and
> Knowledge Extraction* (MDPI), under review, 2026.

This repository holds the version that accompanies the revised manuscript (revision 2, November 2026),
which replaces the pilot results of the original submission with the full run (16 houses, 3 seeds, 148 runs).

The repository contains the complete benchmark notebook (data loading, BEACON and the baselines seq2point,
Transformer and HI-S2P, split protocols P0–P2, leakage variants L3–L6, ablations, paired statistics and
knowledge-extraction diagnostics), the per-house and per-seed results of all 148 runs, training logs, and the
scripts that reproduce Figures 1–8.

## Contents

```
NILM_BEACON_Benchmark_REFIT.ipynb     Complete benchmark notebook (data loading, BEACON and baselines,
                                      split protocols P0-P2, leakage variants L3-L6, ablations, statistics,
                                      knowledge-extraction diagnostics, figures). Run with QUICK=False to
                                      reproduce the paper (about 18 h on one NVIDIA L4 GPU).
results/config.json                   Exact configuration of the reported run.
results/results_kettle.csv            Per-house, per-seed, per-protocol/variant metrics (all 148 runs).
results/table_main_kettle.csv         Table 3 / Table 7 (16 houses), mean and SD over seeds.
results/table_main_designfree_kettle.csv  Same for the 12 houses not used in the pilot (design-free subset).
results/stats_beacon_pairwise.csv     Paired Wilcoxon tests, Holm-corrected p, bootstrap CIs (Table 4).
results/table_optimism_kettle.csv     Optimism on the error-ratio scale and dF1 (Tables 5-6, Figure 5).
results/table_threshold_eval_kettle.csv  F1 at 1000/1500/2000 W and house-relative threshold (Figure 6).
results/table_raw_kettle.csv          Results without post-processing.
results/table_convergence_kettle.csv  Epochs, selected epoch, early stopping, thresholds, swap fraction.
results/train_log_kettle.csv, history_kettle.csv  Training logs and per-epoch validation/test MAE.
results/knowledge_kettle.csv, saliency_*.csv       Shift sensitivity, house probe, occlusion saliency.
results/house_stats_kettle.csv, channel_map.csv, folds_kettle.csv  Data summary (Table 2), channels, folds.
results/scoring_check_kettle.csv      Full-vs-strided scoring check.
results/figures/                      Figures as produced by the notebook.
figures/                              Figures 1-8 of the revised article (600 dpi PNG).
figure_scripts/make_figs.py           Figures 4-8 from results/*.csv.
figure_scripts/fig1_from_csv.py       Figure 1 from results/fig1_signals_data.csv.
figure_scripts/fig1_extract_gapfree_colab.py  Colab script that selects the gap-free 48-h periods of houses 2-5 from
                                      the REFIT files and writes results/fig1_signals_data.csv.
results/fig1_signals_data.csv         Data of Figure 1 (8 s samples; aggregate and kettle power, W).
figure_scripts/fig_workflow.py, fig_arch.py  Figures 2 and 3 (schematics; use diag.py and overflow.py; run them
                                      from inside figure_scripts/).
```

## Reproducing the results

1. Download the REFIT Electrical Load Measurements (cleaned) dataset and place the CSV files in a folder
   (in Colab: `MyDrive/refit`).
2. Open `NILM_BEACON_Benchmark_REFIT.ipynb` (Google Colab or Jupyter) and run all cells with `QUICK=False`
   (about 18 h on one NVIDIA L4 GPU). `QUICK=True` runs a short smoke test.
3. Regenerate the figures from the saved results:

```bash
python figure_scripts/make_figs.py          # Figures 4-8
python figure_scripts/fig1_from_csv.py      # Figure 1
cd figure_scripts && python fig_workflow.py && python fig_arch.py   # Figures 2 and 3
```

Requirements: see `requirements.txt` (Python 3.10+).

## Data

REFIT Electrical Load Measurements (cleaned), University of Strathclyde,
https://doi.org/10.15129/9ab14b0e-19ac-4279-938f-27f643078cec (CC BY 4.0). The dataset itself is not
redistributed here. Trained weights of the seed-0 models (all models and ablations, split protocols and folds; 44 files, about
365 MB; the models used for the knowledge-extraction diagnostics) are archived on Zenodo together with a snapshot
of this repository; the DOI is given in the Data Availability Statement of the article.

## License

Code: MIT License (see `LICENSE`). Result files: CC BY 4.0.

## Contact

Pensiri Akkajit (corresponding author).
# BEACON-NILM: cross-building NILM with a leakage-aware house-level benchmark

Code, configuration and results for the paper

> A. Sukkuea, N. K. Tharu and P. Akkajit, "BEACON: A Background-Swap, Event-Gated Network for Cross-Building
> Non-Intrusive Load Monitoring, Evaluated with a Leakage-Aware House-Level Benchmark", *Machine Learning and
> Knowledge Extraction* (MDPI), under review, 2026.

This repository holds the version that accompanies the revised manuscript (revision 1, November 2026),
which replaces the pilot results of the original submission with the full run (16 houses, 3 seeds, 148 runs).

The repository contains the complete benchmark notebook (data loading, BEACON and the baselines seq2point,
Transformer and HI-S2P, split protocols P0–P2, leakage variants L3–L6, ablations, paired statistics and
knowledge-extraction diagnostics), the per-house and per-seed results of all 148 runs, training logs, and the
scripts that reproduce Figures 1–8.

## Contents

```
NILM_BEACON_Benchmark_REFIT.ipynb     Complete benchmark notebook (data loading, BEACON and baselines,
                                      split protocols P0-P2, leakage variants L3-L6, ablations, statistics,
                                      knowledge-extraction diagnostics, figures). Run with QUICK=False to
                                      reproduce the paper (about 18 h on one NVIDIA L4 GPU).
results/config.json                   Exact configuration of the reported run.
results/results_kettle.csv            Per-house, per-seed, per-protocol/variant metrics (all 148 runs).
results/table_main_kettle.csv         Table 3 / Table 7 (16 houses), mean and SD over seeds.
results/table_main_designfree_kettle.csv  Same for the 12 houses not used in the pilot (design-free subset).
results/stats_beacon_pairwise.csv     Paired Wilcoxon tests, Holm-corrected p, bootstrap CIs (Table 4).
results/table_optimism_kettle.csv     Optimism on the error-ratio scale and dF1 (Tables 5-6, Figure 5).
results/table_threshold_eval_kettle.csv  F1 at 1000/1500/2000 W and house-relative threshold (Figure 6).
results/table_raw_kettle.csv          Results without post-processing.
results/table_convergence_kettle.csv  Epochs, selected epoch, early stopping, thresholds, swap fraction.
results/train_log_kettle.csv, history_kettle.csv  Training logs and per-epoch validation/test MAE.
results/knowledge_kettle.csv, saliency_*.csv       Shift sensitivity, house probe, occlusion saliency.
results/house_stats_kettle.csv, channel_map.csv, folds_kettle.csv  Data summary (Table 2), channels, folds.
results/scoring_check_kettle.csv      Full-vs-strided scoring check.
results/figures/                      Figures as produced by the notebook.
figures/                              Figures 1-8 of the revised article (600 dpi PNG).
figure_scripts/make_figs.py           Figures 4-8 from results/*.csv.
figure_scripts/fig1_from_csv.py       Figure 1 from results/fig1_signals_data.csv.
figure_scripts/fig1_extract_gapfree_colab.py  Colab script that selects the gap-free 48-h periods of houses 2-5 from
                                      the REFIT files and writes results/fig1_signals_data.csv.
results/fig1_signals_data.csv         Data of Figure 1 (8 s samples; aggregate and kettle power, W).
figure_scripts/fig_workflow.py, fig_arch.py  Figures 2 and 3 (schematics; use diag.py and overflow.py; run them
                                      from inside figure_scripts/).
```

## Reproducing the results

1. Download the REFIT Electrical Load Measurements (cleaned) dataset and place the CSV files in a folder
   (in Colab: `MyDrive/refit`).
2. Open `NILM_BEACON_Benchmark_REFIT.ipynb` (Google Colab or Jupyter) and run all cells with `QUICK=False`
   (about 18 h on one NVIDIA L4 GPU). `QUICK=True` runs a short smoke test.
3. Regenerate the figures from the saved results:

```bash
python figure_scripts/make_figs.py          # Figures 4-8
python figure_scripts/fig1_from_csv.py      # Figure 1
cd figure_scripts && python fig_workflow.py && python fig_arch.py   # Figures 2 and 3
```

Requirements: see `requirements.txt` (Python 3.10+).

## Data

REFIT Electrical Load Measurements (cleaned), University of Strathclyde,
https://doi.org/10.15129/9ab14b0e-19ac-4279-938f-27f643078cec (CC BY 4.0). The dataset itself is not
redistributed here. Trained model weights (about 400 MB, all models, protocols, folds and seeds) are archived on Zenodo together
with a snapshot of this repository; the DOI is given in the Data Availability Statement of the article.

## License

Code: MIT License (see `LICENSE`). Result files: CC BY 4.0.

## Contact

Pensiri Akkajit (corresponding author).
