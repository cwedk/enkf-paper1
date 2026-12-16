"""Figure 6: reduction of the RMSE of the wave height by the EnKF, buoy experiment."""

from enkf_paper1.io import read_hs_fields
from enkf_paper1.paths import BUOY_EXPERIMENT, OUTPUT_DIR
from enkf_paper1.performance import plot_rmse_reduction
from enkf_paper1.style import figure_setup

figure_setup()
fig = plot_rmse_reduction(read_hs_fields(BUOY_EXPERIMENT))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / "fig06_rmse_reduction_buoy_experiment.pdf",
    dpi=500,
    bbox_inches="tight",
)
