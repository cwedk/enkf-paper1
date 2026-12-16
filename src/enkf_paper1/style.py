"""Figure style of the article: colours, matplotlib defaults, legend and time axis.

Layer 4 of the package: generic plotting primitives shared by all figure types.
"""

import colorcet as cc
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D

from enkf_paper1.paths import ENSEMBLE_SIZE, FONT_FILE

_glasbey = cc.cm.glasbey_dark.colors
COLORS = {
    "blue": _glasbey[10],
    "green": _glasbey[2],
    "gray": _glasbey[99],
    "orange": _glasbey[77],
    "black": _glasbey[34],
}


def figure_setup() -> None:
    """Set the matplotlib defaults of the article figures.

    Font sizes in pt, axis line width 0.4 pt, resolution 300 dpi, no legend frame.
    The font is Helvetica if ``font_file`` is set in ``config.toml``.
    """
    params = {
        "text.usetex": False,
        "figure.dpi": 300,
        "font.size": 7,
        "axes.labelsize": 7,
        "legend.fontsize": 7,
        "axes.titlesize": 7,
        "axes.linewidth": 0.4,
        "xtick.labelsize": 6,
        "ytick.labelsize": 6,
        "legend.frameon": False,
    }
    if FONT_FILE:
        font_manager.fontManager.addfont(FONT_FILE)
        name = font_manager.FontProperties(fname=FONT_FILE).get_name()
        params.update({"font.family": name, "font.sans-serif": [name]})
    plt.rcParams.update(params)


def legend_handles(satellite_passovers: bool = False) -> list:
    """Legend entries of the ensemble, EnKF, truth and model curves.

    Parameters
    ----------
    satellite_passovers : bool, optional
        Add the entry of the altimeter pass-over lines.

    Returns
    -------
    list
        Matplotlib legend handles.
    """
    handles = [
        mpatches.Patch(
            color=COLORS["gray"], label=f"Ensemble size ({ENSEMBLE_SIZE})", alpha=0.9
        ),
        mpatches.Patch(color=COLORS["blue"], label="Analysis (EnKF)", alpha=1),
        mpatches.Patch(color=COLORS["black"], label="Truth", alpha=1),
        mpatches.Patch(color=COLORS["green"], label="Model", alpha=1),
        mpatches.Patch(color=COLORS["orange"], label="Background (EnKF)", alpha=1),
    ]
    if satellite_passovers:
        handles.append(
            Line2D(
                [],
                [],
                color="gray",
                linestyle="--",
                label="Satellite Passover",
                linewidth=0.5,
            )
        )
    return handles


def format_time_ticks(ax) -> None:
    """Dates as major and six-hourly times as minor ticks of a time axis."""
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
    ax.xaxis.set_minor_locator(mdates.HourLocator(byhour=range(0, 24, 6)))
    ax.xaxis.set_minor_formatter(mdates.DateFormatter("%H:%M"))
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha="right")
    plt.setp(ax.xaxis.get_minorticklabels(), rotation=45, ha="right")
