---
name: diagram-design-detail
description: Create large layered architecture panoramas (capability/domain blueprints with bare leaf tiles and external footnotes), service topology diagrams, extended multi-service sequence diagrams, and complex flowcharts by preserving diagram-design's editorial aesthetic while relaxing its 9-node / 5-lifeline complexity caps. Places necessary detail notes outside the diagram in keyed reference cards or footnotes, and routes detailed flows to sequence diagrams first.
license: MIT
metadata:
  version: "2.2"
---

# Diagram Design Detail

Create high-scale, publication-grade engineering diagrams as self-contained `.html` files by **preserving `diagram-design`'s calm editorial aesthetic** while lifting its small-diagram element ceilings across **four distinct architectural archetypes**.

Use `diagram-design` for concise 5–9 node overview figures. Use `diagram-design-detail` when a real system genuinely needs a **layered system panorama / capability blueprint**, a **10–28 service topology map**, **6–10 sequence lifelines**, or a **coordinated multi-diagram pack**.

---

## 0. Aesthetic Heritage: `diagram-design` Editorial DNA

This skill is strictly additive alongside sibling `../diagram-design/`:

1. **Always load upstream references first:** Reuse `../diagram-design/references/style-guide.md`, `primitives-core.md`, `primitive-icons.md`, and the matching type reference (`type-architecture.md`, `type-sequence.md`, `type-flowchart.md`, or `type-swimlane.md`).
2. **Calm editorial finish everywhere:** `#f5f5f5` warm paper, `#ffffff` crisp surfaces, `1px` hairline borders, zero drop shadows, Instrument Serif title, Geist sans labels, Geist Mono ONLY for technical identifiers/arrow labels/superscript keys, and restrained color encoding (monochrome + 1 focal accent by default, or max 3 low-saturation semantic status tints on capability panoramas).
3. **Never clutter nodes:** Never stuff boxes with corner type tags (`SVC`, `API`, `SCHEMA`, `HOOKS`, `NO CHANGE`), subtitles, SQL columns, endpoint URLs, or multi-sentence prose paragraphs.
4. **Never modify `../diagram-design/`.** Validation cascades upstream `../diagram-design/scripts/self_check.py` and `verify_geometry.py` via `scripts/check_detail.py`.

---

## 1. Mandatory 4-Way Diagram Routing Gate

Choosing the wrong diagram archetype is the #1 cause of unreadable complex diagrams. Match the request to its true visual grammar **before** authoring:

| What the reader needs to understand | Required Archetype | Visual Grammar & Starter Template |
|---|---|---|
| **1. Whole-system landscape, layered platform architecture, or domain capability blueprint** *(e.g. QA/observability panorama, platform capability stack, multi-tier architecture blueprint)* | **Layered Panorama** (`data-diagram-kind="layered-panorama"`) | Top-to-bottom horizontal layers (`3–5` bands) + optional cross-cutting right-side pillar + clean domain groups → **bare leaf capability tiles (name only, 0 subtitles, 0 corner tags)** + `0–4` subtle macro inter-layer arrows + optional 2–3 muted status fills + bottom legend & superscript footnotes (`¹ ² ³`).<br>Template: [`assets/template-layered-panorama.html`](assets/template-layered-panorama.html) |
| **2. Runtime service call graph, module dependencies, or protocol/trust boundaries** *(who calls whom, sync vs. async edges)* | **Service Topology** (`data-diagram-kind="service-topology"`) | Pure editorial `<svg>` (`10–28` bare module boxes across `2–6` zones + `r=8` orthogonal arrows behind boxes with masked labels) + **external keyed detail cards (`① ② ③`)** strictly outside the `<svg>`.<br>Template: [`assets/template-service-topology.html`](assets/template-service-topology.html) |
| **3. Detailed multi-service request, callback, retry, timeout, or event flows** | **1st choice: Extended Sequence** (`data-diagram-kind="sequence"`)<br>**2nd choice: Flowchart / Swimlane** *(decision-branch heavy)* | Pure editorial `<svg>` (`6–10` lifelines, `≤28` messages, activation bars, sync/return/async arrows, `ALT`/`OPT`/`LOOP` frames). **Never** draw multi-step procedural walkthroughs (`1A → 1B → 2A`) inside an architecture diagram.<br>Template: [`assets/template-sequence-detail.html`](assets/template-sequence-detail.html) |
| **4. Comparing 2–4 solutions across 2 continuous dimensions** *(abstraction tier × capability stage)* | **Parametric 2D Capability Matrix** *(strictly opt-in)* | Parametric smooth Bezier ribbon `<svg>` via `scripts/render_capability_band.py` with explicit qualitative disclaimer. |

**Multi-Diagram Pack Rule:** When a request asks for BOTH macroscopic architecture AND detailed request flows or single-module internals, output a coordinated set of focused `.html` files (e.g., `01-layered-panorama.html` or `01-service-topology.html`, plus `02-sequence-<flow>.html`, plus optional `03-module-<name>.html`) instead of cramming everything onto one canvas.

---

## 2. Keeping Diagrams Clean: Bare Nodes + External Keyed Notes

Load [`references/budgets-extended.md`](references/budgets-extended.md) and [`references/external-callouts.md`](references/external-callouts.md) before authoring.

