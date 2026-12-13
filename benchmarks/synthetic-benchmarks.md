# Synthetic Benchmarks

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs refer to [`sources/references.md`](../sources/references.md)

Synthetic results for the LX 7G100 come from three kinds of source:

1. **Vendor claims** (Lisuan, July 2025): Official, not independently reproduced
2. **Leaked listings** (Geekbench, 2025): Reported
3. **Independent testing** (Chaowanke on Bilibili, May 2026): Reported

---

## 1. Lisuan's claimed results (July 2025 unveiling)

| Benchmark | LX 7G100 (7G106) | Lisuan's comparison | Status | Source |
|---|---|---|---|---|
| 3DMark Fire Strike | **26,800** | "On par with RTX 4060" | Official (vendor claim) | [M2], [M3], [M17] |
| 3DMark Steel Nomad | **2,256** (Notebookcheck: 2,268) | — | Official (vendor claim) | [M2], [M3] |
| Geekbench 6 OpenCL | **111,290** | "~10 % ahead of RTX 4060" | Official (vendor claim) | [M2], [M17] |

> **Label mix-up in some coverage:** Wccftech's April 2026 article lists "Steel Nomad 26,800" and "Fire Strike 2,256", alongside RX 9060 XT 38,254 and RTX 5060 37,402 [M6]. Every other source pairs 26,800 with Fire Strike. Those competitor numbers are in the Fire Strike range too, so the labels in that article are swapped.

---

## 2. Leaked Geekbench listings (2025)

| Date | Configuration seen | Score | Comparable to | Status | Source |
|---|---|---|---|---|---|
| June 2025 | 32 CUs, 300 MHz, 256 MB memory (A0 engineering silicon) | ~15,000 (15,524 in one report) OpenCL | GTX 660 Ti | Reported | [M4], [M17] |
| July 2025 | 48 CUs, ~2 GHz, 12 GB | ~111,000 OpenCL | RTX 4060 (OpenCL); Wikipedia also notes "10 % slower than RTX 5060" | Reported | [M4], [M17] |

The June listing was widely reported as "China's 6 nm GPU performs like a GTX 660 Ti". It reflected early silicon at a fraction of final clocks and memory, not the retail product.

---

## 3. Independent 3DMark testing (Chaowanke, May 2026)

Chaowanke (潮玩客) reviewed Founders Edition unit No. 55 at launch on the launch drivers [M8], [M18]. The source table normalizes the **LX 7G100 to 100 %** and shows each competitor relative to it [M8]:

| Test | RTX 4060 | RTX 3060 | Arc B580 | RX 6600 XT |
|---|---|---|---|---|
| Fire Strike | 125.57 % | 95.85 % | 159.87 % | 124.02 % |
| Fire Strike Extreme | 133.52 % | 105.17 % | 172.01 % | 135.81 % |
| Fire Strike Ultra | 118.46 % | 103.28 % | 174.15 % | 135.45 % |
| Steel Nomad (DX12) | 114.56 % | 97.98 % | 151.25 % | 88.64 % |
| Steel Nomad (Vulkan) | 177.98 % | 155.74 % | 237.23 % | 136.87 % |
| Time Spy | 132.49 % | 108.50 % | 176.06 % | 117.41 % |
| Time Spy Extreme | 128.32 % | 104.90 % | 178.37 % | 111.29 % |

Status: **Reported** [M8].

### Inverted: LX 7G100 as a percentage of each card (Inferred)

| Test | vs RTX 4060 | vs RTX 3060 | vs Arc B580 | vs RX 6600 XT |
|---|---|---|---|---|
| Fire Strike | 80 % | 104 % | 63 % | 81 % |
| Fire Strike Extreme | 75 % | 95 % | 58 % | 74 % |
| Fire Strike Ultra | 84 % | 97 % | 57 % | 74 % |
| Steel Nomad (DX12) | 87 % | 102 % | 66 % | **113 %** |
| Steel Nomad (Vulkan) | **56 %** | **64 %** | **42 %** | 73 % |
| Time Spy | 75 % | 92 % | 57 % | 85 % |
| Time Spy Extreme | 78 % | 95 % | 56 % | 90 % |
| **Geometric mean** | **76 %** | **92 %** | **57 %** | **83 %** |

Calculated as 100 ÷ (competitor %).

### Observations (Inferred)

- **The 3DMark result is roughly RTX 3060-class** (92 % of an RTX 3060, 76 % of an RTX 4060). Lisuan's own Fire Strike claim ("on par with RTX 4060") was **not reproduced**: independent Fire Strike puts the card at 80 % of an RTX 4060.
- **The Vulkan path is much weaker than DX12.** In Steel Nomad, the 7G100 falls from 87 % (DX12) to 56 % (Vulkan) of an RTX 4060. The hardware is the same, so the difference is in the driver's Vulkan implementation.
- **Best relative result:** Steel Nomad DX12, where it beats the RX 6600 XT (113 %). Steel Nomad is the newest test and the one most likely to have been a driver-optimization target.
- **The synthetic-to-game gap is large.** In the same reviewer's 1080p game suite, the 7G100 reaches only ~41 % of an RTX 4060 (see [`gaming-performance.md`](gaming-performance.md)). That is about half its 3DMark standing.

Other secondary summaries describe the card as "roughly on par with the RTX 2060 12 GB in Time Spy / Time Spy Extreme" and "between RX 6600 and RTX 3060 in Steel Nomad Light". Those summaries could not be traced to a primary table, so they are **Unverified**.

---

## 4. Compute benchmarks

| Benchmark | Result | Status | Source |
|---|---|---|---|
| Geekbench 6 OpenCL | 111,290 (vendor) / ~111,000 (leak) | Official / Reported | [M2], [M4] |
| Geekbench 6 Vulkan | Not found | Unknown | — |
| AI inference (LSRT) | No public numbers | Unknown | — |

---

## Wanted: tests not yet found

- Independent Geekbench 6 OpenCL/Vulkan runs on retail cards with current drivers
- 3DMark results on recent drivers (v30.0.2260.773 / .896), to track driver-driven change since May 2026
- Microbenchmarks: cache sizes and latency, FP32 vs FP32+INT32 throughput (to settle the dual-issue question), fill rate, memory bandwidth efficiency
- Power draw during 3DMark (perf/W)

---

## Sources used

[M2] [M3] [M4] [M6] [M8] [M17] [M18]: see [`sources/references.md`](../sources/references.md).
