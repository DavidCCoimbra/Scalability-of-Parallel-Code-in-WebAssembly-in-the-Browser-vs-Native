# analysis.figures

matplotlib figures of the paper. Only the modules that draw import
matplotlib; `points.py` is plain data, so the tests run without it.

| Module | Piece |
|---|---|
| `__main__.py` | The `figures` command: the five figures of a campaign, and with `--paper` the three figures of the paper |
| `points.py` | Points of the speedup, absolute ratio, RQ2 ratio and RQ2 effect curves |
| `style.py` | Colours, thread counts and sizes shared by the figures; the paper's marker, line style and capitalised name per environment |
| `pyplot.py` | matplotlib with the Agg backend, chosen before pyplot is imported |
| `panels.py` | A grid of panels, the line-and-band plot, reference lines and the common finish |
| `campaign.py` | Speedup, efficiency, absolute ratio and RQ2 figures, and the paper's three: efficiency against N on one scale (filter and local histogram), the atomic histogram's speedup against N at every k, and the RQ2 effect exp(Δr) against N per browser, all drawn at their printed size |
| `build_variants.py` | Extra: filter efficiency per SIMD build |
| `cutoff.py` | Speedup against the image side, one panel per cutoff workload; with `paper`, at the paper's printed size with titles in words, 95 % bands, a marker per environment, a line style per N and longer legend samples |
| `grain.py` | Time per pass against the grain, log-log, one panel per workload and size, adaptive split dashed; `sides` picks the paper's 8192^2 panels, in one row |
| `spread.py` | Plain data of the distribution figure: the four panels and each environment's run values in ms |
| `distributions.py` | Violins of the per-run medians, with median, interquartile box and every run as a dot (`distributions` command) |

Lines are geometric means of the per-run medians; bands are 95 % percentile
bootstrap intervals over runs.

```mermaid
flowchart LR
    raw["data/raw/&lt;campaign&gt;"] --> collect["harness.collect"] --> runs["runs.run_summaries<br/>median per run"]
    runs --> scaling["scaling.table.scaling_table"] --> curves["points.scaling_curves"]
    runs --> ratios["points.absolute_ratios<br/>points.rq2_ratios<br/>points.rq2_effects"]
    curves --> campaign["campaign.*_figure"]
    ratios --> campaign
    campaign --> pdf["paper/figures/&lt;prefix&gt;-speedup, -efficiency, -absolute, -rq2, -rq2-ends.pdf<br/>--paper: -efficiency-paper, -speedup-paper, -rq2-effect.pdf"]
```
