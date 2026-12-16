"""Figure 7: RMSE of the EnKF for varied settings of the buoy experiment."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from enkf_paper1.io import read_scores
from enkf_paper1.paths import OUTPUT_DIR, SENSITIVITY_DIR
from enkf_paper1.style import figure_setup

COMPUTATIONAL_SPEED = "Computational speed [192 cores]"
# Scores of each setting: file, x label, title, value of the setting kept in the other experiments
PANELS = [
    ("rmse_list_enssize.csv", "Ensemble Size", "Ensemble size", 64),
    ("rmse_list_analtimes.csv", "Analysis Frequency [H]", "Analysis frequency", 6),
    (
        "rmse_list_analtimes_comptimes.csv",
        "Analysis Frequency [H]",
        COMPUTATIONAL_SPEED,
        6,
    ),
    (
        "rmse_list_obsdensity.csv",
        "Observation Frequency [H]",
        "Observation frequency",
        1,
    ),
    (
        "rmse_list_stdobs.csv",
        "Observation $\\sigma$ [m]",
        "Observation uncertainty $\\sigma$",
        0.2,
    ),
    ("rmse_list_hcs.csv", "Length Scale [km]", "Wind correlation length scale", 500),
    ("rmse_list_tcs.csv", "Time Scale [H]", "Wind correlation time scale", 15),
    ("rmse_list_stdwind.csv", "Wind $\\sigma$ [m/s]", "Wind uncertainty $\\sigma$", 2),
]
LABELS = ["EnKF"] * 2 + ["EnKF [N=64]"] + ["EnKF"] * 5

figure_setup()
fig, axs = plt.subplots(2, 4, figsize=(7.40, 4.22))
for ax, (filename, xlabel, title, setting), label in zip(
    axs.flatten(), PANELS, LABELS, strict=True
):
    scores = read_scores(SENSITIVITY_DIR / filename)
    xvalues = scores["xvalues"]
    ax.plot(
        xvalues,
        scores["enkf_rmse_truth_val_list"],
        label=label,
        color="k",
        marker="o",
        markersize=3,
        linewidth=0.4,
    )
    if title != COMPUTATIONAL_SPEED:
        model_rmse = scores["model_rmse_truth_val_list"][-1]
        ax.plot(
            [xvalues[0], xvalues[-1]],
            [model_rmse, model_rmse],
            label="Model",
            color="k",
            linestyle="-.",
            linewidth=0.5,
        )
    # Setting kept constant in the other experiments
    ax.axvline(x=setting, color="grey", linestyle="--", linewidth=0.8, label="Constant")

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    if title == COMPUTATIONAL_SPEED:
        ax.yaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
        ax.yaxis.set_major_locator(mdates.HourLocator(interval=1))
        ax.set_ylabel("Wall-clock time [HH:MM]")
    else:
        ax.set_ylabel("RMSE [m]")
        ax.set_ylim(0.0, 0.55)
    ax.legend()
    ax.set_box_aspect(1)

fig.tight_layout()
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig.savefig(OUTPUT_DIR / "fig07_sensitivity.pdf", dpi=300, bbox_inches="tight")
