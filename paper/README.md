# paper

The paper of the study, in the ACM `sigplan` template of the course (8 pages of content plus 2 of
references). Every number in it is from the build `measured/v3`.

| Path | What it holds |
|---|---|
| `final/paper.tex` | The paper |
| `extended/extended.tex`, `extended/sections/*.tex` | The extended report: the long version of the paper, with every campaign, probe, pilot decision and problem of the study, and no page limit |
| `extended/make_tables.py` | Writes the tables of the extended report from `data/tables/*-v3`, `data/probes` and the campaign journals |
| `extended/tables/*.tex` | The generated tables; never edited by hand |
| `bib/referencias.bib` | The references of the paper |
| `figures/*.pdf` | The figures, written by the result targets from `data/raw/*-v3` (`make all-results`); never edited by hand |
| `pdf/paper.pdf` | The compiled paper that is kept |
| `pdf/extended.pdf` | The compiled extended report that is kept |

## Building it

```sh
make all-results                      # the figures, from the measured runs
cd paper/final && tectonic -X compile paper.tex --outdir ../pdf

python3 paper/extended/make_tables.py # the tables of the extended report
cd paper/extended && tectonic -X compile extended.tex --outdir ../pdf
```

`latexmk -pdf paper.tex` works as well; the PDFs built next to the sources are ignored by git.

## Where each part of the paper comes from

```mermaid
flowchart LR
    raw[("data/raw/*-v3")] --> analysis["analysis: make all-results"]
    analysis --> tables[("data/tables/*-v3")]
    analysis --> figures["paper/figures/*.pdf"]
    probes[("data/probes")] --> adr["docs/adr 0084 to 0095"]
    tables --> adr
    tables --> tex["paper/final/paper.tex"]
    adr --> tex
    figures --> tex
    bib["paper/bib/referencias.bib"] --> tex
    tex --> pdf["paper/pdf/paper.pdf"]
    tables --> gen["paper/extended/make_tables.py"]
    probes --> gen
    gen --> long["paper/extended/extended.tex"]
    adr --> long
    figures --> long
    bib --> long
    long --> longpdf["paper/pdf/extended.pdf"]
```

