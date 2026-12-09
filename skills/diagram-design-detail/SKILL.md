---
name: diagram-design-detail
description: Create high-density panoramic architecture blueprints, deep module anatomy diagrams, cross-boundary end-to-end system maps, and optional parametric capability matrices as self-contained HTML files using Hybrid HTML/CSS Grid + embedded SVG. Reuses diagram-design's editorial aesthetic while lifting low-density node caps and enforcing visual-first, anti-wall-of-text discipline.
license: MIT
metadata:
  version: "1.1"
---

# Diagram Design Detail

Create high-density, multi-band, engineering-grade architecture diagrams as self-contained `.html` files using **Hybrid HTML/CSS Grid + embedded SVG**, inheriting the editorial aesthetic of `diagram-design` without its 9-node / 4-of-10 density cap.

Use `diagram-design` for concise, magazine-style 5–9 node overview schematics. Use `diagram-design-detail` when an architecture genuinely has **15–50+ subcomponents, deep module internals, multi-layer bands, explicit host-vs-extension boundaries, or cross-runtime pipelines** that belong on one scannable panoramic canvas.

---

## 0. Style Inheritance & Non-Invasive Reuse

This skill is strictly additive alongside sibling `../diagram-design/`:

1. **Reuse `diagram-design`'s visual DNA:** Load `../diagram-design/references/style-guide.md` (and honor any active project `.diagram-design` profile marker in `~/.diagram-design/profiles/` if present) for base tokens (`paper`, `ink`, `muted`, `soft`, `rule`, `accent`) and the 3-family typography stack (`Instrument Serif` + `Geist` + CJK sans fallback + `Geist Mono`).
2. **Monochrome + 1 Accent by default:** Do **not** add rainbow colors just because a diagram is large. Default to the calm editorial palette (`paper #f5f5f5`, white cards `#ffffff`, `ink #2d3142`, `muted #4f5d75`, and **1 accent `#bf4520`** on 1–2 focal engines).
3. **Multi-hue semantic color is strictly opt-in:** Only activate the 2–4 muted semantic hue families in [`references/palette-semantic.md`](references/palette-semantic.md) when comparing multiple competing or cooperating tracks/planes that genuinely require chromatic coding.
4. **Reuse upstream validators automatically:** Never modify `../diagram-design/`. Instead, `scripts/check_detail.py` automatically cascades sibling `../diagram-design/scripts/self_check.py` and `verify_geometry.py` on generated HTML files to catch SVG text clipping, overlaps, and geometry issues.

---

## 1. Dual-Engine Rendering Strategy

Split rendering by what each technology does best — never force hand-computed absolute coordinates onto text-rich architecture cards, and never hand-calculate dozens of Bezier curve control points directly:

| Visual Element | Rendering Engine | Why |
|---|---|---|
| Page header, legend bar, macro bands, nested module cards, KV/slot chips, micro-pipelines, schema rows, foundation strips, summary formula bar | **HTML + CSS Grid / Flexbox** *(default)* | Zero text clipping, automatic wrapping (Latin & CJK), exact column symmetry, effortless responsiveness |
| Small state machines (3–8 states), branching/routing mini-trees, compact inter-band connectors | **Inline `<svg>`** | Crisp vector geometry where topology or state transitions carry direct spatial meaning |
| Coordinate-heavy 2D capability matrices with overlapping smooth Bezier ribbons (Pattern 4 only) | **Parametric Python SVG** (`scripts/render_capability_band.py`) | Separates declarative data specs (columns, tiers, ribbon spans) from Bezier math so geometry stays exact and easy to iterate |

**Critical rule:** Inline `<svg>` and Bezier ribbons are tools, not obligations. Do **not** invent decorative curves or capability rivers when clean CSS Grid bands and structured visual primitives already make the relationships unmistakable.

---

## 2. Visual-First, Anti-Wall-of-Text Discipline (Default vs. Opt-In Prose)

A detailed architecture diagram must remain a **scannable diagram**, NOT a Markdown cheatsheet wrapped in gray boxes.

- **Default Mode (Visual-First — ALWAYS start here):**
  - **Avoid multi-line prose bullet paragraphs** (`<ul><li>Full explanatory sentence...</li></ul>`) inside architecture cards.
  - Keep every visual cell ultra-tight: **identifier/noun + short tag** (≤2–4 short English words or ≤8–12 CJK characters, or one crisp symbolic expression).
  - Translate mechanisms into the **5 Visual Primitives** documented in [`references/principles-complex.md`](references/principles-complex.md):
    1. **KV / Slot Chip Grid** (2-column compact `[key] short-label` tiles)
    2. **Micro-Pipeline** (`A → B → C → D` horizontal step blocks)
    3. **Schema Map Row** (`Key ──1:N──▶ Value { fields }`)
    4. **Split Contrast** (side-by-side 2-pane contrast like `Host | Extension` or `Reader | Writer`)
    5. **Embedded Mini SVG** (compact 3–8 node state machine or dispatch tree)
  - Put deep narrative explanations in the accompanying documentation or conversation, NOT stuffed inside diagram boxes.
