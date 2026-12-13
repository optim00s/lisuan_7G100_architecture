# Comparisons

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs refer to [`sources/references.md`](../sources/references.md)

This page compares the LX 7G100 with mainstream NVIDIA, AMD, and Intel GPUs and with another Chinese consumer GPU. LX 7G100 values carry their own status (see [`specifications.md`](specifications.md)). Comparison-card specifications are the vendors' published reference specs [C1]. Performance numbers come from independent testing [M14]. All ratios and efficiency figures are **Inferred** (calculated here).

---

## Specification comparison

| | **LX 7G100** | RTX 3060 12GB | RTX 4060 | RTX 5060 | RX 7600 | Arc B580 | RX 580 8GB |
|---|---|---|---|---|---|---|---|
| Vendor / arch | Lisuan / TrueGPU | NVIDIA / Ampere | NVIDIA / Ada | NVIDIA / Blackwell | AMD / RDNA 3 | Intel / Xe2 | AMD / Polaris |
| Process | TSMC N6 (Reported) | Samsung 8N | TSMC 4N | TSMC 4N | TSMC N6 | TSMC N5 | GF 14 nm |
| FP32 lanes | 6,144 (Reported) | 3,584 | 3,072 | 3,840 | 2,048 (4,096 dual-issue) | 2,560 | 2,304 |
| Boost clock | ~2.0 GHz (Reported) | 1.78 GHz | 2.46 GHz | 2.50 GHz | 2.66 GHz | 2.67 GHz | 1.34 GHz |
| Peak FP32 | **24.6 TFLOPS** | 12.7 | 15.1 | 19.2 | 21.8 | 13.7 | 6.2 |
| TMUs / ROPs | 192 / 96 (Reported) | 112 / 48 | 96 / 48 | 120 / 48 | 128 / 64 | 160 / 80 | 144 / 32 |
| Memory | 12 GB GDDR6 | 12 GB GDDR6 | 8 GB GDDR6 | 8 GB GDDR7 | 8 GB GDDR6 | 12 GB GDDR6 | 8 GB GDDR5 |
| Bus / bandwidth | 192-bit / 432 GB/s | 192-bit / 360 GB/s | 128-bit / 272 GB/s | 128-bit / 448 GB/s | 128-bit / 288 GB/s | 192-bit / 456 GB/s | 256-bit / 256 GB/s |
| Large cache | Unknown | 3 MB L2 | 24 MB L2 | 32 MB L2 | 32 MB IC | 18 MB L2 | 2 MB L2 |
| Board power | 225 W (Reported) | 170 W | 115 W | 145 W | 165 W | 190 W | 185 W |
| PCIe | 4.0 ×16 | 4.0 ×16 | 4.0 ×8 | 5.0 ×8 | 4.0 ×8 | 4.0 ×8 | 3.0 ×16 |
| HW ray tracing | **No** | Yes | Yes | Yes | Yes | Yes | No |
| Matrix units | **No** | Yes | Yes | Yes | WMMA on ALUs | XMX | No |
| Vendor upscaler | NRSS | DLSS | DLSS 3 | DLSS 4 | FSR | XeSS | FSR (ALU) |
| Launch | 2026 | 2021 | 2023 | 2025 | 2023 | 2024 | 2017 |

**Takeaway (Inferred):** on paper the LX 7G100 has the **highest FP32 rate, most TMUs and ROPs, and joint-most VRAM** in this table. It also has the oldest feature set: no RT, no matrix units, DisplayPort only. The RX 7600 is the most direct process-node peer, since both are on TSMC N6.

---

## Measured game performance (PCGH, 14 games, 2026)

PC Games Hardware tested the LX 7G100 against 16 other cards in a 14-game suite. The test was published about four months after launch, after several driver updates. Figures via Tom's Hardware [M14]. The original PCGH article [M15] could not be accessed directly (bot protection).

| Graphics card | 14-game index | vs RTX 5060 | vs RTX 4060 *(Inferred)* |
|---|---|---|---|
| GeForce RTX 5060 | 33.0 | 100 % | 131 % |
| Arc B580 | 31.6 | 96 % | 125 % |
| Radeon RX 9060 | 31.2 | 94 % | 124 % |
| Radeon RX 7600 XT | 28.8 | 87 % | 114 % |
| Arc A770 16GB | 27.1 | 82 % | 108 % |
| Arc B570 | 26.8 | 81 % | 106 % |
| Radeon RX 7600 | 25.8 | 78 % | 102 % |
| GeForce RTX 4060 | 25.2 | 76 % | 100 % |
| GeForce RTX 5050 | 24.9 | 75 % | 99 % |
| GeForce RTX 3060 12GB | 23.3 | 71 % | 92 % |
| Radeon RX 5700 XT | 22.1 | 67 % | 88 % |
| GeForce GTX 1080 Ti | 21.7 | 66 % | 86 % |
| Radeon RX 6600 | 20.0 | 61 % | 79 % |
| GeForce RTX 2060 | 17.2 | 52 % | 68 % |
| **LX 7G100** | **11.1** | **34 %** | **44 %** |
| Radeon RX 580 | 10.6 | 32 % | 42 % |
| GeForce GTX 1060 6GB | 9.0 | 27 % | 36 % |

**Status: Reported** (index values, % vs RTX 5060) / **Inferred** (% vs RTX 4060).

Key relative positions:

- **+5 % vs RX 580** and **+23 % vs GTX 1060 6GB** [M14]
- **−35 % vs RTX 2060** (the 7G100 reaches 65 % of an RTX 2060) [M14]
- An **RTX 3060 12GB is ~2.1× faster** [M14]
- **~44 % of an RTX 4060**, the card Lisuan originally said it matched [M2]