| In the paper | Source |
|---|---|
| Run counts, exclusions, order trend | `data/tables/campaign-v3/campaign-v3-quality.md` |
| Speedup, efficiency (Figure 3) | `campaign-v3-scaling.csv`, `figures/campaign-efficiency-paper.pdf` |
| Speedup of the atomic histogram (Figure 4), its times at N = 1 and 8 | `campaign-v3-scaling.csv`, `figures/campaign-speedup-paper.pdf` |
| Host, kernel, compiler, browser versions, order seed (Methodology) | every run's JSON in `data/raw/campaign-v3/` (`kernel`, `build.rustc`, `browserVersion`, `orderSeed`), `data/checks/core-check/host-prepared.json` (OS release), `bench/rust-toolchain.toml`, `bench/Cargo.lock`, `bench/Cargo.toml` (profile) |
| Foreign CPU threshold | ADR 0051 |
| One source, three environments (Figure 1) | `bench/Cargo.toml` (profile), `bench/Cargo.lock` (Rayon, wasm-bindgen, wasm-bindgen-rayon), `bench/rust-toolchain.toml`, `bench/.cargo/config.toml` (WASM target features, `-Z build-std`), `bench/www/worker.js`, `bench/www/README.md`, ADR 0018 |
| The campaign and one run (Figure 2) | ADR 0048 (start delay), ADR 0019 (server, COOP/COEP), ADR 0034 (orchestrator), ADR 0037 (analysis), `paper/extended/sections/08-harness.tex` |
| Threads and timing (Methodology): workers on one shared memory, caller outside the pool, clock read inside the module | `bench/www/worker.js`, `bench/src/pool.rs`, `bench/src/measurement/measure.rs` (`timed_iteration`), `bench/src/wasm/performance_clock.rs`, `bench/README.md`, ADR 0018, ADR 0019 |
| Governor `performance` | every run's JSON in `data/raw/campaign-v3/` (`governor`), `data/checks/core-check/host-prepared.json` |
| 64 KB chunks grouped by Rayon's adaptive split (Workloads) | `bench/src/workloads/histogram/mod.rs` (`CHUNK_BYTES`), `bench/src/workloads/grain.rs` (`Grain::Adaptive`), `bench/src/workloads/gaussian.rs` (one row per chunk) |
| The two asymmetries removed by the second build | ADR 0069 |
| The time sharing adds is post hoc, added after the planned measure gave values below 1 | ADR 0078 |
| N = 8 as the level of the primary contrasts | ADR 0037 (D8: the campaign's maximum N) |
| Bytes moved per second by the filter at N = 8 (41 and 50 GB/s) | `data/tables/simd-v3/simd-v3-variants.csv` (`center_ns`, rows `baseline,native,8` and `avx2,native,8`), with 2 x 8192^2 bytes per pass (input read, output written; write-allocate not counted) |
| Kyriakou and Tselikas: "93.5 % of the performance of the equivalent Node.js implementation" | the abstract of the article (DOI 10.3390/electronics11193217) |
| Related work: work stealing, synchronization across platforms, timer coarsening | `bib/referencias.bib` (`blumofe1999`, `david2013`, `schwarz2017`; DOIs checked against Crossref) |
| The cold wake inside the timed region as a design choice; the warm entry | `bench/src/measurement/measure.rs`, `campaign-v3-fork-join.csv` (`par-iter`, `cold` and `warm`) |
| How a sleeping worker waits (futex natively, `memory.atomic.wait32` in WASM) | `bench/Cargo.lock` (rayon-core 1.13.0 with `wasm_sync`), the sources of `rayon-core` (`sync` is `wasm_sync` under `web_spin_lock`), `wasm_sync` 0.1.2 (`std::sync::Condvar` in workers) and the pinned toolchain's `std/src/sys/sync/futex/wasm.rs` |
| Idle C-states enabled, not controlled | `data/checks/core-check/host-prepared.json` (`hostState.cpuIdle`: POLL, C1 to C3 ACPI, none disabled), ADR 0083, ADR 0080 |
| Weak scaling against strong scaling at N = 8 (losses 456 and 424 µs; the cache confound, 2804 against 2825 µs), the one-thread weak input | `data/tables/weak-v3/weak-v3-scaling.csv` (`native,filter,...,8`), `campaign-v3-scaling.csv` (`native,filter,...,8`), ADR 0092 |
| How the engines' machine code was read; SpiderMonkey's baseline code not read; "TurboFan" from V8's dump names | `data/probes/engine-code/README.md`, `scripts/capture_chrome.py`, `scripts/capture_firefox.py` |
| Firefox's baseline compiler in Table 5 (411, 897, 384 and 327 ms) | `data/tables/tier-v3/tier-v3-arms.csv` (`firefox,hist-atomic,few,{1,256},{1,8},baseline`) |
| Why runs are paired by repetition index | `analysis/inference/robustness.py` (`paired_log_ratios`, `repairing_shares`) |
| The gate's slow early iterations, quoted next to W | ADR 0087 |
| Weak against strong scaling at N = 8 (loss 456 against 424 µs) and the cold wake at N = 1 (1.3 µs) | `weak-v3-scaling.csv` (`native,filter,...,1` and `...,8`), `campaign-v3-scaling.csv`, `campaign-v3-fork-join.csv` (`native,filter,1,par-iter,cold`) |
| Memory configuration and its peak (DDR5 at 4200 MT/s, two channels, 67.2 GB/s; 61% and 74%) | `data/checks/host-memory/README.md` |
| One worker's cold wake at N = 1 (170 µs, empty region on all workers) and its share of the overhead growth (about 80 of 222 µs) | `campaign-v3-fork-join.csv` (`native,filter,1,broadcast,cold`; `native,filter,{2,8},par-iter,cold`); the `par-iter` probe's 1.3 µs at N = 1 runs on the caller and wakes no worker (`bench/src/calibration/empty_par_iter.rs`) |
| Karp-Flatt with its intervals (0.018 [0.017, 0.019] at N = 2, 0.021 [0.021, 0.022] at N = 8) | `campaign-v3-karp-flatt.csv` (`native,filter,...,2` and `...,8`) |
| Cycle rises and their intervals (native 8.5 %, Chrome 4.9 %, Firefox 3.2 %) | `data/tables/perf-loop-v3/perf-loop-v3-rises.csv` (`*,filter,,8,cycles`) |
| Warm entry 5, 25 and 20 µs | `campaign-v3-fork-join.csv` (`*,all,8,par-iter,warm`) |
| Web Workers on OS threads; the coarsened resolution of a cross-origin isolated page | `bib/referencias.bib` (`mdnworkers`, `hrtime`; both pages opened on 2026-11-29) |
| Weak one-thread time 0.8 % below T1/8 (2804 against 2825 µs) | `weak-v3-scaling.csv` (`native,filter,...,1`, 2803710 ns), `campaign-v3-scaling.csv` (`native,filter,...,1`, 22600535 ns / 8) |
| Lines moved per add at k = 256 (1.23, 1.04, 0.90) | `data/tables/perf-v3/perf-v3-counters.csv` (`*,hist-atomic,256,8`, `read_hitm` + `rfo_hitm`) |
| Chrome's one-thread effect 0.88 at k = 256 from the slow control (local 1.23, atomic 1.09) | `campaign-v3-contrasts.csv` (`ABS,chrome,hist-{local,atomic},few,256,1`, `RQ2,chrome,hist-atomic,few,256,1`) |
| Overhead T_N - T_1/N 202 and 424 µs (Karp-Flatt) | `campaign-v3-scaling.csv` (`native,filter,...,{1,2,8}`) |
| Retries against the step (1.24 against 1.20) | `perf-v3-retries.csv` (0.242 extra locked loads per add), `campaign-v3-rq2-threads.csv` (`chrome,1,8`, 1.196) |
| Counters padded and aligned to 128 bytes | `bench/src/workloads/histogram/padded_counter.rs` (`repr(align(128))`) |
| Motivation: TensorFlow.js ships a threaded SIMD WASM backend | `bib/referencias.bib` (`tfjswasm`: the TensorFlow Blog post of 2020-09-02 by Yuan and Dukhan, opened 2026-11-29) |
| The WASM threads model: shared memory, atomics, wait/notify | `bib/referencias.bib` (`wasmthreads`: the proposal overview in WebAssembly/threads, opened 2026-11-29) |
| V8 emits every atomic add, sub, and, or and xor as a compare-and-swap loop (TurboFan, x64) and `lock xadd` for add (Liftoff) | `bib/referencias.bib` (`v8src`): V8 revision 712e1808 (15.5.35.25), the `v8_revision` of Chromium's `DEPS` at tag 155.0.8059.84; `ASSEMBLE_ATOMIC_BINOP` and `ATOMIC_BINOP_CASE` in `code-generator-x64.cc`, `VisitAtomicBinop` in `instruction-selector-x64.cc`, `LiftoffAssembler::AtomicAdd` in `liftoff-assembler-x64-inl.h` |
| What the degraded core and the gate imply (about 0.03 % and about 0.1 % against the interval 0.957 to 1.067) | ADR 0085, `campaign-v3-core-split.csv`, ADR 0087, `campaign-v3-contrasts.csv` (`RQ2,firefox,hist-atomic,few,1,8`, `primary_low`, `primary_high`) |
| Pilot decisions (Table 1) | ADR 0041 (image size, clock factor), 0043 (W), 0044 (thread counts), 0045 (mask), 0046 (headless), 0047 (runs), 0048 (start delay) |
| Method of the counters of the loop alone | ADR 0090, ADR 0091, `data/tables/perf-loop-v3/perf-loop-v3-counters.csv` |
| Method of the native probe | `data/probes/atomic-increment/README.md` |
| The replication and its reporting rule | ADR 0084 |
| The two factors and the time sharing adds (Table 3) | `campaign-v3-rq2-decomposition.csv` |
| Loss budget at N = 8 (Table 4) | `simd-v3-variants.csv` (`center_ns`, `excess_ns`, baseline rows), `perf-loop-v3-rises.csv` (filter cycles), `campaign-v3-fork-join.csv` (filter, `par-iter`, `cold`) |
| Firefox's slow last iteration (the count of runs is in the extended report) | counted from `data/raw/campaign-v3/*-filter-noise-n8-*.csv` (measured iteration 9 over the run's median above 1.05), as in the extended report |
| The dip at N = 6 and 7 | `campaign-v3-scaling.csv`, `data/tables/grain-threads-v3/grain-threads-v3-grains.csv`, ADR 0091 |
| Retries, HITMs and cycles per add at k = 256; engine arms at k = 256 | `data/tables/perf-v3/perf-v3-retries.csv`, `perf-v3-counters.csv`, `data/tables/tier-v3/tier-v3-arms.csv` |
| Small regions (Figure 6, including Chrome's N = 8 dip at side 4096), single-call control | `figures/cutoff-speedup-paper.pdf`, `cutoff-table.csv`, `cutoff-estimates.csv`, `cutoff-control-2048-v3-scaling.csv`, `cutoff-2048-v3-scaling.csv` |
| Lessons for browser benchmarking | ADR 0041 (clocks), 0045 (Chrome outside the mask), 0048 (start-up work), 0071 (Firefox self-update) |
| The degraded core and its share of the native runs | ADR 0085, `campaign-v3-core-split.csv` |
| The gate | ADR 0087 |
| Primary contrasts and their 99.5 % intervals (Table 2, RQ1) | `campaign-v3-contrasts.csv`, `campaign-v3-sensitivity.csv` (columns `primary_*`) |
| Time over native (ABS rows), speedup ratio by thread count (RQ1 rows), the RQ2 effect at every N, N = 1 included (RQ2 rows, Table 2 and Figure 5) | `campaign-v3-contrasts.csv`, `figures/campaign-rq2-effect.pdf` |
| The previous build's two filter contrasts, quoted in the threats | ADR 0079, ADR 0095 |
| The analysis plan's date and the later addition of the rank test | ADR 0037 |
| What the threads add to the RQ2 effect (Table 2, last column) | `campaign-v3-rq2-threads.csv` |
| The two factors of the RQ2 ratio and the time added by sharing | `campaign-v3-rq2-decomposition.csv` |
| Firefox's filter contrast with the mean of a run's iterations | `campaign-v3-sensitivity.csv` (`summary_mean_*`) |
| Time lost to the ideal per SIMD variant, bytes moved per second | `data/tables/simd-v3/simd-v3-variants.csv` (`excess_ns`, `center_ns`) |
| Mann-Whitney, Cliff's delta, re-pairings | `campaign-v3-robustness.csv` |
| Spread of the runs | `campaign-v3-distributions.csv` |
| Sequential references | `campaign-v3-sequential.csv` |
| Fork-join calibration: the cold empty parallel loop and the loss budget at N = 8 | `campaign-v3-fork-join.csv` (probe `par-iter`, phase `cold`), `campaign-v3-scaling.csv`, `perf-loop-v3-rises.csv` |
| Line transfers per update at k = 256 (HITMs) | `data/tables/perf-v3/perf-v3-counters.csv` (`rfo_hitm`, `read_hitm`, `cycles`) |
| Engine flags of the compiler campaign | `harness/campaigns/tier-v3.json` |
| Karp-Flatt | `campaign-v3-karp-flatt.csv` |
| Engine arms (Table 5, engine rows) | `data/tables/tier-v3/tier-v3-arms.csv`, ADR 0089 |
| Native probe (Table 5, probe rows) | `data/probes/atomic-increment/README.md` |
| Increment sequences, instructions per pixel of the listings | `data/probes/engine-code/README.md` |
| Retries per add, time against line transfers | `data/tables/perf-v3/perf-v3-retries.csv`, ADR 0091 |
| Counters of the loop alone (in the text of 4.3) | `data/tables/perf-loop-v3/`, ADR 0090, ADR 0091 |
| SIMD variants | `data/tables/simd-v3/simd-v3-variants.csv`, ADR 0091 |
| Private and packed atomics | `data/tables/extras-v3/extras-v3-scaling.csv`, ADR 0093 |
| Weak scaling | `data/tables/weak-v3/weak-v3-scaling.csv`, ADR 0092 |
| E-cores | `data/tables/hybrid-v3/hybrid-v3-scaling.csv`, ADR 0094 |
| Small regions | `data/tables/cutoff-v3/cutoff-table.csv`, `cutoff-estimates.csv`, `cutoff-model.csv` |
| Granularity | `data/tables/grain-v3/grain-points.csv`, `grain-best.csv`, ADR 0092 |
| Per-core check, the gate, the two builds | ADR 0085, ADR 0086, ADR 0087 |
| Pilot facts in the methodology (E-cores, headful, start delay, mask escape) | ADR 0045, ADR 0046, ADR 0048 |
| Threats to validity | ADR 0080, as amended by ADR 0085, 0087 and 0091 |

The extended report maps each of its sections to the decision records and tables behind it in
its appendix (Table "Where each section comes from").
