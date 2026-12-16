"""Figure 13: significant wave height of the free run and the EnKF against the truth, satellite experiment."""

from enkf_paper1.io import read_hs_fields
from enkf_paper1.paths import OUTPUT_DIR, SATELLITE_EXPERIMENT
from enkf_paper1.performance import plot_scatter
from enkf_paper1.style import figure_setup

figure_setup()
fig = plot_scatter(read_hs_fields(SATELLITE_EXPERIMENT))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(
    OUTPUT_DIR / "fig13_scatter_satellite_experiment.pdf",
    dpi=500,
    bbox_inches="tight",
)
