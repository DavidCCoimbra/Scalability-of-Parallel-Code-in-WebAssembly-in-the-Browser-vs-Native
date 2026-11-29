# Host memory

The memory configuration of the measuring machine, which the per-run host state does not record
(reading the DIMM layout needs root, see ADR 0083).

| Field | Value |
|---|---|
| Modules | 4 x 16 GB DDR5 |
| Configured speed | 4200 MT/s |
| Channels | 2 (two modules per channel) |
| Theoretical peak | 4200 MT/s x 8 bytes x 2 channels = 67.2 GB/s |

Read by the author on the PC with `dmidecode -t memory` on 2026-11-29, after the `measured/v3`
campaigns. The author changed no firmware or memory setting since the
campaigns; the environment scripts run before each session (`harness/env/`) set the CPU state only,
not the memory. The paper uses it to put the filter's
41 and 50 GB/s at N = 8 in context (61% and 74% of the peak).
