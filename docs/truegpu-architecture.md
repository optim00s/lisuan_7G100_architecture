# TrueGPU Architecture

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs refer to [`sources/references.md`](../sources/references.md)

**TrueGPU** (Chinese marketing also uses the name **天图 "Tiantu"**) is Lisuan Tech's in-house GPU architecture. The G100 chip in the LX 7G100 and the LX professional cards is its first implementation.

Lisuan publishes no whitepaper, ISA manual, or block diagram. This page therefore separates:

1. **What Lisuan officially says** about TrueGPU (translated from its Chinese "Core architecture" page [L5])
2. **What has been reported** (unit counts, clocks, missing features)
3. **What can be inferred** from those numbers, labelled as such

---

## 1. Origin claims

| Claim | Status | Source |
|---|---|---|
| TrueGPU is built from scratch, "including the instruction set, compute core, and software stack" | Official (vendor claim) | [M2], [M17] |
| Unlike some Chinese GPU firms, Lisuan does not license Imagination (PowerVR) IP | Reported | [M1] |
| Founders are former S3 Graphics employees; the team has "25+ years of Silicon Valley experience" | Reported | [M1], [M12], [M17] |
| Any PowerVR/S3 lineage in the shader ISA | No evidence published | Unverified |

Lisuan's company profile [L10] stresses "self-developed architecture and independent intellectual property" (坚持自研架构、自主知识产权). Its mission statement is "self-developed TrueGPU with own IP, serving device, cloud, automotive and edge markets".

---

## 2. Official architecture features (Lisuan "Core architecture" page)

The page frames the whole design around **"effective utilization"** (有效利用率). It describes coordinated optimization of "compute, rendering, memory access and data paths" so that "every hardware resource delivers more value". Each feature below is translated from [L5]. **Status: Official** (vendor description, not independently verified).

### 2.1 Intelligent multitasking (智能多任务处理)

- The hardware can run **96 dependency-free tasks in parallel** (硬件内部可并行运行96个没有依赖的任务).
- **Compute shaders and 3D rendering can execute concurrently**, which reduces idle gaps caused by serial waiting.
- Lisuan says this suits sustained throughput on mixed workloads.

> In July 2025 coverage the figure was "up to **48** concurrent tasks" [M2], [M3]. The current official page says 96. Whether the number changed, or the two figures count different things, is **Unknown**.

**Inferred interpretation:** this describes a hardware scheduler with multiple independent queues/contexts, comparable in purpose to async compute in DirectX 12/Vulkan. Concurrent graphics and compute is a requirement for good DX12 performance in modern engines.

### 2.2 Intelligent task allocation (智能任务分配)

- Hardware automatically detects and **dynamically splits and schedules tasks**, balancing load across compute units in real time.
- Stated goals: more even CU workloads, less "tail" waiting on stragglers, higher overall utilization.

### 2.3 Intelligent dual issue (智能双发射)

- Supports **dual issue of FP32, INT32 and other instructions**, so two instructions execute in parallel.
- **Automatically balances ALU0/ALU1 load** to avoid throughput loss when one side congests.
- The balancing "closed loop" happens at the execution stage.

**Inferred interpretation:** each SIMD has (at least) two ALU pipes, ALU0 and ALU1, with hardware-scheduled pairing. Two readings are possible, and they matter a lot for the headline TFLOPS figure:

| Reading | Analogy | Effect on 24.6 TFLOPS |
|---|---|---|
| **A. FP32 + INT32 co-issue** (one FP32 pipe, one INT pipe) | NVIDIA Turing | Peak FP32 needs every lane doing FP32 each cycle. 24.6 TFLOPS is a real single-issue peak |
| **B. FP32 + FP32 co-issue** (both pipes FP32-capable, counted as 2× lanes) | AMD RDNA 3 VOPD | Real shaders rarely pair perfectly. Sustained FP32 could be closer to ~12 TFLOPS |

Lisuan's wording ("FP32、INT32 等指令双发射") does not settle which one applies. Reading B would help explain the [poor game performance per TFLOP](comparisons.md#efficiency-per-tflop-and-per-gbs). **Status: Unknown, hypothesis.**

### 2.4 Intelligent out-of-order rendering (智能乱序渲染)

- "Breaks through traditional rendering-order limits" by processing **primitives out of order**.
- Goals: less stage-by-stage pipeline waiting, better pipeline fill in order-insensitive scenes, smoother hand-off between front end and back end.
- July 2025 claim: up to **50 % higher raster efficiency** "in suitable scenes" [M2], [M3].

**Inferred interpretation:** graphics APIs require results to appear in submission order, but many draws (opaque geometry with depth testing, no blending) are order-insensitive. Hardware that detects such draws can let primitives overtake each other without stalling on ordering. Similar ideas exist in other GPUs (relaxed rasterization ordering). The 50 % figure is a best-case vendor number.

### 2.5 Intelligent data balancing (智能数据均衡)

- Automatically monitors and **balances data-access load**, optimizing the cooperation of **texture units and load/store units**.
- Goals: avoid one side bottlenecking while the other idles, raise effective throughput of the data-fetch path, use input bandwidth more fully.

### 2.6 Matrix memory layout optimization (矩阵内存布局优化)

- Uses **block-based (tiled) storage** "closer to actual compute needs" to improve matrix access and VRAM efficiency.
- **Fewer DRAM page opens/switches**; more contiguous, more predictable access.
- "Equivalently raises VRAM bandwidth utilization" and **improves cache-line utilization**.
- July 2025 claim: up to **40 %** memory-efficiency gain [M2].

