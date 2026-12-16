"""Figure 3: time series at the validation station of the buoy experiment.

Panels: significant wave height, mean wave period Tm01, mean wave direction and
wind speed. The dashed red line marks the time of figure 4.
"""

from datetime import datetime

from enkf_paper1.io import read_locations, read_station_output, station_index
from enkf_paper1.paths import BUOY_EXPERIMENT, BUOY_VALIDATION_STATION, OUTPUT_DIR
from enkf_paper1.style import figure_setup
from enkf_paper1.timeseries import plot_station_panels

FIGURE_4_TIME = datetime(2022, 1, 29, 20)
# Variable in the point files, unit, axis label and y-axis limits of each panel.
PANELS = [
    ("Hsig", "[m]", "$H_s$", [2, 9]),
    ("Tm01", "[s]", "$T_{m_{01}}$", [5, 13]),
    ("Dir", "[$^\\circ$]", "$\\theta$", [240, 360]),
    ("windres", "[m/s]", "$|U_{10}|$", [0, 35]),
]

figure_setup()
experiment = BUOY_EXPERIMENT
data = read_station_output(
    experiment,
    analysis_file="northsea2d_points_analysis_fg.nc",
    forecast_file="northsea2d_points_forecast_fg.nc",
)
station = station_index(read_locations(experiment.locations), BUOY_VALIDATION_STATION)

fig = plot_station_panels(data, PANELS, station, FIGURE_4_TIME, (7.48, 7.6))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / "fig03_timeseries_buoy_experiment.pdf", dpi=300, bbox_inches="tight"
)
