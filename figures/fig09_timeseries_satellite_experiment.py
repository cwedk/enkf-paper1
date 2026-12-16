"""Figure 9: significant wave height at Anasuria of the satellite experiment."""

from enkf_paper1.altimetry import altimeter_points
from enkf_paper1.io import read_locations, read_station_output, station_index
from enkf_paper1.paths import ANASURIA, OUTPUT_DIR, SATELLITE_EXPERIMENT
from enkf_paper1.style import figure_setup
from enkf_paper1.timeseries import plot_station_timeseries

figure_setup()
experiment = SATELLITE_EXPERIMENT
locations = read_locations(experiment.locations)
anasuria = station_index(locations, ANASURIA)
data = read_station_output(
    experiment,
    analysis_file="northsea2d_points_fg_analysis.nc",
    forecast_file="northsea2d_points_fg_forecast.nc",
)

fig = plot_station_timeseries(
    data,
    "Hsig",
    "[m]",
    "$H_s$",
    anasuria,
    locations[anasuria][2],
    [2, 9],
    fig_size=(7.48, 2.4),
    passover_locations=altimeter_points(locations),
)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / "fig09_timeseries_satellite_experiment.pdf",
    dpi=300,
    bbox_inches="tight",
)
