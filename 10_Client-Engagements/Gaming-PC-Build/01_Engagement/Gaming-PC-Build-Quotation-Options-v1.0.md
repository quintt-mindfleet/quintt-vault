---
title: Gaming PC Build — Quotation Options
type: vertical-kb
status: draft
version: v1.0
last_updated: 2026-11-28
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: founder-only
persona_routing:
  - masterpod
  - cfopod
  - ctopod
related: []
vault_path: Quintuple-KB/10_Client-Engagements/Gaming-PC-Build/01_Engagement/Gaming-PC-Build-Quotation-Options-v1.0.md
tags: [client-engagement, gaming-pc, quotation, hardware, procurement]
---

# Gaming PC Build — Quotation Options

> **Draft — not a client-facing document in its current form.** §9 contains a clean
> summary that may be copied out. §10 lists decisions still held by the Founder.
> No related vault documents exist for this engagement yet; `related:` is intentionally
> empty rather than padded with non-topical links.

## §1 — Purpose and scope

A client request for a gaming PC used **solely for gaming and game streaming**
(titles cited: GTA, multiplayer), with a stated ceiling of **₹4,00,000 for the complete
setup**, and a secondary interest in a **cheaper, more efficient** configuration.

Six quotations are specified below: three budget bands × two inclusion types.

| Band | Type 1 — system unit only | Type 2 — complete setup |
|---|---|---|
| Under ₹2,00,000 | Q1A | Q1B |
| ₹3,00,000 – ₹4,00,000 | Q2A | Q2B |
| ₹4,00,000 – ₹5,00,000 | Q3A | Q3B |

**Type 1** = tower only; client supplies or buys display, keyboard, mouse, audio separately.
**Type 2** = tower + display + keyboard/mouse + headset + UPS — a setup that can be
switched on and streamed from on delivery.

## §2 — Market conditions that set every price in this document

These are facts, dated, and they explain why the numbers look high against builds the
client may have seen from 2025.

1. **Memory is the constraint, not the GPU.** A 32GB DDR5-6000 kit that sold for ~₹6,500
   in early 2025 lists at ₹48,000–57,000 in November 2026. 2TB Gen4 NVMe is ₹24,000–33,000.
   DRAM contract prices rose roughly 10× since late 2023 on AI datacentre demand; forecasters
   now put relief in **2028**, not 2026.
2. **The GPU ladder has stretched at the top.** RTX 5090: ₹7,00,000+. RTX 5080: ₹1,95,000–2,55,000.
   RTX 5070 Ti: ₹1,43,000–1,55,000. RX 9060 XT 16GB: ₹72,000–76,000.
3. **RTX 50 Super is postponed** (reported to CES 2027) because 3GB GDDR7 modules cost
   roughly three times the 2GB parts. There is no cheaper next-generation card to wait for.
4. **GTA VI is not on PC.** It shipped 19 November 2026 on PS5/Xbox only. Rockstar has
   announced no PC version; the credible but unconfirmed reporting points to **Q1 2027**.

**Consequence for the engagement:** 2025 price benchmarks are invalid, hardware inflation
runs through 2027, and the client cannot play GTA VI on any of these machines today.

## §3 — Price basis, validity and exclusions

- Street prices as observed **24–28 November 2026**, GST inclusive, Chennai retail and
  established online sellers.
- **Valid for 7 days from issue.** RAM, SSD and GPU lines move weekly and must be
  re-confirmed at purchase order. Every quote carries a stated contingency line for this.
- **Excluded from all six quotes:** desk, chair, monitor arm, extended warranties,
  installation travel outside Chennai, and any software beyond Windows 11 Home.

## §4 — Quotation Q1A — Tower only, under ₹2,00,000

The efficiency build. Every rupee that does not produce frames or reduce risk has been removed.

| Component | Specification | ₹ |
|---|---|---|
| CPU | AMD Ryzen 5 9600X (6C/12T, Zen 5) | 20,500 |
| Cooler | Thermalright Assassin X 120 (air) | 2,000 |
| Motherboard | MSI B650M Gaming Plus WiFi | 12,500 |
| Memory | 32GB (2×16) DDR5-6000 CL36 | 50,000 |
| Graphics | Radeon RX 9060 XT 16GB | 72,000 |
| Storage | 1TB PCIe Gen4 NVMe (TLC, DRAM-less + HMB) | 16,000 |
| Power | 650W 80+ Gold, ATX 3.1 | 6,000 |
| Case | Mesh mid-tower, 3×120mm included | 3,800 |
| OS | Windows 11 Home (OEM, licensed) | 8,500 |
| Assembly, cable management, 48-hour stress test, 1-year support | | 5,000 |
| **Total** | | **1,96,300** |

