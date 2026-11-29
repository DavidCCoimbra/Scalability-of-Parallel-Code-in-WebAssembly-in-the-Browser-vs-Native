"""Scaling, absolute ratio and RQ2 figures of a campaign.

Usage: uv run --no-project --with matplotlib python -m analysis.figures
       data/raw/<campaign>... --output paper/figures [--prefix campaign]
       [--foreign-cpu-threshold SECONDS | --no-foreign-cpu-threshold] [--strict] [--paper]
Writes <prefix>-speedup.pdf, <prefix>-efficiency.pdf, <prefix>-absolute.pdf,
<prefix>-rq2.pdf (every k) and <prefix>-rq2-ends.pdf (k = 1 and 256). With --paper it also
writes the three figures of the paper, drawn at their printed size: <prefix>-efficiency-paper.pdf
(efficiency against N for the filter and the local histogram), <prefix>-speedup-paper.pdf (the
atomic histogram's speedup against N at every k) and <prefix>-rq2-effect.pdf (the RQ2 effect
against N). Run values are per-run medians; centres are geometric means;
intervals are 95 % percentile bootstraps over runs.
"""

import argparse
import sys
from pathlib import Path

from analysis.figures.campaign import (
    absolute_figure,
    efficiency_figure,
    paper_atomic_speedup_figure,
    paper_efficiency_figure,
    rq2_effect_figure,
    rq2_figure,
    speedup_figure,
)
from analysis.figures.points import absolute_ratios, rq2_effects, rq2_ratios, scaling_curves
from analysis.loading import InvalidCampaign, add_exclusion_arguments, exclusion_rule, load_campaign

# The two ends of the contention sweep, whose shapes differ.
PAPER_RQ2_KS = (1, 256)


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("directories", type=Path, nargs="+")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--prefix", default="campaign")
    parser.add_argument("--diagonal", default="ideal")
    parser.add_argument("--paper", action="store_true", help="also write the three figures of the paper")
    add_exclusion_arguments(parser)
    return parser


def main(argv: list[str]) -> int:
    args = parser().parse_args(argv)
    try:
        runs = [run for directory in args.directories for run in load_campaign(directory, exclusion_rule(args)).summaries()]
    except InvalidCampaign as invalid:
        print(f"error: {invalid}", file=sys.stderr)
        return 1
    args.output.mkdir(parents=True, exist_ok=True)
    curves = scaling_curves(runs)
    speedup_figure(curves, args.diagonal, args.output / f"{args.prefix}-speedup.pdf")
    efficiency_figure(curves, args.output / f"{args.prefix}-efficiency.pdf")
    absolute_figure(absolute_ratios(runs), args.output / f"{args.prefix}-absolute.pdf")
    ratios = rq2_ratios(runs)
    rq2_figure(ratios, args.output / f"{args.prefix}-rq2.pdf")
    rq2_figure(ratios, args.output / f"{args.prefix}-rq2-ends.pdf", PAPER_RQ2_KS)
    if args.paper:
        paper_efficiency_figure(curves, args.output / f"{args.prefix}-efficiency-paper.pdf")
        paper_atomic_speedup_figure(curves, args.output / f"{args.prefix}-speedup-paper.pdf")
        rq2_effect_figure(rq2_effects(runs), args.output / f"{args.prefix}-rq2-effect.pdf")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
