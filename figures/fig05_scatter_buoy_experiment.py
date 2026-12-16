"""Figure 5: significant wave height of the free run and the EnKF against the truth, buoy experiment."""

from enkf_paper1.io import read_hs_fields
from enkf_paper1.paths import BUOY_EXPERIMENT, OUTPUT_DIR
from enkf_paper1.performance import plot_scatter
from enkf_paper1.style import figure_setup

figure_setup()
fig = plot_scatter(read_hs_fields(BUOY_EXPERIMENT))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / "fig05_scatter_buoy_experiment.pdf", dpi=500, bbox_inches="tight"
)