**Performance envelope:** 1440p high settings, 60–100 fps in current multiplayer and
open-world titles depending on title; 1080p high refresh in esports titles. This is a
good 1440p machine, not a high-end one.

**Known compromises, stated rather than hidden:**
- 6 cores rather than the 8-core X3D. Fine at these frame rates; the ceiling is the GPU.
- AMD encoder (AMF/AV1) is behind NVIDIA NVENC for stream quality at equal bitrate.
  **Swap to RTX 5060 Ti 16GB (+₹8,000 → ₹2,04,300) if stream quality is the priority.**
- Single 1TB drive.

**Upgrade path:** two DIMM slots free (add 2×16GB when prices ease), second M.2 free
(add 2TB), AM5 socket supports a later X3D CPU without changing the board.

## §5 — Quotation Q1B — Complete setup, under ₹2,00,000

Same machine, cut to fit a usable full setup inside the cap.

| Component | Specification | ₹ |
|---|---|---|
| CPU | AMD Ryzen 5 9600X | 20,500 |
| Cooler | AMD Wraith (bundled) | 0 |
| Motherboard | MSI B650M Gaming Plus WiFi | 12,500 |
| Memory | **16GB (2×8) DDR5-6000** | 27,000 |
| Graphics | Radeon RX 9060 XT 16GB | 72,000 |
| Storage | 1TB PCIe Gen4 NVMe | 16,000 |
| Power | 650W 80+ Gold, ATX 3.1 | 6,000 |
| Case | Mesh mid-tower | 3,500 |
| OS | Windows 11 Home (OEM) | 8,500 |
| Assembly and 1-year support | | 5,000 |
| **System unit subtotal** | | **1,71,000** |
| Monitor | 27" 1440p 180Hz IPS, FreeSync/G-Sync compatible | 16,500 |
| Keyboard + mouse | Wired combo | 2,000 |
| Headset | Wired gaming headset | 2,300 |
| UPS | 1kVA line-interactive | 6,500 |
| **Total** | | **1,98,300** |

**The one real compromise is 16GB of system memory.** We protect 16GB of VRAM instead,
because VRAM cannot be added later and system memory can: two slots remain free, and a
32GB kit can be fitted when prices ease. A 16GB-RAM machine will still run everything
today; it will feel tight in 2027 titles with a browser and encoder open.

**This quote has ₹1,700 of headroom.** Any price movement on RAM breaks the cap. Present
it as the floor of what is buildable, not as a comfortable option.

## §6 — Quotation Q2A — Tower only, ₹3,00,000–₹4,00,000

This is the build we recommend. It is the last tier where every rupee still buys
something the client can feel.

| Component | Specification | ₹ |
|---|---|---|
| CPU | AMD Ryzen 7 9800X3D (8C/16T, 96MB 3D V-Cache) | 45,000 |
| Cooler | Thermalright Phantom Spirit 120 SE (dual-tower air) | 5,500 |
| Motherboard | MSI MAG B850 Tomahawk MAX WiFi (PCIe 5.0, 2.5G LAN, Wi-Fi 7) | 24,000 |
| Memory | 32GB (2×16) DDR5-6000 CL30 | 50,000 |
| Graphics | GeForce RTX 5070 Ti 16GB | 1,48,000 |
| Storage | 2TB PCIe Gen4 NVMe (TLC, DRAM cache) | 27,000 |
| Power | Corsair RM1000e, 1000W Gold, ATX 3.1 | 14,500 |
| Case | Lian Li Lancool 216 (mesh, 3 fans included) | 9,000 |
| OS | Windows 11 Home (OEM) | 8,500 |
| Assembly, stress test, 1-year support | | 7,000 |
| **Total** | | **3,38,500** |

**Performance envelope:** 1440p ultra, 100–160+ fps depending on title; 4K with DLSS
quality or performance mode. Comfortable 1440p60 streaming while gaming.

**Why these choices:**
- **9800X3D over 9850X3D:** the 9850X3D is ₹52,000 for roughly 8% more clock and no
  gaming-relevant gain. ₹7,000 better spent on storage or the contingency line.
- **1000W PSU on a ~550W system:** headroom for a later GPU upgrade and a quieter fan
  curve. Honest note — an 850W Gold would save ₹3,500 and is sufficient today.
- **Air cooling, not a 360mm AIO:** 120TDP part, 33°C Chennai ambient, and one fewer
  component that fails silently. AIO is an aesthetic upgrade only; quote separately.

