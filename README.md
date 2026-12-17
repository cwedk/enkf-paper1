# enkf_paper1

Code for the figures of

> de Korte et al. (2025), Ocean Modelling 197:102586, https://doi.org/10.1016/j.ocemod.2025.102586

Each figure of the article is drawn by one script in `figures/`. Figure 1 is a
schematic and has no code. The input is the output of the two identical-twin
experiments of the article (buoy experiment, satellite experiment), the saved
scores of the sensitivity experiments and the altimeter data used for figure 8.

## Installation

The published figures are reproduced with the versions in `environment.yml`.
The same versions are pinned in `pyproject.toml`. Python 3.11 or 3.12 is
required.

```
conda env create -f environment.yml
conda activate enkf_paper1
pip install -e . --no-deps
cp config.example.toml config.toml   # then set the data locations and output_dir
```

## Data

- Model runs: `runs_dir` holds `daex12` (buoy experiment) and `daex19`
  (satellite experiment), each with the folders `truth`, `firstguess` and
  the EnKF run (`kalman_wind/hcs500`, `kalman_wind/pseudo_j3_s3_cfo_h2b_c2_al_spec`).
- Sensitivity scores `rmse_list_*.csv` of figure 7: `sensitivity_dir`.
- The model runs and the scores are in the dataset that accompanies the article
  on 4TU.ResearchData. Its files are zip archives. Unpack them all into one
  folder, set `runs_dir` to that folder and `sensitivity_dir` to its
  `sensitivity/` folder.
- Altimeter significant wave height (Copernicus Marine Service,
  WAVE_GLO_PHY_SWH_L3_NRT_014_001, https://doi.org/10.48670/moi-00179),
  one subfolder per satellite: `altimetry_dir`. Used for figure 8.

## Layout

```
src/enkf_paper1/paths.py        configuration, experiment folders, fixed names of stations and experiments
src/enkf_paper1/io.py           readers of the model, score and altimeter files and their time conventions
src/enkf_paper1/altimetry.py    altimeter point names, pass hours and track labels
src/enkf_paper1/metrics.py      RMSE, scatter index, bias, correlation, point density and RMSE reduction
src/enkf_paper1/style.py        colours, figure setup, legend and time axis ticks
src/enkf_paper1/maps.py         projection, map features, colorbars, markers, wind barbs and wave direction
src/enkf_paper1/timeseries.py   time series at the output stations
src/enkf_paper1/spectra.py      one-dimensional spectra at an output station
src/enkf_paper1/performance.py  scatter plot and RMSE reduction map
figures/                        one script per figure: figNN_<content>.py
scripts/make_twin_observations.py  synthetic observations from a truth run (NOOS files)
pyproject.toml                  package, pinned dependencies, black and ruff settings
environment.yml                 conda environment of the published figures
```

Each module imports only modules listed before it. The last three do not import each other.

Run a figure script from the repository root, e.g.
`python figures/fig05_scatter_buoy_experiment.py`. The PDF is written to `output_dir`.
Each script writes one PDF named like the script. Figure 3 has four panels
(Hs, Tm01, mean wave direction, wind speed) and figure 9 shows Hs at Anasuria.
Times and stations are selected by time stamp and by the names in `locations.txt`.