- **Opt-In Annotated / Cheatsheet Mode (Flexible Escape Hatch):**
  - Do **not** hard-ban richer text when the user **explicitly asks** for detailed prose annotations or self-contained study notes inside the diagram.
  - Even when opted in, keep the primary topology visual and isolate longer notes into dedicated footer/callout strips; pass `--allow-prose` to `check_detail.py` to silence prose-density warnings.

---

## 3. Selecting a Structural Pattern

Load [`references/patterns-detail.md`](references/patterns-detail.md) and [`references/principles-complex.md`](references/principles-complex.md) before authoring.

| What you are explaining | Pattern | When to use |
|---|---|---|
| Full system / framework architecture with internal module breakdown | **1. Panoramic Layered Blueprint** *(default)* | Top entry/extension layer → central multi-column visual module anatomy → bottom shared foundation strip → mental-model formula bar |
| Deep internal design of 1–2 complex subsystems | **2. Module Deep-Dive Anatomy** | Schema structures + step-by-step micro-pipeline + inline SVG state machine on one wide canvas |
| Multi-runtime or multi-process system (Client ↔ Gateway ↔ Core ↔ Storage) | **3. Cross-Boundary End-to-End Panorama** | Distinct runtime planes with explicit wire protocols, trust boundaries, and numbered request tracks |
| Comparing 2–4 approaches across 2 explicit dimensions (abstraction tier × capability stage) | **4. Parametric Capability Matrix / River** *(optional)* | **Only** when relative coverage across 2 axes is the primary insight; generate the SVG via `scripts/render_capability_band.py` |

---

## 4. Six Principles for Complex Architecture Diagrams

Full rules and visual patterns live in [`references/principles-complex.md`](references/principles-complex.md):

1. **Containment and alignment over wires:** Express 80% of ownership, layering, and shared dependencies via macro bands, nested boxes, column alignment, and shared foundation strips — never draw 30 point-to-point spaghetti arrows.
2. **Macro-to-micro reading rhythm:** Organize into 3–5 scannable horizontal bands (Header & Legend → Entry/Upstream → Central Core Canvas ~55–65% height → Shared Foundation → Summary Formula Strip).
3. **Visual primitives over walls of text:** Unpack each core module internally using KV chips, schema rows, micro-pipelines, split contrasts, and mini SVGs — NOT multi-sentence bullet paragraphs (unless the user explicitly requests annotated mode).
4. **Explicit boundaries & noun clarity:** Separate **Host/Kernel vs. Extension**, **Static Template vs. Runtime Instance** (with cardinality `1:1` / `1:N`), and **Sync vs. Async** via solid/dashed borders, section tags, and a compact top legend.
5. **Compound zone discipline & visual honesty:** A panoramic canvas may combine multiple band grammars, but **each individual zone uses one clear visual grammar**. Whenever thickness, opacity, or shading encodes a qualitative estimate rather than measured data, state that explicitly in the caption (e.g., `Qualitative illustration, not benchmark data`).
6. **Restrained visual encoding:** Default to monochrome + 1 accent. No drop-shadow halos, no dark-mode neon by default, no hidden hover-only tooltips or collapsed tabs.

---

## 5. Creation & Visual QC Workflow

Resolve the installed `diagram-design-detail` directory (referred to below as `<skill-dir>`, e.g., `skills/diagram-design-detail` inside this repository):

1. **Clarify vocabulary, boundaries, and prose preference:** Identify Core/Host vs. Extensions, primary data/control flow, whether monochrome + 1 accent suffices (default: yes), and confirm visual-first default (only add prose explanations if explicitly requested).
2. **Load references:** Read [`references/palette-semantic.md`](references/palette-semantic.md), [`references/principles-complex.md`](references/principles-complex.md), and [`references/patterns-detail.md`](references/patterns-detail.md).
3. **Author from [`assets/template-panorama.html`](assets/template-panorama.html)** (or generate Pattern 4 SVG via `scripts/render_capability_band.py` and embed it). Keep the output a single self-contained `.html` file.
4. **Apply accessible SVG rules:**
   - Meaningful inline `<svg>` diagrams carry `role="img"`, `aria-labelledby="<slug>-title <slug>-desc"`, and first-child `<title>` / `<desc>` with unique prefixed IDs.
   - Tiny purely decorative arrows carry `aria-hidden="true"`.
5. **Run unified verification (Detail + Prose Lint + Upstream Geometry):**
   ```bash
   python3 <skill-dir>/scripts/check_detail.py <path/to/diagram.html>
   ```
   - Fix every `FAIL` error before proceeding.
   - Review every `WARN` (such as overly dense prose bullets or long text blocks); convert prose blocks into visual primitives unless the user explicitly requested annotated mode (`--allow-prose`).
   - Pass `--allow-curves` only for Pattern 4 Bezier ribbon diagrams where smooth curve envelopes intentionally bypass orthogonal-line checks.
6. **Render PNG & Visual QC (zero-Playwright Chrome/Chromium headless):**
   ```bash
   python3 <skill-dir>/scripts/render_png.py <path/to/diagram.html> <path/to/preview.png>
   ```
   - Visually inspect the rendered `@2x` PNG to catch issues static linters miss: crowded cards, awkward line wraps, clipped labels, unbalanced column heights, or label typos. Fix and re-verify before delivering.
   - The HTML also prints cleanly to single-page landscape PDF directly in any browser (`Cmd/Ctrl+P` / `@media print`).
