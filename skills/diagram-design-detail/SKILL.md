---
name: diagram-design-detail
description: Create large editorial architecture panoramas, extended multi-service sequence diagrams, and complex flowcharts by preserving diagram-design's pure SVG aesthetic while relaxing its 9-node / 5-lifeline complexity caps. Places necessary detail notes outside the diagram in keyed reference cards linked by badges, icons, or colors, and routes detailed flows to sequence diagrams first.
license: MIT
metadata:
  version: "2.0"
---

# Diagram Design Detail

Create high-scale, publication-grade engineering diagrams as self-contained `.html` files by **keeping 100% of `diagram-design`'s pure editorial `<svg>` aesthetic** while lifting its strict small-diagram budgets for real-world complex systems.

Use `diagram-design` for concise 5–9 node overview figures. Use `diagram-design-detail` when a real system genuinely needs **10–28 modules across layers**, **6–10 sequence lifelines**, or **a coordinated multi-diagram pack** (clean topology map + separate sequence/detail views).

---

## 0. Aesthetic Heritage: Pure `diagram-design` Editorial SVG

This skill is strictly additive alongside sibling `../diagram-design/` and **inherits its exact visual grammar — never invent a nested HTML box-wall dashboard**:

1. **Always load upstream references first:** Reuse `../diagram-design/references/style-guide.md`, `primitives-core.md`, `primitive-icons.md`, and the matching type reference (`type-architecture.md`, `type-sequence.md`, `type-flowchart.md`, or `type-swimlane.md`).
2. **Pure editorial `<svg>` canvas:** Clean `#f5f5f5` paper (optional light 22×22 dot pattern), 4px coordinate grid, 1px hairline borders, zero drop shadows, `rx="6"` module boxes, `rx="8"` calm zones (`rgba(45,49,66,0.02)`), rounded `r=8` orthogonal elbow arrows drawn behind boxes with masked labels (6–10px gap), and a bottom horizontal legend strip.
3. **1–2 focal coral accents (`#bf4520`) by default:** Everything else stays calm `ink` / `muted` / `soft`, plus `link` blue (`#2e5aa8`) for external/RPC/event boundaries. Multi-hue palettes (`references/palette-semantic.md`) remain strictly opt-in for 2D capability matrices.
4. **Never modify `../diagram-design/`.** All validation cascades upstream `../diagram-design/scripts/self_check.py` and `verify_geometry.py` automatically via `scripts/check_detail.py`.

---

## 1. Mandatory Diagram Routing Gate (Structure vs. Flows vs. Internals)

Never cram topology, multi-step request flows, and code-level implementation details into one unreadable mega-diagram. Route each concern to its native visual grammar:

| What needs to be shown | Required Diagram Type | Rule |
|---|---|---|
| **System topology, layers, boundaries, and inter-module relationships** | **Extended Architecture SVG** (`assets/template-architecture-panorama.html`) | Show **who connects to whom** via real orthogonal arrows. Keep nodes crisp and minimal. Put necessary highlights in **external keyed cards** outside the `<svg>`. |
| **Detailed multi-service request, callback, retry, timeout, or event flows** | **1st choice: Extended Sequence Diagram** (`assets/template-sequence-detail.html`)<br>**2nd choice: Extended Flowchart / Swimlane** (when branching logic dominates within 1–2 actors) | **Never** encode multi-step procedural walkthroughs (`1A → 1B → 2A`) inside an architecture diagram. |
| **Deep internals of one complex module** (state machine, schema tables, internal pipeline) | **Separate Focused Drill-Down Diagram** | Split into its own `.html` file (`03-module-<name>.html`) rather than stuffing fields, URLs, or state machines inside the main architecture overview. |
| **Comparing 2–4 solutions across 2 continuous dimensions** | **Optional Parametric Capability Matrix** (`scripts/render_capability_band.py`) | Strictly opt-in when overlapping coverage curves are the central point. |

**Multi-Diagram Pack Rule:** When a request covers BOTH overall architecture AND detailed flows or module internals, output a coordinated set of clean single-purpose `.html` files (e.g., `01-architecture.html`, `02-sequence-<flow>.html`, `03-module-<name>.html`) instead of one cluttered page.

---

## 2. Large Architecture Rules (Zero Clutter Inside the Canvas)

Load [`references/budgets-extended.md`](references/budgets-extended.md) and [`references/external-callouts.md`](references/external-callouts.md) before authoring.

