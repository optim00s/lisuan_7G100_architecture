# Lisuan Tech 7G100 Architecture

A technical research repository for studying the **Lisuan Tech LX 7G100 / G100 GPU architecture**: its public specifications, software stack, memory system, and benchmarks, and how it compares with NVIDIA, AMD, Intel, and other Chinese GPU vendors.

> This repository is an independent research project. It is not affiliated with Lisuan Tech.
>
> **Last updated: 2026-12-13.** Every claim is labelled by evidence level (see [Research Rule](#important-research-rule)) and traced to [`sources/references.md`](sources/references.md).

---

## Research Status

| Area | Status | Document |
|---|---|---|
| Product identity | ✅ Complete | [`docs/specifications.md`](docs/specifications.md#naming) |
| Public specifications | ✅ Complete (die size, cache sizes, official clocks still unpublished) | [`docs/specifications.md`](docs/specifications.md) |
| TrueGPU architecture | ✅ Documented from official claims and reported unit counts; ISA-level details unknown | [`docs/truegpu-architecture.md`](docs/truegpu-architecture.md) |
| Memory system | ✅ Documented; cache hierarchy unknown | [`docs/memory-system.md`](docs/memory-system.md) |
| Software stack | ✅ Complete (drivers through v30.0.2260.896, 2026-10-29) | [`docs/software-stack.md`](docs/software-stack.md) |
| Benchmarks | ✅ Complete (vendor claims + two independent test suites) | [`benchmarks/`](benchmarks/) |
| Diagrams | ✅ Complete | [`diagrams/`](diagrams/) |
| Comparison with RTX / Radeon / Arc | ✅ Complete | [`docs/comparisons.md`](docs/comparisons.md) |
| Architecture overview | ✅ Complete | [`docs/architecture-overview.md`](docs/architecture-overview.md) |

Open questions (cache sizes, dual-issue FLOP counting, die size, power) are tracked in [`notes/research-log.md`](notes/research-log.md#open-questions).

---

## What is Lisuan LX 7G100?

**Lisuan LX 7G100** is a consumer GPU from Lisuan Tech's **Lisuan eXtreme (LX)** series. The LX series also includes the professional **LX ULTRA** (server, 24 GB ECC, 16-way vGPU), **LX PRO** (workstation, 24 GB), and **LX MAX** (workstation, 12 GB).

According to Lisuan's official product pages, the LX series is based on the company's self-developed **TrueGPU™ architecture**. It targets graphics rendering, gaming, AI PC workloads, digital twins, AR/VR, professional design, cloud rendering, and virtualization.

The card uses the **G100** GPU (first-generation TrueGPU, reported as TSMC 6 nm). It was unveiled in July 2025 as the "7G106". It went on sale in China in May–June 2026 at 3,299 CNY (Founders Edition). It is the first Chinese GPU with Microsoft WHQL-certified drivers.

---

## Key Findings

1. **Strong paper specs.** ~24.6 TFLOPS FP32 (6,144 lanes at 2.0 GHz), 192 TMUs, 96 ROPs, 12 GB GDDR6 at 432 GB/s. That is more raw compute than an RTX 4060 or RTX 5060. *(Reported / Inferred)*
2. **Weak game performance.** Two independent test suites agree: about **41–44 % of an RTX 4060** in games, roughly **Radeon RX 580** level. It reaches **34 % of an RTX 5060** in PCGH's 14-game index. *(Reported)* See [`benchmarks/gaming-performance.md`](benchmarks/gaming-performance.md).
3. **3DMark overstates it.** ~76 % of an RTX 4060 in 3DMark versus ~41 % in games from the same reviewer. Lisuan's own "RTX 4060-class" Fire Strike claim was not reproduced. *(Inferred from Reported data)*
4. **Utilization, not resources, is the bottleneck.** It converts each TFLOP into about a quarter of the game performance of established GPUs, and gets the lowest performance per GB/s in a 17-card comparison. Driver/compiler maturity, cache hierarchy, and FLOP accounting are the leading hypotheses. *(Inferred)* See [`docs/comparisons.md`](docs/comparisons.md#efficiency-per-tflop-and-per-gbs).
5. **Software is the real achievement.** WHQL drivers, broad DX12 game compatibility at launch, and monthly driver releases (WHQL v29.x and Pilot v30.x branches) are a much stronger start than earlier Chinese consumer GPUs. *(Official / Reported)*
6. **Missing features.** No ray-tracing units (reportedly planned for gen 2), no matrix/tensor units, so no DirectX 12 Ultimate. NRSS upscaling runs on FP16/INT8 shader ALUs. *(Reported / Official / Inferred)*

---

## Current Known Information

### Officially Listed Features

| Feature | Information | Status |
|---|---|---|
| Product series | Lisuan eXtreme LX | Official |
| Consumer model | LX 7G100 | Official |
| Architecture | TrueGPU™ | Official |
| Memory type | GDDR6 | Official |
| Memory capacity | 12GB | Official |
| Display output | 4× DisplayPort 1.4a | Official |
| Display capability | 8K@60Hz HDR, FreeSync, DSC | Official |
| API support | DirectX 12, Vulkan 1.3, OpenGL 4.6, OpenCL 3.0 | Official |
| Interface | PCIe 4.0 ×16 (stated on LX PRO / LX MAX pages; same chip) | Official |
| Resizable BAR | **Required.** Driver notes say to enable ReBAR and Above 4G decoding | Official |
| Upscaling / resolution tech | NRSS (uses FP16/INT8 compute) | Official |
| Compression | Lossless data compression (stated on LX PRO / LX MAX pages) | Official |
| Video decode | Up to HEVC 8K@60fps | Official |
| Video encode | Up to HEVC 8K@30fps | Official |
| Cooling | Axial fan active cooling | Official |
| Dimensions | 294 × 120 × 49 mm | Official |
| Platform | PC / workstation | Official |
| Architecture features | 96 parallel tasks, FP32/INT32 dual issue, out-of-order primitive rendering, data-path balancing, block "matrix" memory layout, SR-IOV (16 vGPUs), LSRT inference engine | Official |
| Driver OS | Windows (WHQL + Pilot branches), Ubuntu | Official |
| Cache feature | "Ultimate Cache": listed here originally, but **not found** on any Lisuan page or in any report as of 2026-12-13 | Unverified |

### Reported Information

| Feature | Information | Status |
|---|---|---|
| GPU / codename | G100 (unveiled as "7G106"; pro variant "7G105" since renamed) | Reported |
| Process node | TSMC N6 (6 nm) | Reported |
| Compute units / shaders | 48 CUs, 6,144 FP32 lanes | Reported |
| Clock | Up to 2.0 GHz | Reported |
| FP32 | ≈ 24.6 TFLOPS (official "up to 24 TFLOPS" on LX ULTRA) | Reported / Official |
| TMUs / ROPs | 192 / 96 | Reported |
| Memory bus / speed / bandwidth | 192-bit / 18 Gbps / 432 GB/s | Reported |
| Board power / connector | Up to 225 W / 1 × 8-pin | Reported |
| AV1 | Decode up to 8K60, encode up to 4K30 | Reported |
| Ray tracing / tensor units | None (RT reportedly planned for gen 2) | Reported |
| WHQL certification | 2026-04-24; first Chinese GPU maker | Reported |
| Launch / availability | Pre-orders 2026-03-17; Founders Edition (1,000 units) on JD.com from 2026-05-22; retail 2026-06-18 (China only) | Reported |
| Price | 3,299 CNY (≈ US$480) Founders Edition | Reported |
| Performance | ~41–44 % of RTX 4060 in games; ≈ RX 580 (+5 %); 34 % of RTX 5060 | Reported |

Full details with sources: [`docs/specifications.md`](docs/specifications.md).

---

## Important Research Rule

Every technical claim in this repository should be marked as one of the following:

- **Official**: directly from Lisuan Tech or another primary source
- **Reported**: from technology media or secondary reporting
- **Inferred**: calculated or reasoned from available public information
- **Unverified**: mentioned online but not confirmed
- **Unknown**: not publicly available yet

Vendor-published performance numbers are marked **Official (vendor claim)**, so that "Official" is never read as "independently verified".

This is important because many low-level GPU architecture details are not publicly documented.

---

## Repository Structure

```text
lisuan_7G100_architecture/
│
├── README.md
│
├── docs/
│   ├── architecture-overview.md    # top-down view, block model, timeline
│   ├── specifications.md           # full spec sheet + LX family + discrepancies
│   ├── truegpu-architecture.md     # official TrueGPU features, shader array analysis
│   ├── memory-system.md            # GDDR6 subsystem, bandwidth & cache analysis
│   ├── software-stack.md           # drivers, compatibility, NRSS, Linux, vGPU
│   └── comparisons.md              # vs RTX / Radeon / Arc / Moore Threads
│
├── diagrams/
│   ├── 7g100-architecture.drawio   # logical block diagram (open in diagrams.net)
│   ├── memory-bus-diagram.png      # memory subsystem diagram
│   └── memory-bus-diagram.py       # script that generates the PNG
│
├── benchmarks/
│   ├── synthetic-benchmarks.md     # 3DMark, Geekbench: vendor, leaked, independent
│   └── gaming-performance.md       # Chaowanke launch review, PCGH 14-game index
│
├── sources/
│   └── references.md               # every source, with access status
│
└── notes/
    └── research-log.md             # what was checked, corrections, open questions
```

### Diagrams

- **Block diagram:** open [`diagrams/7g100-architecture.drawio`](diagrams/7g100-architecture.drawio) in [diagrams.net](https://app.diagrams.net/) (File → Open from → Device) or the draw.io VS Code extension.
- **Memory bus:** [`diagrams/memory-bus-diagram.png`](diagrams/memory-bus-diagram.png). Regenerate with `python diagrams/memory-bus-diagram.py` (requires `matplotlib`).

Both use the same visual key: solid green = Official, dashed blue = Reported, dotted orange = Inferred, grey = Unknown.

![LX 7G100 memory subsystem](diagrams/memory-bus-diagram.png)

---

## Contributing

Corrections are welcome. Please open an issue or pull request that includes:

1. the claim and the file it appears in,
2. a source (URL and date), and
3. the evidence level you believe applies.

Sources this project could not access directly (notably PC Games Hardware's review) are listed in [`sources/references.md`](sources/references.md#sources-that-could-not-be-accessed).
