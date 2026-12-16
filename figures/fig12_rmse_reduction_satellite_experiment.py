"""Figure 12: reduction of the RMSE of the wave height by the EnKF, satellite experiment."""

from enkf_paper1.io import read_hs_fields
from enkf_paper1.paths import OUTPUT_DIR, SATELLITE_EXPERIMENT
from enkf_paper1.performance import plot_rmse_reduction
from enkf_paper1.style import figure_setup

figure_setup()
fig = plot_rmse_reduction(read_hs_fields(SATELLITE_EXPERIMENT))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / "fig12_rmse_reduction_satellite_experiment.pdf",
    dpi=500,
    bbox_inches="tight",
)
