# presentation

The slides of the final presentation of the study, for Programação Paralela e Concorrente
2026/27: twelve slides for about ten minutes, four of them with a demonstration that the
presenter drives, plus eight backup slides for questions. What the slides say follows the
paper (`paper/final/paper.tex` on `docs/paper-eight-pages`): nothing here is stated more strongly. One HTML file that works offline from
`file://`, with no CDN and no external font.

| File | What it holds |
|---|---|
| `index.html` | The deck: styles, the slides, the speaker notes (`<aside class="notes">` in each slide), the numbers the charts are drawn from (`DATA` and `DEMO` in the script), the demos and the deck's behaviour |
| `build_data.py` | Writes the `DEMO` block of `index.html` from the `measured/v3` tables, the campaign's journal, one run's CSV and the probe's README, so no number of a demo is typed by hand: `python3 presentation/build_data.py` from the repository root |

## How to present

Open `index.html` in a browser and press `F` for fullscreen. The deck is drawn on a fixed
1920x1080 stage and scaled to the window, so it looks the same on the laptop and the projector.

| Key | What it does |
|---|---|
| Right arrow, space, Page Down | Next step of the slide, then the next slide |
| Left arrow, Page Up | Previous step or slide |
| Home, End | First slide, last slide of the talk (Questions) |
| `N` | Speaker notes, with the elapsed time against the budget up to the current slide |
| `T` | Reset the timer (it starts on the first step forward) |
| `O` | Overview of every slide; click one or press Escape |
| `B` | Jump to the backup slides, and back to Questions |
| `F`, `?` | Fullscreen, help |
| Up, Down, `1` to `4`, `R` | On a slide with a demo: its controls (see below). They never change the slide |

`index.html?static` shows every step at once with the animations off and each demo in its
default state. To export a PDF, open it
with `?static` and print with no margins: each slide is one 1920x1080 page.
Checked with headless Chrome: `--print-to-pdf` on `index.html?static` gives 20 pages, one slide each.
`index.html#7` opens slide 7. The deck honours `prefers-reduced-motion`.

## How to drive each demo

Every control is a button on the slide and a key. Clicking a control does not advance the
slide, and the keys below do not either, so a presenter remote that sends Left, Right, Up and
Down drives everything. Untouched, each demo plays its own story.

| Slide | Demo | Untouched | Keys |
|---|---|---|---|
| 4 | The anatomy of one run, then the 5310 runs | The timeline of one run plays on entry; the next step drops the 5310 runs into the three environments in the order the campaign ran; the step after shows the analysis plan | `R` replays the timeline (first step) or the fill (later steps) |
| 5 | Speedup and efficiency by N | The cores light up from 1 to 8 for the filter and stop at 8; the next step shows the primary contrast | Up and Down change N (1, 2, 4, 6, 7, 8); `1` filter, `2` local histogram k = 256, `3` atomic k = 1, `4` atomic k = 256 |
| 6 | Efficiency with 8 threads by the size of a region, regions back to back | When its column appears (third step) it walks from 8192 down to 512 and stays there | Up and Down change the image side (512, 1024, 2048, 4096, 8192) |
| 8 | Eight cores, k counters, three increment sequences | Entry: locked add at k = 1. Next step: compare-and-swap at k = 1. Next: compare-and-swap at k = 256. Next: the conclusion | `1` locked add, `2` load and compare-and-swap, `3` exchange-and-add; Up and Down change k (1, 4, 16, 256); `R` restarts the model |

The picture of slide 8 is a model, and the slide says so: eight cores take turns at a cache
line, and with the compare-and-swap a line that another core is waiting for is taken between
the load and the write once in five such moments. That rate is set so that the model gives
about the share of retried adds that the counters measured in Chrome at k = 1 (0.24). The
table next to the model holds only measured times, and says "not measured" where a cell has
none (the probe has no k = 4; the baseline arm has k = 1 and 256 only).

