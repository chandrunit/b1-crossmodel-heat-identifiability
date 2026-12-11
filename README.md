# Cross-model consensus is not enough

Code for the paper:

> Sharena, Shaviya M L, Chandiraprakash N. *Cross-model consensus is not enough: identifiability and power analysis for discovering wheat heat-stress responses with differentiable crop models.* Submitted to the *International Journal of Biometeorology*.

The same learnable heat-stress module is trained inside two differentiable crop models, **diffWOFOST** and **LINTUL-5** (TorchCrop). A heat-stress response is claimed only if three checks pass: enough heat exposure, agreement between the two models, and better out-of-sample prediction. The notebooks test this rule on synthetic data with a known answer, on sub-national CY-Bench wheat yields for Spain, the USA and India, and with a power analysis that plants known heat effects into the real data.

## Notebooks

| Notebook | What it does | Main output | Run time on Kaggle |
| --- | --- | --- | --- |
| `01_model_check.ipynb` | Checks diffWOFOST and LINTUL-5 on the PCSE winter-wheat test sites and harmonises LINTUL-5 phenology | `B1_week1_*.png` | not recorded |
| `02_synthetic_experiment.ipynb` | Synthetic experiment with a planted 31 °C onset and a hidden canopy confounder; symbolic distillation; portability test in plain PCSE-WOFOST | `nb2_results.png` (Fig. 2) | not recorded |
| `02R_synthetic_robustness_noise05.ipynb` | Same as Notebook 2 with 5% observation noise | `nb2_results.png` | not recorded |
| `03_real_data_cybench.ipynb` | Real data: CY-Bench wheat yields, AgERA5 weather and JRC fAPAR; models M0–M3; decision rule | `cache3.pkl`, `nb3_results.png` (Fig. 3) | CPU: 1.2 h (Spain), 2.3 h (USA), 2.2 h (India) |
| `04_power_and_scorecard.ipynb` | Power analysis with planted effects, positive control, identifiability scorecard | `scorecard.csv`, `power_results.csv`, `nb4_power.png` | GPU T4 ×2: 1.2 h |

`results/` holds the final `scorecard.csv` and `power_results.csv` from Notebook 4. `figures/` holds the paper figures; `figures/make_figures.py` redraws Figs. 1, 4 and S1 from `results/power_results.csv`.

## How to reproduce

The notebooks were run on Kaggle. Each one starts with a settings cell; `QUICK = True` gives a fast smoke test.

1. **Notebooks 1, 2 and 2R** need no input data.
2. **Notebook 3**, run once per country:
   - Spain: `USE_ZENODO = False`, `COUNTRIES = ["ES"]` (CY-Bench sample data from GitHub).
   - USA: `USE_ZENODO = True`, `COUNTRIES = ["US"]`.
   - India: `USE_ZENODO = True`, `COUNTRIES = ["IN"]`.

   With `USE_ZENODO = True` the notebook reads only the needed files from the CY-Bench v1.10 archive on Zenodo (record 17279151) using `remotezip`, so internet access must be switched on. Each run writes `cache3.pkl`.
3. **Notebook 4** reads every `cache3*.pkl` it finds under `/kaggle/input` (add the three Notebook 3 outputs as inputs) or in the working folder. The first country loaded is also used for the +8 °C positive control.

To run outside Kaggle, install the packages below and put the `cache3*.pkl` files in the working folder before running Notebook 4.

## Software

Python 3.10+, with:

```
pip install -r requirements.txt
```

Versions used in the paper: diffWOFOST 0.5.0, PCSE 6.1.0, TorchCrop 1.1.1, PyTorch (Kaggle image, December 2026). Exact versions are pinned where known in `requirements.txt`.

## Data

All data are public:

- CY-Bench v1.10: Zenodo record 17279151, https://zenodo.org/records/17279151 (Kallenberg et al. 2026, *Earth Syst. Sci. Data* 18:3997).
- CY-Bench sample data (Spain): https://github.com/WUR-AI/sample_data
- PCSE winter-wheat test sites: distributed with PCSE.

No data files are stored in this repository.

## Licence

Code: MIT licence (see `LICENSE`). The data keep their own licences.

## Citation

Please cite the paper and this repository (see `CITATION.cff`). The archived version has the Zenodo DOI [DOI added after the first release].

## Contact

Chandiraprakash N, Sapthagiri NPS University, Bengaluru, India. chandrunit26@gmail.com
