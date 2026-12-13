# Architecture Overview

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs refer to [`sources/references.md`](../sources/references.md)

This page gives a top-down view of the LX 7G100: what the chip is, how its main blocks fit together, and how it got to market. Deeper dives are in:

- [`truegpu-architecture.md`](truegpu-architecture.md): shader core, scheduling, and Lisuan's architectural claims
- [`memory-system.md`](memory-system.md): GDDR6 subsystem, compression, bandwidth analysis
- [`software-stack.md`](software-stack.md): drivers, APIs, NRSS, Linux, virtualization
- [`specifications.md`](specifications.md): the full spec sheet with sources
- [`../diagrams/7g100-architecture.drawio`](../diagrams/7g100-architecture.drawio): block diagram (open with [draw.io / diagrams.net](https://app.diagrams.net/))

---

## In one paragraph

The LX 7G100 is a monolithic 6 nm GPU (Reported: TSMC N6). It is built on **TrueGPU**, an architecture Lisuan says it designed from scratch, "from the instruction set to the compute core and software stack" (Official claim, [M2]). On paper it is a mid-range part: ~24.6 TFLOPS FP32, 192 TMUs, 96 ROPs, and 12 GB of GDDR6 on a 192-bit bus at 432 GB/s. It has **no ray-tracing hardware and no matrix/tensor units** (Reported). Its paper throughput exceeds an RTX 4060. Independent game testing in 2026, however, puts it at roughly **35–45 % of an RTX 4060**, around the level of a Radeon RX 580. That gap is the central open question of this repository (see [Why paper ≠ performance](#why-paper--performance)).

---

## Block-level view

The diagram below is a **logical** model assembled from official feature descriptions and reported unit counts. Lisuan has not published a block diagram. The grouping of units (e.g. how many CUs share a front-end or a ROP partition) is **unknown**, and is drawn as unknown.

```text
                 Host CPU / system memory
                           │  PCIe 4.0 ×16 (Reported)  · Resizable BAR + Above 4G required (Official)
┌──────────────────────────┴──────────────────────────────────────────────────────────┐
│ G100 die (TSMC N6, Reported)                                                         │
│                                                                                       │
│  Host interface / DMA ── Command processor & hardware scheduler                       │
│                          • up to 96 dependency-free tasks in flight (Official)        │
│                          • compute + 3D run concurrently (Official)                   │
│                          • dynamic task splitting / CU load balancing (Official)      │
│                                     │                                                 │
│  Geometry front-end ─────────────── • out-of-order primitive processing (Official)    │
│                                     │                                                 │
│  ┌──────────────────────── Shader array ────────────────────────┐                    │
│  │ 48 Compute Units (Reported) × 128 FP32 lanes (Inferred)      │                    │
│  │ = 6,144 FP32 lanes (Reported) @ ≤ 2.0 GHz (Reported)         │                    │
│  │ FP32/INT32 dual issue, ALU0/ALU1 balancing (Official)        │                    │
│  │ FP16 / INT8 math for NRSS (Official)                         │                    │
│  │ 192 TMUs (Reported) · "data balancing" of TEX/LSU (Official) │                    │
│  └──────────────────────────────┬───────────────────────────────┘                    │
│                                 │                                                     │
│  96 ROPs (Reported) ── L2 / last-level cache (size Unknown)                           │
│                                 │                                                     │
│  Memory controllers: 192-bit GDDR6 (Reported), likely 6 × 32-bit (Inferred)           │
│  lossless compression (Official) · block "matrix" memory layout (Official)            │
│                                                                                       │
│  Display engine: 4 × DP 1.4a, DSC, 8K60 HDR, FreeSync (Official)                      │
│  Media engine: HEVC 8K60 dec / 8K30 enc (Official) · AV1 dec 8K60 / enc 4K30 (Reported)│
│  Virtualization: SR-IOV, up to 16 vGPUs (Official)                                    │
│  NOT present: RT cores, matrix/tensor cores (Reported)                                │
└──────────────────────────────────┬──────────────────────────────────────────────────┘
                                   │ 192-bit @ 18 Gbps = 432 GB/s (Reported / Inferred)
                     12 GB GDDR6: 6 × 2 GB devices (Inferred)
```

### Key ratios (Inferred from reported counts)

| Ratio | LX 7G100 | RTX 3060 12GB | RTX 4060 | RX 7600 |
|---|---|---|---|---|
| FP32 lanes per TMU | 32 | 32 | 32 | 16 (32 with dual-issue counting) |
| TMUs per ROP | 2 | 2.33 | 2 | 2 |
| FP32 FLOP per byte of DRAM bandwidth | 56.9 | 35.4 | 55.6 | 75.5 |
| GDDR6 capacity | 12 GB | 12 GB | 8 GB | 8 GB |

On these ratios the 7G100 is a conventionally proportioned mid-range GPU. Its compute-to-bandwidth ratio is close to the RTX 4060's. The RTX 4060, however, has a 24 MB L2 to back that ratio. The 7G100's cache size is unknown.

---

## Feature checklist

| Feature | LX 7G100 | Status |
|---|---|---|
| Unified programmable shaders | Yes | Official (DX12/Vulkan 1.3 conformance implies it) |
| Compute APIs | OpenCL 3.0, Vulkan compute | Official |
| Hardware ray tracing | **No** (planned for gen 2) | Reported |
| Matrix / tensor units | **No** | Reported |
| AI upscaling | NRSS on general ALUs (FP16/INT8) | Official |
| Frame generation (vendor) | None announced. Third-party FSR 3 frame generation runs in games | Reported |
| Variable refresh | FreeSync | Official |
| Hardware video | HEVC, AV1 (reported), MPEG-1/2 decode | Official / Reported |
| GPU virtualization | SR-IOV, 16 VFs | Official |
| ECC memory | LX ULTRA only | Official |
| Confidential computing | LX ULTRA only | Official |

---

## Why paper ≠ performance

The paper specs sit between an RTX 3060 and an RX 6700 XT [M14]. Game results sit at RX 580 level. All of the explanations below are **Inferred** hypotheses for future testing, not established facts:

1. **Driver and compiler immaturity.** TrueGPU is a new ISA, so every DirectX/Vulkan shader goes through a brand-new compiler. Driver release notes are dominated by "game does not launch / renders incorrectly" fixes [L7]. That suggests the driver is still at the correctness stage, not the optimization stage. PCGH, however, found little change in performance after four months of drivers [M14].
2. **FLOP counting.** If the advertised 6,144 lanes include a dual-issue second slot (as AMD counts RDNA 3), sustained FP32 rate in real shaders could be close to half the peak. Lisuan describes dual issue of "FP32, INT32 and other" instructions [L5], but does not say whether two FP32 ops can co-issue.
3. **Cache hierarchy.** The 7G100 feeds 24.6 TFLOPS from 432 GB/s. Competing cards at this compute-to-bandwidth ratio rely on large on-die caches (24 MB L2 on RTX 4060, 32 MB Infinity Cache on RX 7600). Lisuan publishes no cache sizes.
4. **Front-end and scheduling.** Lisuan's own marketing focuses on scheduling: 96 tasks, load balancing, out-of-order primitives. That hints the company sees utilization (not peak throughput) as the hard problem.
5. **Synthetic vs game gap.** In 3DMark the card reaches ~76 % of an RTX 4060 (geometric mean of 7 tests). In games it reaches ~41 % (Chaowanke) or ~44 % (PCGH). Optimizing for well-known benchmarks first is a common pattern for new GPU vendors.

See [`../benchmarks/gaming-performance.md`](../benchmarks/gaming-performance.md) and [`comparisons.md`](comparisons.md) for the data.

---

## Company and product timeline

| Date | Event | Status | Source |
|---|---|---|---|
| 2021 | Lisuan Technology (砺算科技, Shanghai) founded by three former S3 Graphics employees. Founders listed as Xuan Yifang, Kong Dehai, Niu I-Sing. G100 work starts, targeting a 2023 launch | Reported | [M1], [M12], [M17] |
| 2024 | Company close to bankruptcy. Rescued in August 2024 by ~328 M CNY from Dosilicon (东芯股份) and other investors. Tom's Hardware reports US$27.7 M from Dosilicon | Reported | [M1], [M17] |
| 2025-05-29 | Lisuan announces on WeChat that the G100 has powered on (risk production) | Reported | [M1] |
| 2025-06 | Early Geekbench listing: 32 CUs, 300 MHz, 256 MB, ~15,000 points (GTX 660 Ti level); described as A0-stepping silicon | Reported | [M4], [M17] |
| 2025-07 | Newer listing: 48 CUs, 2 GHz, 12 GB, ~111,000 OpenCL points | Reported | [M4], [M17] |
| 2025-07-26 | 7G100 series unveiled: 7G106 (gaming) and 7G105 (pro/AI). Sampling planned for August, mass production for September 2025 | Reported | [M2], [M3] |
| 2025-08-31 | Dosilicon holds 35.87 %; post-money valuation 4.21 B CNY | Reported | [M17] |
| 2025-12 | First batch of G100 products shipped to customers | Reported | [M17] |
| 2026-02-27 | Freedo "Yuan S800" server all-in-one with Lisuan GPU enters mass production (partner announcement) | Official | [L11] |
| 2026-03-05 / 13 | AWE 2026 (Shanghai): public sale of Lisuan eXtreme cards announced | Official | [L9] |
| 2026-03-15 | Product pages updated. 7G105 name retired; LX ULTRA/PRO/MAX specs published | Reported | [M5] |
| 2026-03-17 | LX 7G100 pre-orders open | Reported | [M5] |
| 2026-04-24 | Microsoft WHQL certification (first Chinese GPU maker) | Reported | [M6], [M7] |
| 2026-05-18 | First public drivers: Windows WHQL v29.0.2260.76, Pilot v30.0.2260.101, Ubuntu v262.2.0.56 | Official | [L6] |
| 2026-05-20 | First independent review (Chaowanke, Bilibili), Founders Edition unit No. 55 | Reported | [M8], [M18] |
| 2026-05-22 | Founders Edition on sale on JD.com, 3,299 CNY, 1,000 units; 30,000+ pre-orders in 48 h | Reported | [M11], [M12] |
| 2026-06-18 | Retail launch in China; LX PRO and LX ULTRA launch | Reported | [M5], [M12] |
| 2026-09-24 | PCGH 14-game test: LX 7G100 at 34 % of RTX 5060, just above RX 580 | Reported | [M14] |
| 2026-10-29 | Driver v30.0.2260.896: 58 changes, FreeSync toggle, MPEG-1/2 decode | Official | [L7] |
| 2026-11 / 12 | Company news: World Computing Conference, IC China 2026, two automotive tenders, spatial-computing partnership | Official | [L9] |

---

## Open questions

These are tracked in [`../notes/research-log.md`](../notes/research-log.md):

- Die size, transistor count, and package
- L1/L2 cache sizes and organization ("Ultimate Cache" claim)
- Whether the 6,144-lane count includes dual-issue slots
- CU grouping (shader engines / ROP partitions)
- Measured power draw and efficiency
- Whether the second-generation part adds ray tracing, as reportedly told to a reviewer

---

## Sources used

[L5] [L6] [L7] [L9] [L11] · [M1] [M2] [M3] [M4] [M5] [M6] [M7] [M8] [M11] [M12] [M14] [M17] [M18]: see [`sources/references.md`](../sources/references.md).
