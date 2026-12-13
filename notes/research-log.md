# Research Log

A dated record of what was checked, what was found, how conflicts were resolved, and what remains open. Newest entries first.

---

## 2026-12-13: Full documentation pass

**Scope:** filled every file planned in the README structure (`docs/`, `diagrams/`, `benchmarks/`, `sources/`, `notes/`) and re-verified every row of the original README tables.

### Sources checked

- **Lisuan official site** (Chinese), read directly: LX 7G100 / ULTRA / PRO / MAX product pages, "Core architecture" page, driver center (Windows + Ubuntu), v30.0.2260.896 release notes, FAQ, news list, company profile. → [L1]–[L11]
- **Media**, read directly: Tom's Hardware (5 articles, 2025-05 → 2026-09), Notebookcheck, Igor'sLAB, Wccftech (2), VideoCardz, TechSpot, Lowyat (2), Gizmodo Japan, Geektopia, Wikipedia.
- **Blocked** (bot protection / HTTP 403): PC Games Hardware (review and news), TechPowerUp, TweakTown, Tom's Hardware Italia. PCGH's benchmark data was taken from Tom's Hardware's report [M14]. Bot checks were not bypassed.

### Corrections to the original README

| Original README claim | Finding | New status |
|---|---|---|
| "Ultimate Cache", Official | Not on any current Lisuan page (product pages, architecture page, release notes) and not in any media report found. It may have come from an earlier page version or a translation | **Unverified** |
| "Lossless data compression", Official | Confirmed, but on the LX PRO and LX MAX pages (same chip), not the LX 7G100 page | Official (LX series) |
| "Resizable BAR: Supported", Official | Confirmed and stronger: the driver install notes tell users to enable ReBAR **and** Above 4G decoding | Official (required) |
| "Interface PCIe 4.0", Official | PCIe 4.0 ×16 is on the LX PRO/MAX pages; the LX 7G100 page itself does not list PCIe | Official (LX series) / Reported (7G100) |
| "Process node 6nm", Reported | Reported as TSMC N6 by multiple outlets. An early (May 2025) Tom's article speculated SMIC | Reported (TSMC N6) |
| "Performance target around RTX 4060-class" | Independent results: ~41–44 % of RTX 4060 in games, ~76 % in 3DMark | Replaced with measured data |
| "Launch / availability: reported China launch schedule" | Pre-orders 2026-03-17; FE sale 2026-05-20/22 on JD.com; retail 2026-06-18 | Reported, with dates |
| "WHQL certification reported" | Certificate image dated 2026-04-24; first Chinese GPU maker with WHQL | Reported |
| "API support DirectX 12" | Confirmed Official. Some aggregators claim "DX12 Ultimate", which is impossible without DXR hardware | Official (DX12); DX12U = not supported (Inferred) |

### Discrepancies resolved (see [`docs/specifications.md`](../docs/specifications.md#discrepancies))

- **Fire Strike vs Steel Nomad label swap** in one Wccftech article → kept Fire Strike 26,800 / Steel Nomad 2,256.
- **Concurrent tasks 48 vs 96** → official page now says 96; the earlier 48 is kept as history.
- **8-pin vs 12-pin vs 16-pin** → majority says 1 × 8-pin; Unverified until a teardown.
- **1,000 vs 30,000 units** → different scopes: Founders Edition run vs total pre-orders.
- **Chaowanke table versions**: VideoCardz and Wccftech transcriptions differ. VideoCardz has cleaner settings labels and says *Horizon Forbidden West*; Wccftech has more titles but garbled labels and an inconsistent Hogwarts Legacy row. Primary table: VideoCardz; Wccftech extras shown separately as lower confidence.

### Derived (Inferred) numbers computed

| Quantity | Value | Method |
|---|---|---|
| Peak FP32 | 24.58 TFLOPS | 6,144 × 2 × 2.0 GHz |
| Fill-rate cross-check | 192 GP/s, 384 GT/s | 96 ROPs and 192 TMUs × 2.0 GHz → matches official LX ULTRA figures exactly |
| Memory bandwidth | 432 GB/s | 192 bit × 18 Gbps ÷ 8 |
| DRAM devices | 6 × 2 GB x32 | 192-bit ÷ 32, 12 GB ÷ 6 |
| 3DMark vs RTX 4060 | 76 % | Geomean of 7 inverted Chaowanke ratios |
| Games vs RTX 4060 (Chaowanke) | 40.6 % | Geomean of 9 titles |
| Games vs RTX 4060 (PCGH) | 44 % | 11.1 ÷ 25.2 |
| Game index per TFLOP | 0.45 (others 1.2–2.7) | PCGH index ÷ peak FP32 |

### Key insight from this pass

The 7G100's problem is **utilization, not resources**. It has the highest paper FP32, the most TMUs and ROPs, and bandwidth within 4 % of the best among its price peers (432 vs 448–456 GB/s). Yet it converts each TFLOP and each GB/s into the least game performance in PCGH's 17-card comparison. Two independent game suites agree (41 % vs 44 % of RTX 4060), and PCGH reports little change after four months of drivers. Candidate causes, in order of how testable they are:

1. Shader-compiler and driver maturity (Vulkan path notably weaker than DX12 in Steel Nomad)
2. Cache hierarchy (unknown L2 size at a high FLOP-per-byte ratio)
3. FLOP accounting (whether 6,144 lanes count a dual-issue slot)
4. Front-end / scheduling efficiency

---

## Open questions

| # | Question | Why it matters | How to answer |
|---|---|---|---|
| 1 | L1/L2 cache sizes; does "Ultimate Cache" exist? | Explains bandwidth efficiency | Cache-latency microbenchmark (e.g. Vulkan/OpenCL pointer chase) |
| 2 | Do the 6,144 lanes include a dual-issue slot? | Decides whether the "real" peak is ~24.6 or ~12.3 TFLOPS | FP32-only FMA throughput test vs FP32+INT32 mixed test |
| 3 | Die size, transistor count | Area efficiency vs RX 7600 (also N6) | Die shot / teardown |
| 4 | CU grouping, ROP partitions | Block diagram accuracy | Vendor disclosure or microbenchmarks |
| 5 | Measured board power, idle and load | Perf/W | Review with PCIe power measurement |
| 6 | Power connector (8-pin vs 12-pin) | Spec accuracy | Retail-card photos / teardown |
| 7 | NRSS algorithm and image quality | Upscaler competitiveness | Image-quality comparison vs FSR/XeSS |
| 8 | Performance on drivers from v30.0.2260.896 onwards | Is the "flatlined" verdict still true? | Re-run a fixed game subset |
| 9 | Linux driver updates beyond v262.2.0.56 | Linux viability | Check driver center periodically |
| 10 | Second-generation TrueGPU (RT support?) | Roadmap | Watch Lisuan news [L9] |

---

## Method notes

- Status labels follow the README's research rule. When a value is vendor-published but not independently reproduced (e.g. Lisuan's benchmark claims), it is labelled **Official (vendor claim)** so that "Official" is never read as "verified".
- Comparison-card specs come from vendor reference specifications (via TechPowerUp's database [C1]).
- Lisuan's site is in Chinese. Translations are ours, and the original Chinese terms are kept beside key features (e.g. 智能双发射) so they can be checked.
- Diagrams use visual encoding for status: solid green = Official, blue dashed = Reported, orange dotted = Inferred, grey = Unknown.

---

## 2026-05-10: Repository created

Initial README with the research rule, a first spec table, and a planned directory structure.
