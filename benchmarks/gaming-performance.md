# Gaming Performance

> Last updated: 2026-12-13 · Status labels follow the [research rule](../README.md#important-research-rule) · Source IDs refer to [`sources/references.md`](../sources/references.md)

## Summary

| Source | Date | Driver era | Result | Status |
|---|---|---|---|---|
| Lisuan demos | July 2025 | Pre-release | > 70 fps at 4K High in *Black Myth: Wukong* and *Wuchang*, > 80 fps in *Shadow of the Tomb Raider* | Official (vendor claim) [M2] |
| Chaowanke (Bilibili) | 20 May 2026 | Launch | ~**41 %** of RTX 4060 (9-game 1080p geomean) | Reported [M8] → Inferred geomean |
| PC Games Hardware | Sept 2026 | ~4 months of updates | **34 %** of RTX 5060 / ~**44 %** of RTX 4060; +5 % vs RX 580 | Reported [M14] |

Two independent test suites, four months and several driver releases apart, agree that in games the LX 7G100 performs at **roughly 40–45 % of an RTX 4060**, about **RX 580 / GTX 1060 level**. Lisuan's July 2025 claim of RTX 4060-class performance was not borne out in games.

---

## 1. Lisuan's pre-release demos (July 2025)

| Game | Claimed result | Status |
|---|---|---|
| *Black Myth: Wukong* | > 70 fps, 4K High | Official (vendor claim) |
| *Wuchang: Fallen Feathers* | > 70 fps, 4K High | Official (vendor claim) |
| *Shadow of the Tomb Raider* | > 80 fps, 4K | Official (vendor claim) |

Source: [M2]. The upscaling, frame generation, and exact presets used were not disclosed. These numbers cannot be compared directly with independent results.

---

## 2. Chaowanke launch review (May 2026)

The first independent gaming review: Chaowanke (潮玩客) on Bilibili, Founders Edition unit No. 55 [M18], reported by VideoCardz [M8], Wccftech [M9], and TechSpot [M10]. The test system (CPU, driver version) was not given in the secondary reports (**Unknown**).

### 1080p results: average fps / 1 % low

| Game | Settings | **LX 7G100** | RTX 4060 | Arc B580 | RX 6600 XT | 7G100 ÷ RTX 4060 (avg) |
|---|---|---|---|---|---|---|
| Cyberpunk 2077 | Preset + FSR 3 Quality + frame gen | **88 / 70** | 232 / 164 | 243 / 183 | 220 / 185 | 38 % |
| Black Myth: Wukong | Medium + FSR 3 (63 % scale) | **56 / 41** | 115 / 94 | 81 / 60 | 98 / 80 | 49 % |
| Shadow of the Tomb Raider | Medium + TAA | **71 / 46** | 176 / 137 | 182 / 131 | 159 / 124 | 40 % |
| Forza Horizon 5 | Low preset | **48 / 18** | 228 / 189 | 240 / 200 | 262 / 215 | 21 % |
| Horizon Forbidden West | Medium + FSR 3 (60 %) + frame gen | **79 / 30** | 144 / 86 | 165 / 95 | 139 / 86 | 55 % |
| Red Dead Redemption 2 | Medium | **51 / 28** | 181 / 130 | 106 / 50 | 172 / 126 | 28 % |
| The Witcher 3 | Medium preset | **57 / 46** | 107 / 93 | 132 / 116 | 76 / 68 | 53 % |
| GTA V Enhanced | High + FSR 3 Quality + frame gen | **150 / 109** | 314 / 116 | 272 / 85 | 290 / 228 | 48 % |
| Elden Ring | Medium preset | **80 / 37** | 166 / 129 | 142 / 109 | 172 / 137 | 48 % |
| **Geometric mean (avg fps)** | | | | | | **41 %** |

fps values: **Reported** [M8]. Ratios and geomeans: **Inferred**. On the same data the 7G100 reaches **44 %** of the Arc B580 and **44 %** of the RX 6600 XT (geomean, Inferred).

### Additional titles from the same review (Wccftech transcription)

Wccftech's version of the table [M9] includes titles not in VideoCardz's [M8]:

| Game | Settings | **LX 7G100** | RTX 4060 | Arc B580 | RX 6600 XT | 7G100 ÷ RTX 4060 |
|---|---|---|---|---|---|---|
| Assassin's Creed Shadows | Medium + FSR Balanced + frame gen | **37 / 30** | 135 / 111 | 123 / 108 | 136 / 119 | 27 % |
| Counter-Strike 2 | Preset | **130.4 / 63.5** | 532 / 253 | 449 / 261 | 495.1 / 234.2 | 25 % |
| Delta Force | Medium + FSR 3 Balanced + frame gen | **81 / 45** | 209 / 129 | 213 / 42 | 189 / 127 | 39 % |
| Marvel's Spider-Man Remastered | Preset + upscaling | **87 / 43** | 166 / 110 | 218 / 118 | 140 / 84 | 52 % |
| Hogwarts Legacy | High + FSR 3 Quality + frame gen | **101 / 47** | *inconsistent in source* | *inconsistent* | *inconsistent* | — |

**Reported** [M9], with caveats. Wccftech's transcription has garbled setting labels. It calls the Horizon title *Horizon Zero Dawn* where VideoCardz says *Forbidden West* (same numbers), and its Hogwarts Legacy row has competitor averages that contradict its own chart captions. Treat this table as lower confidence than the one above.

### Observations (Reported / Inferred)

- **Compatibility was good for a first product.** Most modern DX12 games launched and ran, with "few major crashes" [M8], [M10]. Reviewers contrasted this with Moore Threads' MTT S80 launch.
- **Frame pacing is poor.** 1 % lows are often well under half the average (e.g. *Forza Horizon 5*: 48 avg / 18 low; *Horizon*: 79 / 30). Wccftech notes stuttering and frame-pacing problems [M9].
- **Widest gaps:** *Forza Horizon 5* (21 %), *CS2* (25 %), *AC Shadows* (27 %), *RDR2* (28 %). These are titles with very high draw-call counts or heavy CPU-GPU interaction, which points at driver overhead (**Inferred**).
- **Narrowest gaps:** *Horizon* (55 %), *The Witcher 3* (53 %), *Spider-Man* (52 %). Mostly older or console-port engines.
- **Frame generation flatters every card.** Several tests use FSR 3 frame generation, which roughly doubles the displayed frame rate on all cards. The ratios stay comparable, but the absolute fps are not native rendering rates.
- **No ray tracing.** Lisuan reportedly told the reviewer RT is planned for second-generation GPUs [M8], [M10].

---

## 3. PC Games Hardware, 14-game suite (September 2026)

PCGH retested the card about four months after launch, after several driver updates, against 16 other cards [M14] (original article [M15] inaccessible: bot protection).

| Card | Index | vs RTX 5060 |
|---|---|---|
| GeForce RTX 5060 | 33.0 | 100 % |
| GeForce RTX 4060 | 25.2 | 76 % |
| GeForce RTX 3060 12GB | 23.3 | 71 % |
| GeForce RTX 2060 | 17.2 | 52 % |
| **LX 7G100** | **11.1** | **34 %** |
| Radeon RX 580 | 10.6 | 32 % |
| GeForce GTX 1060 6GB | 9.0 | 27 % |

Excerpt; the full 17-card table is in [`../docs/comparisons.md`](../docs/comparisons.md#measured-game-performance-pcgh-14-games-2026). **Status: Reported.**

Tom's Hardware's reading of the results [M14]:

- Performance has "**flatlined**" despite driver updates: little gain since launch.
- **+5 %** over the RX 580, **+23 %** over the GTX 1060 6GB.
- **More than 2.2× slower** than RTX 4060-class cards; about **one third** of an RTX 5060.
- An RTX 3060 12GB is about **twice as fast**.
- Games confirmed running include *Cyberpunk 2077*, *Clair Obscur: Expedition 33*, *Assassin's Creed Shadows*, and *Battlefield 6*.

A secondary summary says that in PCGH's 1080p maximum-settings suite the card "did not reach 30 fps in any game". This could not be confirmed against the original. **Unverified.**

---

## 4. Game compatibility status

From Lisuan's FAQ as of 2026-12-13 [L8] (**Official**):

| Status | Titles |
|---|---|
| Does not launch | *Warhammer 40,000: Space Marine 2*, *Apex Legends* (DX12), *Indiana Jones and the Great Circle*, *The Last of Us Part II* |
| Visual corruption | *Assassin's Creed Odyssey*, *Rainbow Six Siege* |

Each monthly driver adds launch and rendering fixes for named games. See [`../docs/software-stack.md`](../docs/software-stack.md#game-compatibility).

---

## 5. Not yet measured / not found

| Item | Status |
|---|---|
| Board power under gaming load, idle power, perf/W | Unknown: no published measurement found |
| 1440p / 4K independent results | Unknown |
| NRSS image quality and performance vs FSR / XeSS | Unknown: reviewers used FSR 3 |
| Performance on v30.0.2260.896 (Oct 2026) drivers | Unknown |
| Linux / Proton gaming | Unknown |
| Test-system details for Chaowanke's review | Unknown |

---

## Sources used

[L8] · [M2] [M8] [M9] [M10] [M14] [M15] [M18]: see [`sources/references.md`](../sources/references.md).
