"""Generate diagrams/memory-bus-diagram.png: logical view of the LX 7G100 memory subsystem.

Usage:  python diagrams/memory-bus-diagram.py   (requires matplotlib)

Evidence levels follow the repository's research rule:
  Official (green, solid) · Reported (blue, dashed) · Inferred (orange, dotted) · Unknown (grey)
Sources: see sources/references.md (L1, L3, L4, L5, L7, M2, M14).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

STYLE = {
    "off": dict(fc="#d5e8d4", ec="#82b366", ls="-"),
    "rep": dict(fc="#dae8fc", ec="#6c8ebf", ls="--"),
    "inf": dict(fc="#ffe6cc", ec="#d79b00", ls=":"),
    "unk": dict(fc="#f5f5f5", ec="#999999", ls="-"),
    "host": dict(fc="#ffffff", ec="#333333", ls="-"),
}

fig, ax = plt.subplots(figsize=(14, 8.4), dpi=150)
ax.set_xlim(0, 14)
ax.set_ylim(0, 8.4)
ax.axis("off")


def box(x, y, w, h, kind, text, size=9.5, weight="normal", fill=True, lw=1.6):
    s = STYLE[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=s["fc"] if fill else "none", ec=s["ec"], ls=s["ls"], lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, weight=weight, linespacing=1.35)


def link(x0, y0, x1, y1, kind, text=None, both=True):
    s = STYLE[kind]
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="<|-|>" if both else "-|>", color=s["ec"], lw=1.6, ls=s["ls"]))
    if text:
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.09, text, ha="center", va="bottom", fontsize=8, color="#333333")


ax.text(0.3, 8.05, "Lisuan LX 7G100: memory subsystem (logical view)", fontsize=16, weight="bold", va="center")
ax.text(0.3, 7.68, "192-bit GDDR6 · 12 GB · 18 Gbps · 432 GB/s. Physical layout, controller count and cache sizes are not published; "
        "line style shows evidence level.", fontsize=9.5, color="#444444", va="center")

# GPU die
ax.add_patch(FancyBboxPatch((0.3, 1.55), 6.2, 5.75, boxstyle="round,pad=0.02,rounding_size=0.1",
                            fc="none", ec=STYLE["rep"]["ec"], ls="--", lw=1.8))
ax.text(0.5, 7.08, "G100 die (TrueGPU) · TSMC N6 (Reported)", fontsize=10.5, weight="bold", va="center")
box(0.6, 5.75, 5.6, 1.0, "rep", "Shader array: 48 CUs · 6,144 FP32 lanes · 192 TMUs · 96 ROPs\n"
    "TEX / load-store \"data balancing\" (Official)", 9)
box(0.6, 4.45, 5.6, 0.95, "unk", "L2 / last-level cache: size not published\n(\"Ultimate Cache\" claim: unverified)", 9)
box(0.6, 2.85, 5.6, 1.25, "rep", "GDDR6 memory interface: 192-bit (Reported)\n"
    "6 × 32-bit = 12 × 16-bit channels (Inferred)\n"
    "lossless compression · block \"matrix\" layout (Official)", 9)
box(0.6, 1.8, 5.6, 0.7, "off", "PCIe 4.0 ×16 host interface (Official, LX series)", 9)
link(3.4, 5.75, 3.4, 5.4, "unk")
link(3.4, 4.45, 3.4, 4.1, "unk")

# DRAM devices
chip_x, chip_w, chip_h = 9.0, 2.55, 0.74
bus_x = 7.35
centers = [6.55 - i * 0.92 + chip_h / 2 for i in range(6)]
link(6.2, 3.475, bus_x, 3.475, "rep", "192-bit")
ax.plot([bus_x, bus_x], [centers[-1], centers[0]], color=STYLE["inf"]["ec"], lw=2.2, ls=":")
for i, cy in enumerate(centers):
    box(chip_x, cy - chip_h / 2, chip_w, chip_h, "inf", f"GDDR6 #{i}: 2 GB (16 Gb)\nx32 · 2 × 16-bit channels", 8.5)
    link(bus_x, cy, chip_x, cy, "inf", both=False)
ax.text(bus_x - 0.05, centers[-1] - 0.32, "each device link: 32-bit × 18 Gbps = 72 GB/s",
        fontsize=8, color="#333333", va="center")
ax.text(chip_x + chip_w / 2, 7.42, "6 GDDR6 devices (Inferred)", ha="center", fontsize=9.5, weight="bold")

# Totals
box(11.85, 4.35, 1.95, 2.95, "rep",
    "Totals\n\n6 × 32 = 192-bit\n6 × 2 GB = 12 GB\n6 × 72 = 432 GB/s\n\n(Reported:\n192-bit, 12 GB,\n432 GB/s)", 9)

# Pro cards inset
box(11.85, 1.55, 1.95, 2.55, "inf",
    "LX ULTRA / PRO\n24 GB\n\n12 × 16 Gb in\nclamshell (x16)\non 192-bit\n(Inferred)\n\nECC: ULTRA only\n(Official)", 8.3)

# Host
box(0.6, 0.25, 5.6, 0.85, "host", "Host CPU / system memory", 10, "bold")
link(3.4, 1.1, 3.4, 1.8, "off")
ax.text(3.6, 1.38, "≈ 31.5 GB/s per direction · Resizable BAR + Above 4G required (Official)",
        fontsize=8, va="center", color="#333333")

# Legend
lx, ly = 6.9, 0.35
ax.text(lx, ly + 0.62, "Evidence level", fontsize=9.5, weight="bold")
for i, (k, t) in enumerate([("off", "Official"), ("rep", "Reported"), ("inf", "Inferred"), ("unk", "Unknown")]):
    s = STYLE[k]
    ax.add_patch(FancyBboxPatch((lx + i * 1.25, ly), 0.32, 0.3, boxstyle="round,pad=0.01,rounding_size=0.04",
                                fc=s["fc"], ec=s["ec"], ls=s["ls"], lw=1.6))
    ax.text(lx + i * 1.25 + 0.42, ly + 0.15, t, fontsize=8.5, va="center")
ax.text(13.8, 0.12, "Sources: sources/references.md · 2026-12-13", fontsize=7.5, color="#666666", ha="right")

out = Path(__file__).with_name("memory-bus-diagram.png")
fig.savefig(out, bbox_inches="tight", facecolor="white")
print(f"wrote {out}")