Covered in more depth in [`memory-system.md`](memory-system.md#block-matrix-memory-layout).

### 2.7 NRSS super-resolution (NRSS超分辨率)

- Uses the GPU's **FP16/INT8 compute** to deliver "high-quality super-resolution" and raise game frame rates.
- Spends compute "on visible detail first", gives headroom for high-resolution and high-refresh scenarios, and "works with the render pipeline for a better trade-off".
- Positioned by media as Lisuan's answer to DLSS/FSR [M2], [M3].

**Important:** the G100 reportedly has **no matrix/tensor units** [M15]. NRSS therefore runs on the same shader ALUs that render the frame, unlike DLSS on tensor cores. The expansion of the acronym "NRSS" is not published (**Unknown**). See [`software-stack.md`](software-stack.md#nrss).

### 2.8 Virtual GPUs

- **SR-IOV virtualization**, up to **16 virtual GPUs**, for cloud deployment and resource partitioning [L5].
- Productized on **LX ULTRA** ("16-way virtualization") [L2].

### 2.9 LSRT inference engine

- Lisuan's **LSRT** inference engine "enables fast deployment of AI models". It uses a **TVM backend extension** to improve inference efficiency and model adaptation [L5].
- The name suggests a TensorRT-style runtime (**Inferred**). TVM (Apache TVM) is an open-source deep-learning compiler, which suggests Lisuan generates kernels through TVM rather than hand-tuned libraries.

---

## 3. Shader array: reported organization

| Item | Value | Status | Source |
|---|---|---|---|
| Compute units | 48 | Reported | [M4], [M17] (Geekbench listing) |
| FP32 lanes ("shading units") | 6,144 | Reported | [M14] |
| Lanes per CU | 128 | Inferred | 6,144 ÷ 48 |
| Clock | Up to 2.0 GHz | Reported | [M4], [M14] |
| Peak FP32 | 6,144 × 2 × 2.0 GHz = 24.58 TFLOPS | Inferred (Official "up to 24 TFLOPS" [L2]) | |
| TMUs | 192 → 4 per CU | Reported / Inferred | [M2] |
| ROPs | 96 → 2 per CU-equivalent | Reported / Inferred | [M2] |
| Early silicon | 32 CUs at 300 MHz with 256 MB (A0 stepping, June 2025) | Reported | [M4], [M17] |
| Wave/warp width | Not published | Unknown | |
| Register file, LDS/shared memory size | Not published | Unknown | |
| L1 / L2 size | Not published | Unknown | |
| Shader-engine / partition grouping | Not published | Unknown | |

**Cross-check (Inferred):** the official LX ULTRA figures of 192 GP/s and 384 GT/s match 96 ROPs and 192 TMUs at exactly 2.0 GHz. That independently supports the reported clock and unit counts.

**Comparison of CU width (Inferred):** 128 FP32 lanes per CU is the same width as an NVIDIA Ampere/Ada SM (128 FP32 lanes) and an RDNA 3 WGP counted with dual issue (128). On paper the 7G100's shader array matches an **RTX 3070 Ti**: 48 SMs × 128 = 6,144 FP32 lanes, at 1.77 GHz versus the 7G100's 2.0 GHz. In Ampere, half of each SM's 128 lanes are shared between FP32 and INT32. So the "6,144 lanes" figure on both chips may overstate the FP32 rate that real shaders sustain (see [§2.3](#23-intelligent-dual-issue-智能双发射)).

---

## 4. What TrueGPU (gen 1) does **not** have

| Missing feature | Consequence | Status | Source |
|---|---|---|---|
| Ray-tracing units | No DXR / Vulkan RT. Games with mandatory RT (e.g. *Indiana Jones and the Great Circle*) cannot run. Lisuan reportedly plans RT for generation 2 | Reported | [M8], [M10], [M15]; FAQ lists *Indiana Jones* as not launching [L8] |
| Matrix/tensor units | NRSS and AI inference run on shader ALUs | Reported | [M15] |
| DirectX 12 Ultimate (FL 12_2) | Requires DXR 1.1. Mesh-shader, VRS tier 2, and sampler-feedback support are unknown | Inferred | — |
| HDMI | DisplayPort only | Reported | [M4], [M5] |

---

## 5. How TrueGPU compares conceptually

| Theme | TrueGPU marketing | Industry analogue (for orientation only) |
|---|---|---|
| Concurrent graphics + compute | 96 independent tasks | Async compute queues (AMD ACE, NVIDIA async compute) |
| Dual issue | FP32/INT32 dual issue, ALU0/ALU1 balancing | NVIDIA Turing concurrent INT; AMD RDNA 3 dual-issue VALU |
| Out-of-order primitives | Primitive reordering when order-insensitive | Relaxed rasterization ordering |
| Tiled memory layout | Block "matrix" layout for fewer DRAM page switches | Standard GPU texture/surface tiling (swizzling) |
| Lossless compression | Yes (LX series) | Delta colour compression (NVIDIA, AMD DCC) |
| Upscaler | NRSS on FP16/INT8 ALUs | XeSS DP4a path (ML on ALUs), FSR 2/3 (non-ML, ALUs) vs DLSS / FSR 4 (matrix hardware) |
| Virtualization | SR-IOV, 16 VFs | NVIDIA vGPU, AMD MxGPU |

None of these mechanisms is unusual in itself. Most are standard in modern GPUs. The differentiator Lisuan claims is that they were designed in-house.

---

## Sources used

[L2] [L5] [L8] [L10] · [M1] [M2] [M3] [M4] [M5] [M8] [M10] [M12] [M14] [M15] [M17]: see [`sources/references.md`](../sources/references.md).