- **In Layered Panoramas (Archetype 1):**
  - Hierarchy and spatial alignment carry the meaning — do **not** draw point-to-point spaghetti arrows between leaf tiles. Use only `0–4` quiet vertical arrows between macro sub-layers when directional flow matters.
  - Every `.leaf-tile` holds **only its crisp capability/module name** (2–6 CJK chars or 1–3 short English words) + optional tiny superscript (`<sup data-callout-anchor="1">1</sup>`).
  - Optionally encode maturity/support/ownership using **at most 3 low-saturation editorial fills** mapped in the bottom legend.
  - Put all clarifying notes strictly outside the layers in the **bottom footnote bar** (`data-callout-key="1"`) or **external keyed cards**.
- **In Service Topologies (Archetype 2):**
  - Render the entire topology in **pure `<svg>`** following `../diagram-design/references/type-architecture.md` and all 6 orthogonal connector rules.
  - Keep module boxes bare (module name only — no corner tags, no subtitles, no nested sub-cards).
  - Place necessary highlights strictly **outside the `<svg>`** in 2–5 **external keyed detail cards** (bottom strip or right rail) linked 1-to-1 via matching colored numbered badges (`① ② ③`) or icons.

---

## 3. Extended Complexity Budgets

Full table in [`references/budgets-extended.md`](references/budgets-extended.md):

| Archetype | `diagram-design` Default | `diagram-design-detail` Extended Cap |
|---|---|---|
| **Layered Panorama** | *(not covered — capped at 9 nodes)* | **3–5 macro layers / 15–70 bare leaf tiles / 0–4 macro arrows / ≤3 status fills / 0–6 footnotes** |
| **Service Topology** | ≤9 nodes / ≤12 arrows / ≤3 zones | **10–28 nodes / ≤40 orthogonal arrows / ≤6 zones / 0–5 external keyed cards** |
| **Extended Sequence** | ≤5 lifelines / ≤12 messages / ≤1 fragment | **6–10 lifelines / ≤28 messages / ≤3 fragments** |
| **Flowchart / Swimlane** | ≤9 nodes / ≤5 lanes | **10–28 nodes / ≤6 lanes** |

---

## 4. Creation & Visual QC Workflow

Resolve the installed `diagram-design-detail` directory as `<skill-dir>` (e.g., `skills/diagram-design-detail`):

1. **Apply the 4-Way Routing Gate:** Choose **Layered Panorama** for system landscapes & capability blueprints; **Service Topology** for call graphs & boundaries; **Extended Sequence** (1st) or **Flowchart** (2nd) for detailed flows.
2. **Load references:** Read `../diagram-design/references/style-guide.md`, `primitives-core.md`, matching upstream type reference, plus [`references/budgets-extended.md`](references/budgets-extended.md) and [`references/external-callouts.md`](references/external-callouts.md).
3. **Start from the matching template:**
   - Layered Panorama / Capability Blueprint → [`assets/template-layered-panorama.html`](assets/template-layered-panorama.html)
   - Service / Module Topology + External Keyed Cards → [`assets/template-service-topology.html`](assets/template-service-topology.html)
   - Extended Multi-Service Sequence → [`assets/template-sequence-detail.html`](assets/template-sequence-detail.html)
   - Optional 2D Capability Matrix → `python3 <skill-dir>/scripts/render_capability_band.py <spec.json>`
4. **Run unified verification:**
   ```bash
   python3 <skill-dir>/scripts/check_detail.py <path/to/diagram.html>
   ```
   Automatically enforces archetype-appropriate rules, bare-leaf hygiene, 1-to-1 anchor↔card/footnote sync, and upstream `self_check.py` + `verify_geometry.py` checks.
5. **Render `@2x` PNG & Visual QC (zero-Playwright Chrome/Chromium headless):**
   ```bash
   python3 <skill-dir>/scripts/render_png.py <path/to/diagram.html> <path/to/preview.png>
   ```
   Inspect the rendered PNG before delivering to verify clean visual rhythm, zero text clipping, zero clutter, and accurate cross-reference keys.
6. **Delivery Format (HTML Source + Direct Inline Image — NO `.png` file links):**
   - For every finished diagram, present exactly **two items**:
     1. The self-contained **`.html` source file** (for editing, browser viewing, or vector landscape PDF printing);
     2. The **rendered `@2x` PNG embedded directly inline** using standard Markdown image syntax with its absolute path:
        ```markdown
        ![Concise Diagram Caption](/absolute/path/to/diagram.png)
        ```
   - **Do NOT provide the PNG as a clickable file link** (such as `[diagram.png](file:///...)`), and never reply with only an `.html` link—IDE and agent hosts often open `.html` links as raw source code instead of rendering them.
   - **Output path hygiene:** Unless the user asks to save into their workspace, keep generated `.html` and `.png` files in the host's session artifact/scratch directory so the repository stays clean. If the `.html` is saved in the workspace AND the host requires inline images to sit inside its session artifact directory, render (or copy) the `.png` into that artifact directory and embed that absolute path.
   - **Fallback:** Only omit the inline image if local Chrome/Chromium is unavailable and `render_png.py` fails; report that explicitly and provide the `.html` source file.
