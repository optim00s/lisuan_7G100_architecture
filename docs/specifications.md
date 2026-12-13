# Specifications

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs (`[L1]`, `[M8]`, …) refer to [`sources/references.md`](../sources/references.md)

This page collects every publicly known specification of the **Lisuan LX 7G100** and its sibling LX cards. Each line says where it comes from. When sources disagree, the conflict is listed under [Discrepancies](#discrepancies) rather than quietly resolved.

---

## Naming

| Name | What it refers to | Status | Source |
|---|---|---|---|
| **G100** | The GPU silicon (first-generation TrueGPU chip). Used at power-on in May 2025 | Reported | [M1], [M4] |
| **7G100 series** | The product family unveiled on 26 July 2025 | Reported | [M3], [M17] |
| **7G106** | Gaming SKU name used at the July 2025 unveiling; still used by media as the chip/SKU name of the LX 7G100 | Reported | [M2], [M6], [M9] |
| **7G105** | Professional/AI SKU name from July 2025. Retired in March 2026, when all cards moved under the LX branding | Reported | [M2], [M5] |
| **Lisuan eXtreme (LX)** | Retail brand for all four cards | Official | [L1]–[L4] |
| **LX 7G100** | Consumer/gaming card (the subject of this repository) | Official | [L1] |
| **LX ULTRA / LX PRO / LX MAX** | Server, high-end workstation, and mainstream workstation cards | Official | [L2]–[L4] |
| **TrueGPU (天图 "Tiantu")** | Lisuan's in-house GPU architecture | Official / Reported (Tiantu name) | [L1], [L9], [M3] |

---

## LX 7G100: full specification sheet

### Silicon

| Specification | Value | Status | Source |
|---|---|---|---|
| Architecture | TrueGPU (first generation) | Official | [L1], [L5] |
| Process node | TSMC N6 (6 nm DUV) | Reported | [M2], [M14] |
| Foundry dispute | Before the unveiling, Tom's Hardware speculated SMIC because of export rules. Later reports all say TSMC N6 | Reported | [M1], [M2] |
| Die size | Not published | Unknown | — |
| Transistor count | Not published | Unknown | — |
| Compute units | 48 CUs (from a Geekbench listing of the retail-class chip) | Reported | [M4], [M17] |
| FP32 shading units | 6,144 | Reported | [M14] |
| FP32 lanes per CU | 128 (6,144 ÷ 48) | Inferred | — |
| Boost clock | Up to 2,000 MHz | Reported | [M4], [M14] |
| Peak FP32 | "Up to 24 TFLOPS" (LX ULTRA page; same chip) | Official | [L2] |
| Peak FP32 (precise) | 24.6 TFLOPS = 6,144 × 2 FLOP × 2.0 GHz | Inferred | — |
| Peak FP32 (as quoted by media) | 24.5–24.6 TFLOPS | Reported | [M14], [M19] |
| INT8 support | Yes | Reported | [M2] |
| FP16 / INT8 used by NRSS | Yes | Official | [L5] |
| Dual issue | FP32 / INT32 instruction dual issue | Official | [L5] |
| Texture units (TMUs) | 192 | Reported | [M2], [M5], [M6] |
| Texture fill rate | Up to 384 GT/s (LX ULTRA page) | Official | [L2] |
| ROPs | 96 | Reported | [M2], [M5], [M6] |
| Pixel fill rate | Up to 192 GP/s (LX ULTRA page) | Official | [L2] |
| Fill-rate cross-check | 96 ROPs × 2.0 GHz = 192 GP/s; 192 TMUs × 2.0 GHz = 384 GT/s. Matches the official figures, which supports the 2.0 GHz clock | Inferred | — |
| Hardware ray tracing units | None. Lisuan reportedly told a reviewer it is planned for the second generation | Reported | [M8], [M10], [M15] |
| Matrix / tensor units | None | Reported | [M15] (via search summary of PCGH) |
| L2 / last-level cache size | Not published | Unknown | — |

### Memory

| Specification | Value | Status | Source |
|---|---|---|---|
| Type | GDDR6 | Official | [L1] |
| Capacity | 12 GB | Official | [L1] |
| Bus width | 192-bit | Reported | [M2], [M5], [M6] |
| Data rate | 18 Gbps (2,250 MHz) | Reported | [M14]; PCGH table via search summary |
| Bandwidth | 432 GB/s | Reported | [M14] |
| Bandwidth cross-check | 192 bit × 18 Gbps ÷ 8 = 432 GB/s | Inferred | — |
| Memory devices | 6 × 16 Gb (2 GB) GDDR6 chips, x32 each | Inferred | — |
| ECC | Not listed for the LX 7G100 (ECC is listed only for LX ULTRA) | Official (absence) | [L1], [L2] |
| Lossless data compression | Listed for the LX series (on the LX PRO and LX MAX pages) | Official | [L3], [L4] |
| "Matrix memory layout" (block/tiled storage) | Claimed to improve DRAM page locality and cache-line use | Official | [L5] |
| "Ultimate Cache" | Listed as official in this repo's original README. **Not found** on any Lisuan page or in any media report as of 2026-12-13 | Unverified | — |

See [`memory-system.md`](memory-system.md) for analysis.

### Board, host interface, and power

| Specification | Value | Status | Source |
|---|---|---|---|
| Host interface | PCIe 4.0 ×16 | Reported (Official on LX PRO/MAX pages) | [M2], [M5], [L3], [L4] |
| Resizable BAR | Supported. The driver release notes tell users to **enable Resizable BAR and Above 4G decoding** in BIOS | Official | [L7] |
| Board power | Up to 225 W | Reported | [M5], [M6] |
| Power connector | 1 × 8-pin PCIe (see [Discrepancies](#discrepancies)) | Reported | [M2], [M5], [M6] |
| Dimensions | 294 × 120 × 49 mm | Official | [L1] |
| Slot width | ≈ 2.5 slots (49 mm) | Inferred | — |
| Cooling | Axial fans, active | Official | [L1] |
| Cooler design | Triple fan, two fans partly hidden under the shroud | Reported | [M5], [M9] |
| Platform | PC / workstation | Official | [L1] |

### Display

| Specification | Value | Status | Source |
|---|---|---|---|
| Outputs | 4 × DisplayPort 1.4a | Official | [L1] |
| HDMI | None | Reported | [M4], [M5] |
| Maximum output | 8K @ 60 Hz HDR, FreeSync, DSC | Official | [L1] |
| DSC version | 1.2b | Reported | [M2], [M4] |
| Independent displays | 4; 10-bit colour (stated on the LX PRO/MAX/ULTRA pages) | Official | [L2]–[L4] |
| FreeSync toggle in control panel | Added in driver v30.0.2260.896 (2026-10-29) | Official | [L7] |

### Video engine

| Specification | Value | Status | Source |
|---|---|---|---|
| HEVC decode | Up to 8K @ 60 fps | Official | [L1] |
| HEVC encode | Up to 8K @ 30 fps | Official | [L1] |
| AV1 decode | Up to 8K @ 60 fps | Reported | [M2], [M6], [M11] |
| AV1 encode | Up to 4K @ 30 fps | Reported | [M2], [M6], [M11] |
| MPEG-1 / MPEG-2 hardware decode | Added in driver v30.0.2260.896 | Official | [L7] |

### APIs and software

| Specification | Value | Status | Source |
|---|---|---|---|
| DirectX | DirectX 12 | Official | [L1] |
| DirectX 12 Ultimate | **Not supported.** Feature level 12_2 requires DXR ray tracing, which the hardware lacks. Some spec databases list "DX12 Ultimate", which is incorrect | Inferred | [M2], [M4] |
| DirectX 11 | Supported (driver notes list many DX11 game fixes) | Inferred | [L7] |
| Vulkan | 1.3 | Official | [L1] |
| OpenGL | 4.6 | Official | [L1] |
| OpenCL | 3.0 | Official | [L1] |
| Upscaling | NRSS (Lisuan super-resolution, runs on FP16/INT8 ALUs) | Official | [L1], [L5] |
| Virtualization | SR-IOV, up to 16 virtual GPUs (TrueGPU feature; listed on LX ULTRA) | Official | [L2], [L5] |
| Driver OS (LX 7G100) | Windows, Ubuntu | Official | [L6] |
| WHQL | Certified; dated 2026-04-24 in a published certificate image | Reported | [M6], [M7] |

See [`software-stack.md`](software-stack.md).

### Commercial

| Item | Value | Status | Source |
|---|---|---|---|
| Unveiled | 26 July 2025 | Reported | [M2], [M17] |
| Public sale announced | AWE 2026, Shanghai (company news dated 2026-03-13) | Official | [L9] |
| Pre-orders | Opened 17 March 2026 | Reported | [M5] |
| Founders Edition sale | JD.com, from 22 May 2026, 20:00 China time (per Lisuan WeChat) | Reported | [M12] |
| Founders Edition price | 3,299 CNY (≈ US$480) | Reported | [M8], [M9], [M13] |
| Pre-order price seen | 2,969 CNY | Reported | [M9] |
| Founders Edition units | 1,000 numbered, signed units | Reported | [M11], [M12] |
| Retail launch | 18 June 2026 (China) | Reported | [M5], [M12] |
| Early demand | "30,000+ units in 48 hours" (pre-orders) | Reported | [M12] |
| Availability outside China | None announced | Reported | [M21] (snippet) |

---

## LX product family (official pages, translated)

All four cards are described as TrueGPU-based. Lisuan has **not** published clocks, bus widths, board power, or die configuration for the professional cards [M5].

| | **LX 7G100** | **LX ULTRA** | **LX PRO** | **LX MAX** |
|---|---|---|---|---|
| Segment | Consumer / gaming | Server, rack-mount all-in-one | High-end workstation, tower all-in-one | Mainstream workstation |
| Memory | 12 GB GDDR6 | 24 GB GDDR6 **with ECC** | 24 GB GDDR6 | 12 GB GDDR6 |
| FP32 | — (not listed) | Up to 24 TFLOPS | — | — |
| Pixel / texture fill | — | 192 GP/s / 384 GT/s | — | — |
| Display | 4 × DP 1.4a, 8K60 HDR, FreeSync, DSC | No outputs listed; "4 independent displays, 8K@60Hz" in feature text | 4 × DP 1.4a, 8K60 HDR, FreeSync, DSC | 4 × DP 1.4a, 8K60 HDR, FreeSync, DSC |
| Video decode | HEVC 8K60 | 16 × 1080p60 | HEVC 8K60 | HEVC 8K60 |
| Video encode | HEVC 8K30 | 8 × 1080p60 | HEVC 8K30 | HEVC 8K30 |
| Virtual GPU | — | 16-way | — | — |
| Security | — | Confidential-computing protection, data encryption, secure display | — | — |
| Interface | — (PCIe 4.0 ×16 reported) | — | PCIe 4.0 ×16 | PCIe 4.0 ×16 |
| Cooling | Axial fans | Blower ("turbo") fan | Axial fans | Axial fans |
| Size | 294 × 120 × 49 mm | 268 × 112 × 40 mm | 248 × 118 × 48 mm | 248 × 118 × 48 mm |
| Driver OS | Windows, Ubuntu | Windows, Ubuntu, Kylin | (see driver center) | (see driver center) |

Sources: [L1]–[L4], [L6], [M5]. Status: **Official** except where marked.

**Inferred:** LX ULTRA and LX PRO pair 24 GB with what is most likely the same 192-bit bus. That implies 12 × 16 Gb GDDR6 devices in clamshell (x16) mode. The 7G105 was reported with a 192-bit bus at the 2025 unveiling [M2].

---

## Lisuan's own performance claims (July 2025)

| Claim | Value | Status | Source |
|---|---|---|---|
| 3DMark Fire Strike | 26,800 | Official (vendor claim) | [M2], [M3], [M17] |
| 3DMark Steel Nomad | 2,256 (Notebookcheck: 2,268) | Official (vendor claim) | [M2], [M3] |
| Geekbench 6 OpenCL | 111,290 ("~10% above RTX 4060") | Official (vendor claim) | [M2], [M17] |
| Black Myth: Wukong, Wuchang: Fallen Feathers | > 70 fps, 4K High | Official (vendor demo) | [M2] |
| Shadow of the Tomb Raider | > 80 fps, 4K | Official (vendor demo) | [M2] |
| Out-of-order triangle rendering | Up to 50 % raster efficiency gain "in suitable scenes" | Official (vendor claim) | [M2], [M3] |
| Matrix memory layout | Up to 40 % memory-efficiency gain | Official (vendor claim) | [M2] |

Independent results differ sharply from these claims. See [`../benchmarks/`](../benchmarks/).

---

## Discrepancies

| Topic | Conflict | Working assumption |
|---|---|---|
| Power connector | 8-pin in the July 2025 renders, Tom's March 2026 and Wccftech's April 2026 launch article. Wccftech's 20 May 2026 article says "single 12-pin". Igor'sLAB noted that 2025 PCB images showed both 8-pin and 16-pin | 1 × 8-pin (majority of sources). **Unverified** until a teardown |
| Steel Nomad vs Fire Strike | Wccftech's April 2026 article labels 26,800 as Steel Nomad and 2,256 as Fire Strike. All other sources say the reverse. The magnitudes only make sense the other way round | Fire Strike 26,800 / Steel Nomad 2,256 |
| Steel Nomad value | 2,256 (Tom's, Wikipedia) vs 2,268 (Notebookcheck) | 2,256 |
| Sales figure | Gizmodo Japan: 30,000+ sold/pre-ordered in 48 h. Lowyat (Nov 2026): "only 1,000 units were made and sold out within 48 hours". The 1,000 figure is the Founders Edition limit | Both may be true for different scopes (FE vs all pre-orders) |
| Founders Edition count | 1,000 (Lowyat, Gizmodo) vs a "NO.001/999" serial plate in a Wccftech image | 1,000 |
| Launch date | 20 May (Wccftech), 22 May 20:00 (Gizmodo, citing Lisuan WeChat), 18 June retail (Tom's) | FE online sale 20–22 May; wider retail 18 June |
| Concurrent tasks | 48 "concurrent tasks" (July 2025 coverage) vs 96 "dependency-free tasks" on the current official page | 96 (current official wording). The 48 figure may have been CU-related or an earlier claim |
| WHQL "fourth GPU maker" | Tom's Hardware's framing. A Japanese outlet noted that smaller GPU makers had held WHQL-certified drivers before [M20] | "First Chinese GPU maker with WHQL" is the safer claim |
| DirectX 12 Ultimate | Listed by some spec aggregators (e.g. iFixit device page [M23]) | Not supported (no DXR hardware) |
| Shader count | Some aggregators list 6,144 "pipelines" for the LX PRO and LX MAX too; that is derived, not official | Treat as Inferred for pro cards |

---

## Sources used

[L1] [L2] [L3] [L4] [L5] [L6] [L7] [L9] · [M1] [M2] [M3] [M4] [M5] [M6] [M7] [M8] [M9] [M11] [M12] [M13] [M14] [M15] [M17] [M19] [M20] [M21] [M23]: see [`sources/references.md`](../sources/references.md).