## §7 — Quotation Q2B — Complete setup, ₹3,00,000–₹4,00,000

Q2A plus a complete desk setup, landing under the ₹4,00,000 ceiling with contingency intact.

| Component | ₹ |
|---|---|
| System unit (Q2A) | 3,38,500 |
| Monitor — 27" 1440p 240Hz IPS, G-Sync compatible | 17,500 |
| Mechanical keyboard + gaming mouse | 8,000 |
| Gaming headset | 6,000 |
| USB condenser microphone (streaming) | 5,500 |
| UPS — 1.5kVA line-interactive | 8,500 |
| **Total** | **3,84,000** |

**₹16,000 of headroom.** That headroom is deliberately not spent: it absorbs the RAM/GPU
price movement between quotation and delivery.

**The upgrade worth discussing:** a 27" 1440p 240Hz **QD-OLED** panel at ₹48,800 replaces
the ₹17,500 IPS and takes this quote to **₹4,15,300** — ₹15,300 over the cap. It is the
single largest visible improvement available anywhere in this document: perfect blacks,
0.03ms response, and it is what the client will actually look at for years. If the ceiling
can flex at all, it should flex here rather than into a 5080.

## §8 — Quotation Q3A — Tower only, ₹4,00,000–₹5,00,000

| Component | Specification | ₹ |
|---|---|---|
| CPU | AMD Ryzen 7 9800X3D | 45,000 |
| Cooler | 360mm AIO (aesthetic and noise, no fps gain) | 11,000 |
| Motherboard | MSI MAG B850 Tomahawk MAX WiFi | 24,000 |
| Memory | 32GB (2×16) DDR5-6000 CL30 | 50,000 |
| Graphics | GeForce RTX 5080 16GB (Zotac Solid OC — 5-year India warranty) | 2,29,000 |
| Storage | 2TB PCIe Gen4 NVMe | 27,000 |
| Power | Corsair RM1000e, 1000W Gold, ATX 3.1 | 14,500 |
| Case | Lancool 216 / O11-class showcase case | 12,000 |
| OS | Windows 11 Home (OEM) | 8,500 |
| Assembly, stress test, 1-year support | | 8,000 |
| **Total** | | **4,29,000** |

**Performance envelope:** 1440p ultra 160–240 fps, 4K high with DLSS, and the only tier
where streaming while simultaneously recording a high-bitrate local copy is comfortable
(the 5080 carries two NVENC engines; the 5070 Ti has one).

**Budget variant:** the same machine with a Galax or PNY RTX 5080 at ₹1,98,000 lands at
**₹3,98,000**. It is the cheapest way into a 5080, but these are thinner-support brands in
India — on a client machine, the ₹31,000 difference buys Zotac's five-year warranty and a
local RMA path. Recommended unless the cap is absolutely binding.

## §9 — Quotation Q3B — Complete setup, ₹4,00,000–₹5,00,000

| Component | ₹ |
|---|---|
| System unit (Q3A with Galax/PNY RTX 5080 at ₹1,98,000) | 3,98,000 |
| Monitor — 27" 1440p 240Hz **QD-OLED** | 48,799 |
| Mechanical keyboard + gaming mouse | 10,000 |
| Gaming headset | 8,000 |
| USB condenser microphone | 6,000 |
| UPS — 1.5kVA | 8,500 |
| **Total** | **4,79,300** |

A 32" 4K 240Hz QD-OLED (₹80,000–1,10,000 in place of the ₹48,799 panel) takes this to
**₹5,10,000–5,40,000** — outside the band. Mention it only if the client raises 4K
themselves; the 5080's 16GB is the limiting factor at 4K within two years.

## §10 — What the extra money actually buys

| Step | Additional spend | What changes | Assessment |
|---|---|---|---|
| Q1 → Q2 | +₹1,42,000 | 8-core X3D CPU, GPU one full tier up (~60–70% more frames), 2TB storage, 1000W PSU, better case | **Best value step in the document.** A different class of machine. |
| Q2 → Q3 | +₹90,000 | RTX 5080 over 5070 Ti: ~15–18% more frames, same 16GB VRAM | **Weakest value step.** Same memory ceiling, far more money. |
| Type 1 → Type 2 (any band) | +₹28,000 to ₹81,000 | A working setup: display, input, audio, UPS | The client cannot use the machine without this. Not optional in practice. |

**The honest summary for the client:** Q2 is the sweet spot. Q3 buys ~15% more frames for
~27% more money, and does not buy a longer useful life because the VRAM is identical. A
genuine step change above Q3 is the RTX 5090 at ₹7,00,000+, which no band here reaches.

