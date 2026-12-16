"""Figure 10: one-dimensional wave spectra at Anasuria in the satellite experiment.

By default the figure is drawn as published, with the member spectra one hour
after the other curves. With ``--aligned`` all curves are drawn at the same time
and the figure is written to ``fig10_spectra_satellite_experiment_aligned.pdf``.
"""

import argparse

import numpy as np

from enkf_paper1.io import read_locations, read_spectra_output, station_index
from enkf_paper1.paths import ANASURIA, OUTPUT_DIR, SATELLITE_EXPERIMENT
from enkf_paper1.spectra import plot_spectra
from enkf_paper1.style import figure_setup

TIME = np.datetime64("2022-01-31T07:00")
# In the published figure the member spectra are those of the following hour.
PUBLISHED_ENSEMBLE_TIME = np.datetime64("2022-01-31T08:00")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--aligned", action="store_true", help="draw the members at the same time"
)
aligned = parser.parse_args().aligned
ensemble_time = TIME if aligned else PUBLISHED_ENSEMBLE_TIME
suffix = "_aligned" if aligned else ""

figure_setup()
experiment = SATELLITE_EXPERIMENT
data = read_spectra_output(experiment)
anasuria = station_index(read_locations(experiment.locations), ANASURIA)

fig = plot_spectra(
    data,
    anasuria,
    TIME,
    f"$E(f)$ at Anasuria {np.datetime_as_string(TIME, unit='h')}",
    ensemble_time=ensemble_time,
)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / f"fig10_spectra_satellite_experiment{suffix}.pdf",
    dpi=300,
    bbox_inches="tight",
)