On slide 6 the demo shows only measured sizes and does not split the time of a region: the
smaller images also fit in the cache, so the efficiency there mixes the cost of entering a region
with cache effects, as the paper says. The entry cost it quotes is that of an empty region whose
workers are still awake (the main campaign's warm calibration), not the cold wake of slide 6's
second chart.

## The talk

```mermaid
flowchart LR
    title["1 Title<br/>15 s"] --> why["2 Why and the RQs<br/>45 s"]
    why --> design["3 One source, three environments<br/>55 s"]
    design --> method["4 Method: the anatomy of a run<br/>70 s"]
    method --> rq1["5 RQ1 result<br/>60 s"]
    rq1 --> rq1why["6 RQ1 explanation<br/>65 s"]
    rq1why --> rq2["7 RQ2 result<br/>65 s"]
    rq2 --> rq2why["8 RQ2 explanation<br/>80 s"]
    rq2why --> pitfalls["9 Pitfalls of browser benchmarking<br/>40 s"]
    pitfalls --> threats["10 Threats and open questions<br/>40 s"]
    threats --> takeaways["11 Takeaways<br/>45 s"]
    takeaways --> questions["12 Questions<br/>20 s"]
    questions -.-> backup["B1 to B8: the build and the campaign, extras,<br/>weak scaling and SIMD, small regions and grain,<br/>E-cores, robustness, engine arms and probe, RQ2 effect by N"]
```

The budgets add up to 600 s.

## Where every number comes from

Every number is from the build `measured/v3`. The charts are drawn in the page from the values
in `DATA` and `DEMO`; nothing is a picture of a figure. Tables are under `data/tables/`, records under
`docs/adr/`.

| Slide | Number | Source |
|---|---|---|
| 1 | Block speeds 1.00, 1.17, 1.36 | `campaign-v3/campaign-v3-contrasts.csv`, `ABS`, filter, N = 1 |
| 2 | 93.5 % and 67.9 % of the equivalent Node.js implementation | Kyriakou and Tselikas, as cited in `paper/final/paper.tex` |
| 4 | Warm-up 5 to 71, 10 iterations, 30 runs, N values, 3 s delay, seeded order | `harness/campaigns/campaign-v3.json` |
| 4 | 177 configurations, 5310 runs, none failed or excluded, no checksum conflict, clock factor | `campaign-v3/campaign-v3-quality.md`, `campaign-v3-contrasts.json` |
| 4 | 10 primary contrasts, 10 000 resamples, Holm at 0.05, 99.5 % intervals | `campaign-v3/campaign-v3-contrasts.json`, ADR 0037 |
| 4 | The warm-up and measured bars and the run's value 3.79 ms | `data/raw/campaign-v3/campaign-v3-0188-chrome-filter-noise-n8-r1.csv` (`warmup` and `measured` rows) |
| 4 | The order in which the 5310 cells fill | `data/raw/campaign-v3/campaign.jsonl`, the `position` of each run |
| 5 | Time, speedup, efficiency and their 95 % intervals at every N, for the four workloads; time / native is the ratio of two times of the table | `campaign-v3/campaign-v3-scaling.csv` |
| 5 | 0.996 [0.987, 1.004] and 1.055 [1.034, 1.072] | `campaign-v3/campaign-v3-sensitivity.csv`, `primary_*` columns |
| 5, 11 | Chrome's speedup ratio at every N, 0.985 to 0.998, 95 % intervals within [0.979, 1.006] | `campaign-v3/campaign-v3-contrasts.csv`, `RQ1`, chrome, filter |
| 5 | Time over native 1.17, 1.18, 1.36, 1.29 | `campaign-v3/campaign-v3-contrasts.csv`, `ABS`, filter, N = 1 and 8 |
| 5 | Firefox 1.04 against sequential code, 1.037 with the mean of a run | `campaign-v3/campaign-v3-sequential.csv` (7.152 over 6.898 at N = 8); `campaign-v3-sensitivity.csv`, `summary_mean_effect` |
| 6 | Instructions and cycles per pixel | `perf-loop-v3/perf-loop-v3-counters.csv`, ADR 0091 (question 3) |
| 6 | Time lost to the ideal, T8 - T1/8: 424, 515, 349 µs | `simd-v3/simd-v3-variants.csv`, baseline build, N = 8 (`excess_ns`) |
| 6 | Its cycles part: 240, 162, 123 µs | the rise of cycles per pixel from N = 1 to 8, `perf-loop-v3/perf-loop-v3-rises.csv` (filter, `cycles`), times T1 / 8 from `campaign-v3-scaling.csv` |
| 6 | Its wake part: 195, 405, 220 µs | `campaign-v3/campaign-v3-fork-join.csv`, filter, N = 8, `par-iter`, `cold`, median |
| 6, B3 | Karp-Flatt 0.018 to 0.021 and its intervals; overhead T_N - T_1/N 202 and 424 µs | `campaign-v3/campaign-v3-karp-flatt.csv`, native filter, N = 2 and 8; `campaign-v3-scaling.csv` |
| 6, B3 | One worker's cold wake at N = 1, about 170 µs; the wake nearly constant, 170 to 195 µs | `campaign-v3/campaign-v3-fork-join.csv`, filter, N = 1, `broadcast`, `cold` (169.5, 175, 180), and N = 8, `par-iter`, `cold` |
| 6, B3 | At least 41 GB/s at N = 8 (61 % of 67.2 GB/s), 50 GB/s with AVX2 (74 %) | `simd-v3/simd-v3-variants.csv` (`center_ns`, `baseline,native,8` and `avx2,native,8`) with 2 x 8192^2 bytes per pass; the peak from `data/checks/host-memory/README.md`, which comes with the paper's branch |
| 6, B3 | Weak against strong loss at N = 8, 456 and 424 µs; 2804 against 2825 µs | `weak-v3/weak-v3-scaling.csv`, `campaign-v3-scaling.csv`, native filter |
| 6 | Efficiency at N = 8 and T8 per image side | `cutoff-v3/cutoff-table.csv`, filter, N = 8 (`efficiency`, `tn_ns`) |
| 6, B4 | Entering an empty region back to back: 5.4, 25, 20 µs | `campaign-v3/campaign-v3-fork-join.csv`, all workloads, N = 8, `par-iter`, `warm`, median |
| 7 | The eight RQ2 effects and their 99.5 % intervals | `campaign-v3/campaign-v3-sensitivity.csv`, `primary_*` columns; 1.425 is shown as 1.42, as in the paper |
| 7 | The effect with one thread, and what 8 threads add (1.20, 1.22, 1.38, 0.47) | `campaign-v3/campaign-v3-contrasts.csv`, `RQ2` at N = 1, and the quotient of the two; with intervals in `campaign-v3-rq2-threads.csv`, which comes with the paper's branch |
| 7 | Chrome's one-thread 0.88 at k = 256: local 1.23, atomic 1.09 times native | `campaign-v3-contrasts.csv`, `ABS`, chrome, hist-local and hist-atomic, k = 256, N = 1 |
| 7 | Firefox's control 1.27 times native at k = 16 and 256; time added by sharing within 5.5 % | `campaign-v3-contrasts.csv`, `ABS`, hist-local, N = 1; `campaign-v3-rq2-decomposition.csv`, `excess` |
| 7 | 44 times the control natively at k = 1 (notes) | `campaign-v3-scaling.csv`, 857 over 19.5 ms |
| 8 | The four instruction sequences | `data/probes/engine-code`, ADR 0088, ADR 0089 |
| 8 | Engine rows of the table at k = 1 and 256 (native, Firefox optimizing, Chrome optimizing, Chrome baseline) | `tier-v3/tier-v3-arms.csv` |
| 8 | Engine rows at k = 4 and 16 (native, Firefox, Chrome as shipped) | `campaign-v3/campaign-v3-scaling.csv`: the tier campaign has k = 1 and 256 only |
| 8 | Probe rows | the result table of `data/probes/atomic-increment/README.md` |
| 8 | Retries per add under the table | `perf-v3/perf-v3-retries.csv` |
| 8, B7 | Requests that met a modified line per add at k = 256, N = 8 (1.23, 1.04, 0.90) and cycles per add (86, 158, 164) | `perf-v3/perf-v3-counters.csv`, hist-atomic, `read_hitm` + `rfo_hitm`, `cycles` |
| 8 | One-thread effect at k = 1: 1.89, and 1.11 with V8's baseline compiler | `tier-v3/tier-v3-arms.csv`: (atomic / local) in each arm over native's, N = 1 |
| 9 | The four pitfalls | ADR 0045, ADR 0048, ADR 0071, ADR 0069 and ADR 0086 |
| 10 | Limits and open questions; 640 and 415 ms | the paper's threats and discussion; `campaign-v3-scaling.csv`, native hist-atomic, k = 256 |
| 11 | Tens of milliseconds, 1.2 to 1.4 times | the paper's conclusion; slide 7 |
| 12 | 21 840 exploratory runs | sum of the runs of ADR 0089 and ADR 0091 to 0094 |
| B1 | The build and the campaign (no numbers beyond the pinned versions) | the paper's Figures 1 and 2 |
| B2 | Private, packed and padded atomics, sorts | `extras-v3/extras-v3-scaling.csv`, ADR 0093 |
| B3 | Weak scaling; SIMD builds | `weak-v3/weak-v3-scaling.csv`; `simd-v3/simd-v3-variants.csv` |
| B3 | MB/s with one thread against efficiency at N = 8 | `simd-v3/simd-v3-variants.csv`, ADR 0091 (question 1) |
| B4 | Work per region and image sides; best grains | `cutoff-v3/cutoff-estimates.csv`; `grain-v3/grain-best.csv`, ADR 0092 |
| B5 | Speedups up to N = 20 | `hybrid-v3/hybrid-v3-scaling.csv`, ADR 0094 |
| B6 | Sensitivity checks, Cliff's delta, Mann-Whitney | `campaign-v3/campaign-v3-sensitivity.csv`, `campaign-v3-robustness.csv` |
| B7 | Engine arms; native probe | `tier-v3/tier-v3-arms.csv`; `data/probes/atomic-increment/README.md` |
| B8 | The RQ2 effect at every N | `campaign-v3/campaign-v3-contrasts.csv`, `RQ2` rows |

The title's lanes are an illustration whose block speeds are the three measured ratios above.
