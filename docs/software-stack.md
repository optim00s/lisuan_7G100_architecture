# Software Stack

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs refer to [`sources/references.md`](../sources/references.md)

For a new GPU architecture, the software stack (shader compiler, graphics drivers, runtime, control panel) matters as much as the silicon. Lisuan claims it wrote the full stack itself, along with the ISA [M2]. This page documents what has shipped.

---

## Layer overview

```text
┌───────────────────────────────────────────────────────────────────────┐
│ Applications: games (DX11/DX12/Vulkan/OpenGL), DCC/CAD, AI, cloud     │
├──────────────┬──────────────┬──────────────┬──────────────┬───────────┤
│ DirectX 12   │ Vulkan 1.3   │ OpenGL 4.6   │ OpenCL 3.0   │ LSRT + TVM│
│ (+ DX11)     │              │              │              │ (AI infer)│
├──────────────┴──────────────┴──────────────┴──────────────┴───────────┤
│ Lisuan user-mode drivers + TrueGPU shader compiler      (Unknown detail)│
├───────────────────────────────────────────────────────────────────────┤
│ Kernel-mode driver: Windows (WDDM, WHQL) · Ubuntu · Kylin (pro cards) │
├───────────────────────────────────────────────────────────────────────┤
│ Lisuan eXtreme Software (control panel): FreeSync, monitoring, OC     │
├───────────────────────────────────────────────────────────────────────┤
│ Firmware / SR-IOV (up to 16 VFs)                                      │
└───────────────────────────────────────────────────────────────────────┘
```

API versions are **Official** [L1]. DX11 support is **Inferred** from driver release notes that fix many DX11 titles [L7]. The internal driver split is **Unknown**.

---

## Windows drivers

### Two branches

Lisuan's driver center lists two parallel Windows branches for the LX 7G100 [L6]. **Status: Official.**

| Branch | Version prefix | Meaning (Inferred) |
|---|---|---|
| **WHQL Release** | v29.0.2260.x | Microsoft-certified, conservative |
| **Pilot Release** | v30.0.2260.x | Newer, more fixes, not WHQL-signed (similar to "beta"/"optional" drivers from other vendors) |

The v30.0.2260.376 Pilot release carries the note **"retail cards must use this version or later"** (零售版务必使用此版本或后续版本驱动) [L6]. That suggests retail boards (shipping from June/July 2026) differ from Founders Edition boards in firmware or device ID (**Inferred**).

### Release history (LX 7G100, Windows)

| Date | WHQL branch | Pilot branch | Package size |
|---|---|---|---|
| 2026-05-18 | v29.0.2260.76 | v30.0.2260.101 | 215 MB |
| 2026-06-16 | v29.0.2260.186 | v30.0.2260.214 | 215 MB |
| 2026-07-17 | v29.0.2260.305 | v30.0.2260.376 *(minimum for retail cards)* | 150 MB |
| 2026-08-18 | v29.0.2260.515 | v30.0.2260.552 | 170 MB |
| 2026-09-28 | v29.0.2260.697 | v30.0.2260.773 | 120 MB |
| 2026-10-29 | — | **v30.0.2260.896** (latest as of 2026-12-13) | 120 MB |

Source: [L6] (Official). That is six release dates in five and a half months, at roughly a monthly cadence. Tom's Hardware counted "three WHQL-certified driver updates" between launch and late September [M14].

### Latest release notes: v30.0.2260.896 (2026-10-29)

Summarized from the official notes [L7] (**Official**):

- **Installation requirement:** enable **Resizable BAR** and **Above 4G decoding** in BIOS.
- **58 items:** 43 fixes, 2 new features, 13 game-performance optimizations. This matches Lowyat's count [M16].
- **New features:**
  - **FreeSync control** in the control panel
  - **MPEG-1 / MPEG-2 hardware decode**
- **Launch fixes:** *Phantom Blade Zero* (day-one support), *F1 24*, *F1 25*, *Avatar: Frontiers of Pandora*, *Star Wars Outlaws*, *Jianwang 3*, and others.
- **Crash fixes:** *Halo: Campaign Evolved*, *Call of Duty: Modern Warfare 2* remaster, *The Witcher 3* next-gen, and others.
- **Rendering fixes:** *Borderlands 4*, *Red Dead Redemption 2* (DX12), *Control Resonant*, *Raft*, *Silent Hill*, *Wardogs*, *EA FC 27*, and others.
- **VRAM anomaly fixes:** *Monster Hunter: World*, *PUBG* (DX11), *Justice Online* (逆水寒, DX11), *Shadow of the Tomb Raider* (DX11).
- **Performance optimizations:** *Nioh 2*, *Total War: Pharaoh*, *Wo Long*, *Tiny Tina's Wonderlands*, *Marvel's Spider-Man*, *Dying Light 2* (DX12), *Mafia III*, *Borderlands 3*, *Shadow of the Tomb Raider* (DX11), and others.
- **Android-emulator fixes:** several MuMu emulator titles (Vulkan and OpenGL rendering).

### Earlier driver highlights (Reported)

| Date | Highlights | Source |
|---|---|---|
| 2026-06-16 | WHQL + beta pair. Beta adds Windows 11 26H1 compatibility, VLC support, GPU temperature and power readouts in the control panel. Fixes Overwatch DX12 rendering, CoD:MW benchmark, FSR in *Split Fiction* and *Death Stranding*, **XeSS in *Black Myth: Wukong***. Optimizes Valorant and WoW | [M13] |
| ~2026-06 | Chinese media: "125 items updated in one month" | [M22] (snippet only; Unverified) |

---

## Game compatibility

### Not working (official FAQ, as of 2026-12-13)

Lisuan's FAQ [L8] lists (**Official**):