---

## Efficiency per TFLOP and per GB/s

How much game performance each card extracts from its paper resources (**Inferred**: PCGH index ÷ vendor peak FP32 or DRAM bandwidth):

| Card | Index | Peak FP32 (TFLOPS) | Index per TFLOP | Bandwidth (GB/s) | Index per 100 GB/s |
|---|---|---|---|---|---|
| GeForce RTX 2060 | 17.2 | 6.45 | 2.67 | 336 | 5.12 |
| Arc B580 | 31.6 | 13.67 | 2.31 | 456 | 6.93 |
| GeForce GTX 1060 6GB | 9.0 | 4.37 | 2.06 | 192 | 4.69 |
| GeForce RTX 3060 12GB | 23.3 | 12.74 | 1.83 | 360 | 6.47 |
| GeForce RTX 5060 | 33.0 | 19.18 | 1.72 | 448 | 7.37 |
| Radeon RX 580 | 10.6 | 6.17 | 1.72 | 256 | 4.14 |
| GeForce RTX 4060 | 25.2 | 15.11 | 1.67 | 272 | 9.26 |
| Radeon RX 7600 | 25.8 | 21.75 | 1.19 | 288 | 8.96 |
| **LX 7G100** | **11.1** | **24.58** | **0.45** | **432** | **2.57** |

The LX 7G100 turns each TFLOP into roughly **a quarter** of the game performance that established GPUs manage (0.45 vs 1.2–2.7). It also gets the least performance per GB/s of bandwidth. Two observations:

- The RX 7600 also scores low per TFLOP (1.19). That is because AMD counts RDNA 3's dual-issue slot in its peak. If TrueGPU's 6,144 lanes are counted the same way, the 7G100's "fair" index per TFLOP would be about 0.9. That is still well below every other card. Dual-issue counting alone cannot explain the gap.
- Equally low efficiency per TFLOP **and** per GB/s points away from a single hardware bottleneck. It points towards **utilization**: shader compiler quality, scheduling, cache behaviour, and driver overhead. Lisuan's own marketing highlights exactly these areas (see [`truegpu-architecture.md`](truegpu-architecture.md)).

---

## Synthetic vs real-world gap

| Metric (7G100 as % of RTX 4060) | Value | Source |
|---|---|---|
| Lisuan claim, 3DMark Fire Strike (July 2025) | ≈ 100 % | [M2] (vendor claim) |
| Chaowanke, 3DMark geomean of 7 tests (May 2026) | ≈ 76 % | [M8] → Inferred |
| Chaowanke, 9-game 1080p geomean (May 2026) | ≈ 41 % | [M8] → Inferred |
| PCGH 14-game index (Sept 2026) | ≈ 44 % | [M14] → Inferred |

Two independent game test suites, months and driver versions apart, agree within a few points (41 % vs 44 %). 3DMark overstates game performance by roughly 1.8×. See [`../benchmarks/synthetic-benchmarks.md`](../benchmarks/synthetic-benchmarks.md) and [`../benchmarks/gaming-performance.md`](../benchmarks/gaming-performance.md).

---

## Price comparison (China, launch window)

| Card | Price | Status | Source |
|---|---|---|---|
| LX 7G100 Founders Edition | 3,299 CNY (≈ US$480) | Reported | [M8], [M9], [M13] |
| LX 7G100 (pre-order price seen) | 2,969 CNY | Reported | [M9] |
| GeForce RTX 5060 Ti (China street price) | 2,999–3,099 CNY | Reported | [M9] |

**Inferred:** at launch pricing the LX 7G100 cost about the same as an RTX 5060 Ti while delivering roughly RTX 3060-minus / RX 580-plus performance. Reviewers agreed the price made it a poor buy on performance alone [M8], [M9], [M10]. Its value is as a domestic-supply product and as a milestone.

---

## Other Chinese GPU vendors

| | **Lisuan LX 7G100** | **Moore Threads MTT S80** |
|---|---|---|
| Founded | 2021 | 2020 (founder: Zhang Jianzhong, ex-NVIDIA China GM) [M1] |
| Launch | 2026 | Late 2022 |
| Architecture | TrueGPU (in-house) | MUSA (in-house) |
| FP32 lanes / peak | 6,144 / 24.6 TFLOPS | 4,096 / 14.4 TFLOPS |
| Memory | 12 GB GDDR6, 192-bit, 432 GB/s | 16 GB GDDR6, 256-bit, 448 GB/s |
| Host interface | PCIe 4.0 ×16 | PCIe 5.0 ×16 |
| Board power | 225 W | 255 W |
| DX12 at launch | Yes | No; arrived later via drivers [M8] |
| WHQL | Yes (2026) | Not known |
| Launch-day game compatibility | Broad; few crashes [M8], [M10] | Narrow; improved over many months of drivers [M8], [M10] |

MTT S80 figures are Moore Threads' published specs [C1]. Comparison context: **Reported** ([M8], [M10]).

Other Chinese GPU efforts mentioned in coverage: **Biren** (founded 2019, data-centre GPUs, not consumer graphics) and **Zhaoxin** (integrated graphics) [M1], [M2]. Tom's Hardware notes that some Chinese GPU firms license Imagination (PowerVR) IP, whereas Lisuan and Moore Threads claim in-house architectures [M1].

**Takeaway (Reported / Inferred):** among Chinese consumer GPUs, the LX 7G100 is the first with WHQL drivers and broad DX12 game compatibility at launch. In absolute performance it remains a generation or more behind mainstream NVIDIA/AMD/Intel products.

---

## Sources used

[M1] [M2] [M8] [M9] [M10] [M13] [M14] [M15] · [C1]: see [`sources/references.md`](../sources/references.md).
