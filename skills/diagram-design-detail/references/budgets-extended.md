# Extended Complexity Budgets & Multi-Diagram Decomposition

`diagram-design-detail` preserves `diagram-design`'s calm editorial visual system (`#f5f5f5` warm paper, `1px` hairline borders, zero drop shadows, 4px grid on SVG topologies) and relaxes element caps per archetype while enforcing strict per-node minimalism.

---

## 1. Per-Archetype Extended Budgets

| Archetype | `data-diagram-kind` | Elements / Capacity | Connections | Grouping / Pillars | External Notes |
|---|---|---|---|---|---|
| **Layered Panorama (Capability / System Blueprint)** | `layered-panorama` | **3–5 macro layers**, **15–70 bare leaf tiles** (≤3 words / ≤6 CJK chars per tile) | **0–4 macro inter-layer arrows** (no point-to-point spaghetti) | Domain groups + optional 1 cross-cutting side pillar; ≤3 semantic status fills | **Bottom legend + 0–6 superscript footnotes (`¹..⁶`)** or 2–4 external keyed cards |
| **Service / Module Topology** | `service-topology` | **10–28 bare module boxes** (pure `<svg>`) | **≤40 orthogonal `r=8` edges** | **≤6 calm zones** (max 2 levels: Zone → Box), 1–2 coral focal nodes | **0–5 external keyed cards** outside `<svg>` linked via `①..⑤` |
| **Extended Sequence (Detailed Flow)** | `sequence` | **6–10 lifelines** (pure `<svg>`) | **≤28 messages** (sync / return / async) | **≤3 combined fragments** (`ALT`/`OPT`/`LOOP`, max nesting 1) | **0–3 external cards** for SLA/retry notes |
| **Flowchart / Swimlane (Branch Flow)** | `flowchart` | **10–28 steps** (pure `<svg>`) | **≤36 transitions** | **≤6 swimlanes** | **0–3 external cards** |
| **2D Capability Matrix *(opt-in)*** | `capability-matrix` | **≤8 columns × ≤4 tiers** | **≤4 ribbons / lines** | **≤3 column groups** | **0–3 external cards** + qualitative caption |

---

## 2. Archetype Selection Rules (Never Confuse Panorama vs. Topology vs. Flow)

1. **Layered Panorama vs. Service Topology:**
   - If the reader asks for a **"platform architecture panorama", "tech stack landscape", "capability matrix / system blueprint"** where layers, domains, coverage, and shared foundations are the story → use **Layered Panorama** (`template-layered-panorama.html`). Do NOT force it into a left-to-right flow chart!
   - If the reader asks **"how do these services call each other / what is the runtime topology and protocol boundary"** → use **Service Topology** (`template-service-topology.html`).
2. **Detailed Flows Always Leave the Architecture Map:**
   - Never draw numbered multi-step walkthroughs (`1A → 1B → 2A → 2B`) inside either a Layered Panorama or a Service Topology.
   - Multi-service interactions → **Extended Sequence Diagram** (1st choice).
   - Single-actor decision branching → **Flowchart / Swimlane** (2nd choice).
3. **Bare Nodes Everywhere:**
   - Omit per-node corner type tags (`SVC`, `API`, `SCHEMA`, `HOOKS`, `NO CHANGE`), omit subtitles inside boxes, and omit multi-sentence prose inside leaf tiles. Put necessary caveats strictly outside the canvas in superscript footnotes or external keyed cards.

---

## 3. Multi-Diagram Pack Naming

When documenting a large system across structure + flows + internals, emit clean sibling `.html` files:

| File | Focus | Archetype |
|---|---|---|
| `01-panorama.html` | Macro system layers, capability domains, cross-cutting pillars + footnotes | **Layered Panorama** |
| `02-topology.html` | Runtime service call graph, protocol/trust boundaries + external keyed cards `①..③` | **Service Topology** |
| `03-sequence-<flow>.html` | End-to-end request/event flow, retries, timeouts, `ALT` branches | **Extended Sequence** *(preferred for detailed flows)* |
| `04-module-<name>.html` | Deep internal anatomy (state machine, storage model) of one focal module | **Focused Drill-Down** |