| Problem | Titles |
|---|---|
| **Does not launch** | *Warhammer 40,000: Space Marine 2*; *Apex Legends* (DX12); *Indiana Jones* (requires ray tracing; Inferred cause); *The Last of Us Part II* |
| **Visual corruption** | *Assassin's Creed Odyssey*; *Tom Clancy's Rainbow Six Siege* (launch error + corruption) |

In June 2026 the list also included *Battlefield 6* [M13]. By September Tom's Hardware listed *Battlefield 6* among games that run [M14], so it has been fixed.

### Known working

- Lisuan's April 2026 launch material lists out-of-the-box titles: *Baldur's Gate 3, Cyberpunk 2077, Elden Ring, Black Myth: Wukong, The Witcher 3, Monster Hunter Rise, Resident Evil 4, Sekiro* [M6] (Official claim via media).
- Independent testers ran 13+ modern titles at launch with "few major crashes" [M8], [M9], [M10]. PCGH tested 14 games [M14].

**Comparison (Reported):** Moore Threads' MTT S80 (2022) needed many months of driver updates for broad game support, and its DirectX 12 support arrived later through drivers [M8]. Reviewers consistently describe the LX 7G100's launch compatibility as a markedly better start.

---

## Control panel: Lisuan eXtreme Software

| Capability | Status | Source |
|---|---|---|
| Name: "Lisuan eXtreme Software" | Official | [L7] |
| At launch: "almost no usable options"; Founders Edition OC mode resets after reboot | Reported | [M8], [M10] |
| Third-party monitoring (MSI Afterburner) shows only GPU and memory utilization | Reported | [M8] |
| GPU temperature and power readouts added (June 2026 beta) | Reported | [M13] |
| FreeSync toggle added (October 2026) | Official | [L7] |

---

## NRSS

| Item | Detail | Status | Source |
|---|---|---|---|
| What | Lisuan's super-resolution (upscaling) technology | Official | [L1], [L5] |
| Compute | Uses the GPU's FP16/INT8 compute | Official | [L5] |
| Hardware | Shader ALUs (the G100 reportedly has no tensor/matrix units) | Reported | [M15] |
| Positioning | Rival to DLSS / FSR | Reported | [M2], [M3] |
| Acronym expansion | Not published | Unknown | — |
| Algorithm (spatial vs temporal, ML model) | Not published | Unknown | — |
| Integration (driver-level vs per-game SDK) | Not published | Unknown | — |
| Supported games list | Not published | Unknown | — |
| Third-party upscalers | AMD FSR (incl. FSR 3 frame generation) and Intel XeSS run on the card | Reported | [M8], [M9], [M13] |

**Inferred:** without matrix units, an ML upscaler on ALUs competes for the same shader time the frame needs. It is closer to XeSS's DP4a path than to DLSS. Most independent tests used FSR 3 rather than NRSS. No independent NRSS image-quality or performance study has been found.

---

## Linux and domestic operating systems

| Item | Detail | Status | Source |
|---|---|---|---|
| Ubuntu driver for LX 7G100 | v262.2.0.56, 32 MB, released 2026-05-18 (only Linux release listed) | Official | [L6] |
| LX ULTRA driver OSes | Kylin, Ubuntu, Windows | Official | [L6] |
| Announced OS support (April 2026) | Windows, UOS, Ubuntu, Kylin | Reported | [M6] |
| Open-source / Mesa driver | None found | Unknown | — |
| Ecosystem work | Full-stack domestic solution with Kylin Software, Hygon, and Lenovo Kaitian (June 2026); cloud-rendering stack with partners for the power sector (June 2026); "Agent + MCP + LLM" local deployment with Unisplendour Computer (Nov 2026) | Official (news titles) | [L9] |

Linux driver updates lag far behind Windows: one Linux release versus six Windows release dates. The Linux stack is presumably proprietary and closed-source (**Inferred**).

---

## Compute and AI

| Item | Detail | Status | Source |
|---|---|---|---|
| OpenCL | 3.0 | Official | [L1] |
| Vulkan compute | Via Vulkan 1.3 | Official | [L1] |
| LSRT inference engine | "Fast AI model deployment" with a **TVM backend** extension | Official | [L5] |
| CUDA compatibility | None announced | Unknown | — |
| Marketed AI uses | "AI PC": local LLM apps, Copilot, agents | Official | [L1] |
| LLM claims at unveiling | "Ready to handle large models such as DeepSeek" | Official (vendor claim) | [M2] |
| Geekbench 6 OpenCL | 111,290 (vendor-supplied) | Official (vendor claim) | [M2] |

---

## Virtualization

| Item | Detail | Status | Source |
|---|---|---|---|
| Mechanism | SR-IOV | Official | [L5] |
| Max virtual GPUs | 16 | Official | [L2], [L5] |
| Product | LX ULTRA (server / rack mount, blower cooler, ECC) | Official | [L2] |
| Target uses | Cloud gaming, cloud desktop | Official | [L2] |
| Security | Confidential-computing protection, data encryption, secure display (LX ULTRA) | Official | [L2] |

---

## Certification

| Item | Detail | Status | Source |
|---|---|---|---|
| Microsoft WHQL | Certified. A certificate image dates it 2026-04-24 ("Windows 11 Client …") | Reported | [M6] |
| "Fourth GPU maker with WHQL" | Tom's Hardware framing (after NVIDIA, AMD, Intel). Some outlets note smaller vendors held WHQL drivers earlier. "First Chinese GPU maker" is the safer wording | Reported | [M7], [M14], [M20] |

---

## Sources used

[L1] [L2] [L5] [L6] [L7] [L8] [L9] · [M2] [M3] [M6] [M7] [M8] [M9] [M10] [M13] [M14] [M15] [M16] [M20] [M22]: see [`sources/references.md`](../sources/references.md).