### Inside the Main Architecture `<svg>`
1. **Relationships first:** Every module must connect cleanly via orthogonal `r=8` arrows (sync solid, async/event dashed, external/RPC `link` blue, primary path `accent`). Never build a grid of unlinked isolated cards.
2. **Module boxes stay bare and scannable:**
   - **Default:** Put **only the crisp Module Name** inside each box (Geist 600, centered; wrap to 2 short lines only for long names).
   - **No corner type-tag clutter** (`EXT`, `SVC`, `GATEWAY`, `SCHEMA`, `HOOKS`, `NO CHANGE`...) and **no subtitles** inside large panoramic architecture boxes — distinguish roles via **zone grouping, fill/stroke treatment, optional clean icon (`../diagram-design/references/primitive-icons.md`), and the bottom legend**.
   - **No implementation details inside boxes:** Never put database columns, endpoint paths, parameter mappings, refactor checklists, or multi-step bullets inside the architecture `<svg>`.
3. **Max 2 nesting levels:** Only `Zone → Module Box`. Leave generous breathing room (≥35–40% open canvas).
4. **No decorative header/band noise:** One Instrument Serif `<h1>` title (+ optional single concise thesis line). No stacked eyebrow/badge/uppercase-tag bars around the diagram.

### Outside the `<svg>`: External Keyed Detail Cards
When a panoramic architecture genuinely needs concise explanatory details (invariants, key design choices, migration boundaries, protocol notes):
- **Place them strictly OUTSIDE the `<svg>`** — in a clean **bottom card strip** (varied-width grid like `1.1fr 1fr 0.95fr`) or a **right-side margin rail** (wide desktop layout).
- **Link cards to exact diagram positions via matching visual keys:** Place a clean circled number badge (`①` `②` `③` with `data-callout-anchor="1"`), matching color dot (`accent` / `link` / `ink`), or matching icon directly on the 2–5 key nodes/zones inside the `<svg>`, and pair each with a matching white hairline card (`data-callout-key="1"`) outside the `<svg>`.
- See [`references/external-callouts.md`](references/external-callouts.md) for exact SVG anchor and HTML card markup.

---

## 3. Extended Complexity Budgets

Full table in [`references/budgets-extended.md`](references/budgets-extended.md):

| Diagram Type | `diagram-design` Default | `diagram-design-detail` Extended Cap | If Exceeded |
|---|---|---|---|
| **Architecture Panorama** | ≤9 nodes / ≤12 arrows / ≤3 zones | **10–28 nodes / ≤40 arrows / ≤6 zones** | Split domain views or extract drill-down module diagrams |
| **External Keyed Cards** | ≤3 generic summary cards | **2–5 keyed cards outside `<svg>`** (strictly paired to `①..⑤` anchors) | Move deeper specs into docs or separate module diagram |
| **Sequence Diagram** | ≤5 lifelines / ≤12 messages / ≤1 fragment | **6–10 lifelines / ≤28 messages / ≤3 fragments** | Split by scenario (happy path vs. failure/async path) |
| **Flowchart / Swimlane** | ≤9 nodes / ≤5 lanes | **10–28 nodes / ≤6 lanes** | Split into top-level flow + sub-process diagram |

All 6 mandatory orthogonal connector rules from `../diagram-design/references/primitives-core.md` still apply without exception (except `--allow-curves` for Pattern 4 Bezier ribbons).

---

## 4. Creation & Visual QC Workflow

Resolve the installed `diagram-design-detail` directory as `<skill-dir>` (e.g., `skills/diagram-design-detail`):

1. **Apply the Routing Gate:** Separate topology (Architecture SVG + optional external keyed cards) from detailed flows (Sequence first, Flowchart second) and single-module deep-dives.
2. **Load references:** Read `../diagram-design/references/style-guide.md`, `primitives-core.md`, the matching upstream type reference (`type-architecture.md` / `type-sequence.md`), plus [`references/budgets-extended.md`](references/budgets-extended.md) and [`references/external-callouts.md`](references/external-callouts.md).
3. **Start from the clean v2.0 templates:**
   - Panoramic architecture + external keyed cards → [`assets/template-architecture-panorama.html`](assets/template-architecture-panorama.html)
   - Extended multi-service sequence flow → [`assets/template-sequence-detail.html`](assets/template-sequence-detail.html)
   - Optional 2D capability matrix → `python3 <skill-dir>/scripts/render_capability_band.py <spec.json>`
4. **Run unified verification (Detail Rules + Anchor Sync + Upstream Geometry):**
   ```bash
   python3 <skill-dir>/scripts/check_detail.py <path/to/diagram.html>
   ```
   This automatically cascades upstream `self_check.py` and `verify_geometry.py` (catching diagonal lines, overlaps, label collisions, and accessibility issues) and validates external callout anchors and anti-box-soup hygiene.
5. **Render `@2x` PNG & Visual QC (zero-Playwright Chrome/Chromium headless):**
   ```bash
   python3 <skill-dir>/scripts/render_png.py <path/to/diagram.html> <path/to/preview.png>
   ```
   Visually inspect the PNG before delivering to verify clean breathing room, readable labels, zero clutter, and accurate visual links between SVG anchors and external cards.
