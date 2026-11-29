from contextlib import AbstractContextManager, nullcontext
from pathlib import Path
from typing import Any

from analysis.configuration import Workload, workload_label
from analysis.figures.pyplot import plt
from analysis.figures.style import (
    BAND_ALPHA,
    COLORS,
    ENVIRONMENT_LABELS,
    ENVIRONMENT_MARKERS,
    LEGEND_HANDLE_LENGTH,
    LEGEND_SIZE,
    MARKER_SIZE,
    PAPER_FONT_SIZE,
    PAPER_LEGEND_SIZE,
    PANEL_WIDTH,
    REFERENCE_COLOR,
    REFERENCE_STYLE,
    REFERENCE_WIDTH,
    TITLE_SIZE,
)
from analysis.scaling.crossing import BREAK_EVEN_SPEEDUP
from analysis.scaling.cutoff import CUTOFF_WORKLOADS, CutoffPoint, curves

THREAD_STYLES = {2: ":", 4: "--", 8: "-"}
DEFAULT_MARKER = "o"
PAPER_YLABEL = "speedup T1 / TN at that side"
SIDE_LOG_BASE = 2
FIGURE_HEIGHT = 3.5
LEGEND_WIDTH = 1.6
# The paper's figure is drawn at the size it is printed, across both columns, with titles in words.
PAPER_SIZE = (7.0, 2.4)
PAPER_TITLES: dict[tuple[str, int | None], str] = {
    (Workload.FILTER, None): "Gaussian filter",
    (Workload.HIST_LOCAL, 256): "Local histogram, k = 256",
}


# paper: draw at the printed size of the paper, with titles in words, 95 % bands, a marker per
# environment (Chrome's and Firefox's colours are close in print) and longer legend samples, so
# that the line style of each N can be read.
def plot(points: list[CutoffPoint], path: Path, paper: bool = False) -> None:
    size = PAPER_SIZE if paper else (PANEL_WIDTH * len(CUTOFF_WORKLOADS) + LEGEND_WIDTH, FIGURE_HEIGHT)
    context: AbstractContextManager[Any] = plt.rc_context({"font.size": PAPER_FONT_SIZE}) if paper else nullcontext()
    with context:
        draw(points, path, size, paper)


def draw(points: list[CutoffPoint], path: Path, size: tuple[float, float], paper: bool) -> None:
    title_size = PAPER_FONT_SIZE if paper else TITLE_SIZE
    legend_size = PAPER_LEGEND_SIZE if paper else LEGEND_SIZE
    figure, axes = plt.subplots(1, len(CUTOFF_WORKLOADS), figsize=size, sharey=True, layout="constrained")
    series = curves(points)
    sides = sorted({point.side for point in points})
    for axis, (workload, k) in zip(axes, CUTOFF_WORKLOADS):
        for (environment, curve_workload, _, curve_k, threads), curve in series.items():
            if (curve_workload, curve_k) != (workload, k) or threads not in THREAD_STYLES:
                continue
            name = ENVIRONMENT_LABELS[environment] if paper else environment
            axis.plot(
                [point.side for point in curve],
                [point.speedup for point in curve],
                ls=THREAD_STYLES[threads],
                marker=ENVIRONMENT_MARKERS[environment] if paper else DEFAULT_MARKER,
                ms=MARKER_SIZE,
                color=COLORS[environment],
                label=f"{name} N={threads}",
            )
            if paper:
                axis.fill_between(
                    [point.side for point in curve],
                    [point.speedup_interval.low for point in curve],
                    [point.speedup_interval.high for point in curve],
                    color=COLORS[environment],
                    alpha=BAND_ALPHA,
                )
        axis.axhline(BREAK_EVEN_SPEEDUP, color=REFERENCE_COLOR, ls=REFERENCE_STYLE, lw=REFERENCE_WIDTH)
        axis.set_xscale("log", base=SIDE_LOG_BASE)
        axis.set_xticks(sides, [str(side) for side in sides])
        axis.minorticks_off()
        title = PAPER_TITLES.get((workload, k), workload_label(workload, k)) if paper else workload_label(workload, k)
        axis.set_title(title, fontsize=title_size)
    figure.supxlabel("image side (pixels, log scale)")
    figure.supylabel(PAPER_YLABEL if paper else "speedup T1 / TN (same size)")
    handles, labels = axes[0].get_legend_handles_labels()
    handle_length = LEGEND_HANDLE_LENGTH if paper else None
    figure.legend(handles, labels, loc="outside right upper", fontsize=legend_size, handlelength=handle_length)
    path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(path)
    plt.close(figure)