## §11 — Efficiency notes (the client's second request)

**Where we refuse to save, on any tier:**
- Power supply — a failed PSU can take the whole build with it.
- Memory specification — 6000 CL30/36, not 5200 CL40. On AM5 the memory controller is
  sensitive and cheap kits cost frames and stability.
- Storage — TLC with DRAM cache on tier 2 and above; QLC and DRAM-less drives degrade
  badly once a 150GB game is installed on them.
- Case airflow — a mesh front with three fans. Chennai ambient is not a variable we control.
- Windows licence — a ₹1,500 grey key on a client invoice is a compliance problem the
  business owns later.

**Where we do save:**
- Air cooling over AIO (₹5,500 vs ₹11,000, identical performance).
- B-series chipset over X870E (₹24,000 vs ₹40,000; no fps difference).
- 9800X3D over 9850X3D (₹7,000 for ~8% clock).
- No RGB, no tempered-glass tax, no bundled "gaming" peripherals at markup.
- One drive now, second M.2 filled later when NAND prices ease.

**The one rule for the client's "cheaper" ask:** buy VRAM now, add system memory later.
VRAM is soldered to the card and cannot be upgraded; DIMM slots are empty and waiting.

## §12 — Risks, and how each is handled

| Risk | Impact | Handling |
|---|---|---|
| GTA VI PC timing | The headline title may not be playable until Q1 2027 (reported, unconfirmed) | State it before quoting. Offer the alternative path in §13. |
| RAM/SSD/GPU price movement | Quote erodes in 1–2 weeks | 7-day validity; contingency line held inside each total, not spent. |
| 16GB VRAM ceiling | Limiting factor by 2028–29, on every tier | Disclosed. Platform future-proofed instead: AM5, 1000W PSU, mesh case, free M.2. |
| Brand RMA quality in India | Client waits weeks on a failed card | Prefer Zotac (5-year), ASUS/MSI/Gigabyte with local service; avoid single-store imports. |
| Chennai heat and dust | Thermal throttling, fan noise | Mesh cases, air cooling, positive pressure; recommend quarterly cleaning. |
| Power quality | Data loss mid-stream, component damage | UPS included in every Type 2 quote; strongly advised for Type 1. |
| Grey-market stock | No warranty, no recourse | Buy from authorised distributors only; GST invoice on every part. |
| Streaming bandwidth | Quality ceiling is the client's upload, not the PC | Confirm ISP upload before finalising: ~25 Mbps sustained for 1440p60. |

## §13 — Client-facing summary (copy out)

- Three budget bands, each available as **tower only** or as a **complete setup**.
- **Under ₹2,00,000:** a capable 1440p machine. Complete setup reaches ₹1,98,300, with
  16GB RAM as the one compromise — upgradable later.
- **₹3,00,000–₹4,00,000:** the recommended band. 9800X3D + RTX 5070 Ti. Tower ₹3,38,500;
  complete setup ₹3,84,000.
- **₹4,00,000–₹5,00,000:** adds RTX 5080 (~15–18% more frames, same 16GB memory) and an
  OLED display. Complete setup ₹4,79,300.
- Prices are valid 7 days. Memory and graphics card prices are unstable through 2027.
- **GTA VI is currently console-only.** The PC version is unannounced; the credible
  reporting points to early 2027. Any of these machines will play it when it arrives, but
  none can play it today.
- Every quote includes assembly, a 48-hour stress test, licensed Windows, and one year of
  support. GST invoice for every component.

## §14 — Decisions held by the Founder

1. **Lead with Q2.** It is the only band where the spend maps cleanly to experience. Q1B
   is a floor, not a recommendation; Q3 is a 15% frame increase for 27% more money.
2. **Cap inclusion:** confirm whether ₹4,00,000 is a hard ceiling or a target. If hard,
   Q2B at ₹3,84,000 is the recommendation. If it can flex ~4%, Q2B with the OLED panel
   (₹4,15,800) is a materially better machine for the same client.
3. **Commercial model unresolved.** Assembly and support are costed at ₹5,000–8,000
   inside each quote. If this is a build with margin, add 8–12% and state a support
   period; if pass-through, reduce the assembly line to a labour fee and make the warranty
   liability explicit in writing.
4. **Engagement naming.** Folder is `Gaming-PC-Build`; rename to the client once known.
5. **GTA VI positioning.** Recommend a 10-minute conversation before any quotation is
   signed. The client may be budgeting ₹4,00,000 for a game they cannot play for months.

## Changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-28 | Initial draft — six quotations across three bands, two inclusion types, market basis, risks and open decisions. |
