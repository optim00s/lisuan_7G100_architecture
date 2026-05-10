# Lisuan Tech 7G100 Architecture

A technical research repository for studying the **Lisuan Tech LX 7G100 / G100 GPU architecture**, its public specifications, software stack, memory system, benchmarks, and comparison with NVIDIA, AMD, Intel, and other Chinese GPU vendors.

> This repository is an independent research project. It is not affiliated with Lisuan Tech.

---

## Research Status

| Area | Status |
|---|---|
| Product identity | In progress |
| Public specifications | In progress |
| TrueGPU architecture | In progress |
| Memory system | In progress |
| Software stack | In progress |
| Benchmarks | Not started |
| Diagrams | Not started |
| Comparison with RTX / Radeon / Arc | Not started |

---

## What is Lisuan LX 7G100?

**Lisuan LX 7G100** is a consumer GPU from Lisuan Tech’s **Lisuan eXtreme LX** series.  
The LX series also includes professional models such as **LX ULTRA**, **LX PRO**, and **LX MAX**.

According to Lisuan’s official product page, the LX series is based on the company’s self-developed **TrueGPU™ architecture** and targets graphics rendering, gaming, AI PC workloads, digital twins, AR/VR, professional design, cloud rendering, and virtualization.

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
| Interface | PCIe 4.0 | Official |
| Resizable BAR | Supported | Official |
| Upscaling / resolution tech | NRSS | Official |
| Cache feature | Ultimate Cache | Official |
| Compression | Lossless data compression | Official |
| Video decode | Up to HEVC 8K@60fps | Official |
| Video encode | Up to HEVC 8K@30fps | Official |
| Cooling | Axial fan active cooling | Official |
| Platform | PC / workstation | Official |

### Reported Information

| Feature | Information | Status |
|---|---|---|
| WHQL certification | Reported for LX 7G100 | Reported |
| Process node | 6nm | Reported |
| Performance target | Around RTX 4060-class in some reports | Reported |
| Launch / availability | Reported China launch schedule | Reported |

---

## Important Research Rule

Every technical claim in this repository should be marked as one of the following:

- **Official** — directly from Lisuan Tech or another primary source
- **Reported** — from technology media or secondary reporting
- **Inferred** — calculated or reasoned from available public information
- **Unverified** — mentioned online but not confirmed
- **Unknown** — not publicly available yet

This is important because many low-level GPU architecture details are not publicly documented.

---

## Repository Structure

```text
lisuan-7g100-architecture/
│
├── README.md
│
├── docs/
│   ├── architecture-overview.md
│   ├── specifications.md
│   ├── truegpu-architecture.md
│   ├── memory-system.md
│   ├── software-stack.md
│   └── comparisons.md
│
├── diagrams/
│   ├── 7g100-architecture.drawio
│   └── memory-bus-diagram.png
│
├── benchmarks/
│   ├── synthetic-benchmarks.md
│   └── gaming-performance.md
│
├── sources/
│   └── references.md
│
└── notes/
    └── research-log.md