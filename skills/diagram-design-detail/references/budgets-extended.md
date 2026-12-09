# Extended Complexity Budgets & Multi-Diagram Decomposition

`diagram-design-detail` preserves `diagram-design`'s visual system (`4px` grid, orthogonal `r=8` connectors, hairline borders, zero shadows, calm paper aesthetic) and relaxes **only** the small-diagram element ceilings so real production systems can be depicted cleanly without artificial fragmentation — while still preventing unreadable wall-of-boxes dumps.

---

## 1. Per-Type Extended Budgets

| Diagram Type | Nodes / Lifelines | Connections / Messages | Grouping / Fragments | Accent (`#bf4520`) | External Keyed Cards |
|---|---|---|---|---|---|
| **Architecture Panorama** | **10–28 modules** | **≤40 orthogonal edges** | **≤6 calm zones** (max 2 levels: Zone → Box) | **1–2 focal nodes** (+ 1 primary path) | **0–5 cards** outside `<svg>`, anchored via `①..⑤` / icon / color |
| **Sequence Diagram (Detailed Flow)** | **6–10 lifelines** | **≤28 messages** | **≤3 combined fragments** (`ALT`/`OPT`/`LOOP`, max nesting 1) | **1–2 headline messages** | **0–3 cards** outside `<svg>` for SLA/retry notes |
| **Flowchart / Swimlane (Branch Flow)** | **10–28 steps** | **≤36 transitions** | **≤6 swimlanes** | **1–2 focal paths/steps** | **0–3 cards** outside `<svg>` |
| **Single-Module Drill-Down** | **6–16 internal parts** | **≤22 edges** | **≤3 zones** | **1–2 focal states/stores** | **0–3 cards** outside `<svg>` |
| **2D Capability Matrix *(opt-in)*** | **≤8 columns × ≤4 tiers** | **≤4 ribbons / lines** | **≤3 column groups** | Per-series semantic hue (Mode B) | **0–3 cards** outside `<svg>` |

---

## 2. Cleanliness Rules for Large Architecture Panoramas

Lifting the node cap from 9 to 28 **requires stricter per-node minimalism**, not looser density:

1. **Bare module boxes by default:** Inside a large architecture `<svg>` (≥10 nodes), put **only the Module Name** inside each box (Geist 600, centered). Omit per-node corner type tags (`SVC`, `API`, `DB`, `EXT`) and omit per-node subtitles — let **zone placement, fill/stroke style, optional clean icon (`../diagram-design/references/primitive-icons.md`), and the bottom legend** carry the node category.
2. **Real module-to-module topology:** Every core module should participate in the orthogonal edge graph. If a diagram has 15 boxes and fewer than 8 inter-box edges, it is a box list, not an architecture diagram.
3. **Short edge labels only:** ≤12 chars (`HTTPS`, `gRPC`, `MQ`, `SQL`, `CACHE`, `PUB/SUB`), placed on an opaque `paper` mask with a 6–10px gap from the stroke. Skip labels when the protocol is uniform and obvious from the legend.
4. **4px grid & generous lanes:** Keep ≥48–64px horizontal alley space between tiers so fanned orthogonal elbows (`r=8`, ports ≥12px apart) stay effortless to trace without crossings.
5. **No procedural flows inside architecture maps:** Never draw numbered walkthrough steps (`1A → 1B → 2A → 2B`) inside an architecture diagram. Extract every detailed flow into a **Sequence Diagram** (first choice) or **Flowchart** (second choice).

---

## 3. When to Split into a Multi-Diagram Pack

Split cleanly into multiple focused `.html` files whenever a single system story crosses concerns:

| File | Focus | Type |
|---|---|---|
| `01-architecture.html` | Whole-system tiers, boundaries, module relationships + 2–5 external keyed cards (`①..⑤`) | **Extended Architecture SVG** |
| `02-sequence-<flow>.html` | End-to-end synchronous & asynchronous interaction trace across services, timeouts, `ALT` branches | **Extended Sequence SVG** *(preferred for detailed flows)* |
| `03-flow-<decision>.html` | Complex branching/routing/state decision logic within 1–2 actors | **Extended Flowchart / Swimlane SVG** *(when sequence is not the dominant axis)* |
| `04-module-<name>.html` | Deep internal anatomy (state machine, storage schema, or internal hooks) of one focal module | **Focused Drill-Down SVG** |

Each file remains 100% self-contained, opens cleanly by double-clicking, passes `check_detail.py`, and prints to single-page landscape PDF.
