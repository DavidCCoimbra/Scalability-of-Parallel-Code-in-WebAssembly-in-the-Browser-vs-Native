"""What the threads add to the RQ2 effect: the effect at N threads over the effect with one.

Usage: python3 -m analysis.rq2_threads data/raw/<campaign> --max-threads N
       --output threads.csv [--strict] [--foreign-cpu-threshold SECONDS]
With one thread nothing contends, so the RQ2 effect there is what the code of each environment
costs. Per browser and k, the table has the effect with one thread, the effect at N threads and
their quotient, which is what the threads add. Post hoc: not in the analysis plan, so the
interval of the quotient is an uncorrected 95 % percentile bootstrap interval over the eight
groups of runs.
"""

import argparse
import csv
import sys
from pathlib import Path

from analysis.configuration import Configuration
from analysis.inference.groups import Quad
from analysis.loading import InvalidCampaign, add_exclusion_arguments, exclusion_rule, load_campaign
from analysis.rq2_decomposition import Groups, cells, number, rq2_ratio
from analysis.runs import values_by_configuration
from analysis.stats.bootstrap import bootstrap_interval

COLUMNS = ("environment", "k", "threads", "effect_one_thread", "effect", "added_by_threads", "low", "high")
# With one thread no other thread contends for a counter.
ONE_THREAD = 1
QUAD_SIZE = len(Quad._fields)


# The first four groups are the RQ2 contrast at N threads, the last four the same with one thread.
def added_by_threads(groups: Groups) -> float:
    return rq2_ratio(groups[:QUAD_SIZE]) / rq2_ratio(groups[QUAD_SIZE:])


def thread_rows(values: dict[Configuration, list[float]], threads: int) -> list[list[str]]:
    one_thread = {cell.browser_atomic: cell.groups for cell in cells(values, ONE_THREAD)}
    rows = []
    for cell in cells(values, threads):
        atomic = cell.browser_atomic
        baseline = one_thread.get(atomic.baseline())
        if baseline is None:
            continue
        groups = [*cell.groups, *baseline]
        interval = bootstrap_interval(groups, added_by_threads)
        rows.append(
            [
                atomic.environment,
                str(atomic.k),
                str(threads),
                number(rq2_ratio(baseline)),
                number(rq2_ratio(cell.groups)),
                number(added_by_threads(groups)),
                number(interval.low),
                number(interval.high),
            ]
        )
    return rows


def parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--max-threads", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    add_exclusion_arguments(parser)
    return parser


def main(argv: list[str]) -> int:
    args = parser().parse_args(argv)
    try:
        summaries = load_campaign(args.directory, exclusion_rule(args)).summaries()
    except InvalidCampaign as invalid:
        print(f"error: {invalid}", file=sys.stderr)
        return 1
    with args.output.open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(thread_rows(values_by_configuration(summaries), args.max_threads))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
