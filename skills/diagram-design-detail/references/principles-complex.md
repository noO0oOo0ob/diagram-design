# Design Principles for Complex Panoramic Architectures

Removing the 9-node limit does **not** mean removing design discipline. High-density architecture diagrams stay legible only when **spatial structure and compact visual primitives absorb complexity** instead of wires or walls of prose text.

---

## Principle 1: Containment and Alignment over Wires

The #1 cause of unreadable complex architecture diagrams is drawing every dependency as a line.

- **Use nesting for ownership:** If sub-modules `A1`, `A2`, `A3` live inside `Module A`, render them as recessed sub-blocks inside `Module A`'s card — zero arrows needed.
- **Use horizontal foundation strips for shared cross-cutting capabilities:** Place shared primitives (logging, schema validation, telemetry, auth) in a horizontal **Shared Foundation Band** underneath with short sub-tags. Never draw 18 upward arrows from the foundation to every box above.
- **Use column/row alignment for sequential flow:** Left-to-right or top-to-bottom stages placed in a grid with compact chevrons (`→`) communicate pipeline order far cleaner than snaking connectors.
- **Reserve drawn arrows for the primary spine:** Cross-band or cross-module arrows should depict only the **3–8 load-bearing runtime paths**.

---

## Principle 2: Macro Band Rhythm

A complex panorama should be comprehensible in **5 seconds at macro zoom** and **5 minutes at micro zoom**:

1. **Header & Visual-Encoding Strip (Top, ~10%)**
   - Title + 1-sentence core architectural thesis (so the reader knows the conclusion *before* scanning boxes).
   - Compact top legend explaining border styles, focal highlights, and (if opted in) semantic hue meanings.
2. **Upstream / Entry / Extension Band (Upper, ~15%)**
   - Shows what enters the system: clients, configs, plugins, or external protocols.
   - Explicitly separates **external / pluggable** layers (dashed border + `EXTENSION` eyebrow) from the core below.
3. **Central Core Canvas (Middle, ~55–60%)**
   - The hero visual area. Unpacks the internal architecture visually (multi-column module anatomy grid, cross-boundary runtime planes, or optional parametric 2D capability matrix).
4. **Shared Foundation + Summary Formula Strip (Bottom, ~15–20%)**
   - **Shared Foundation Band**: horizontal grid of low-level mechanisms/utilities shared across the core.
   - **Summary Formula Strip**: 1-line distilled mental model linking the key nouns and cardinalities end-to-end.

---

## Principle 3: Visual Primitives over Walls of Text

Never turn an architecture diagram into a Markdown cheatsheet wrapped in gray boxes. Multi-sentence bullet paragraphs break visual scanning and force readers to "read prose" instead of "seeing structure".

### Default Mode (Visual-First — Preferred)

- **Rule of thumb:** Avoid `<ul><li>...</li></ul>` prose paragraphs inside architecture cards. Every visual cell should carry **1 key identifier/noun + a short tag** (≤2–4 short English words or ≤8–12 CJK chars, or one crisp symbolic expression).
- **Replace prose with these 5 Visual Primitives:**

| Instead of writing prose like... | Use this Visual Primitive | Example |
|---|---|---|
| 4 bullets explaining fields/slots on an object | **1. KV / Slot Chip Grid** (2-col compact tiles) | `[auth] JWT claims` · `[cache] LRU store` · `[quota] Token bucket` · `[trace] Span ID` |
| A 2-sentence explanation of a multi-step flow | **2. Micro-Pipeline** (`A → B → C → D` chips) | `Parse` → `Validate` → `Persist` → `Emit Event` |
| Bullet text describing a `Map` / table schema | **3. Schema Map Row** (`Key ─1:N─▶ Value`) | `registry`: `ServiceKey` ─`1:1`─▶ `Entry { instance, deps[] }` |
| Paragraph contrasting two symmetric roles | **4. Split Contrast** (2 side-by-side mini-boxes) | `Write Path (Leader)` \| `Read Path (Replica)` |
| Long text explaining branches or lifecycle states | **5. Embedded Mini SVG** (3–8 node diagram) | Compact 5-state Job FSM SVG or 3-branch Router dispatch tree |

- **Keep deep prose outside the image:** Put narrative explanations, design rationale, and edge-case walkthroughs in the accompanying text or doc — let the diagram stay crisp and spatial.

### Opt-In Escape Hatch: Annotated / Cheatsheet Mode

- When the user **explicitly asks** for detailed text annotations, self-contained explanations, or cheatsheet bullets inside the diagram, richer text entries are permitted.
- Even in Annotated Mode, preserve visual scan rhythm: keep the primary module headers and pipelines graphical, isolate longer notes into clearly delimited note strips or footnotes, and validate with `check_detail.py --allow-prose`.

---

## Principle 4: Explicit Boundaries & Noun Clarity

Complex architectures confuse readers when **ownership boundaries** and **concept types** blur together:

- **Core / Host vs. Extension**: Always separate visually (distinct band or solid vs. dashed border + explicit badge `CORE` / `EXTENSION`).
- **Static Definition vs. Runtime Instance**: Mark cardinality (`1:1`, `1:N`, `0..M`) directly on schema rows or concept chains.
- **Sync vs. Async / Optional Hooks**: Solid strokes (`1.5px`) for synchronous or primary paths; dashed strokes (`4,3`) for async callbacks, optional extensions, or internal hooks.

---

## Principle 5: Compound Zone Discipline & Visual Honesty

- **One visual grammar per zone:** A panoramic canvas may combine multiple bands (e.g., upstream entry band + central module anatomy + bottom foundation strip), but **within any single sub-block or zone, stick to one clean visual grammar**. Do not cram a mini-flowchart, a tag cloud, and a 3-sentence paragraph into the same sub-box.
- **Qualitative honesty:** Whenever ribbon thickness, bar width, or cell opacity communicates a qualitative engineering judgment rather than benchmarked metrics, include an explicit short note in the band caption or footer (e.g., `Qualitative illustration, not benchmark data`).

---

## Principle 6: Shape, Density & Print Discipline

- **Shape grammar**:
  - `border-radius: 8px` → macro bands / zones.
  - `border-radius: 6px` → module cards and internal sub-blocks.
  - `border-radius: 4px` → KV chips, micro-pipeline steps, schema cells.
  - `border-radius: 999px` (pill) → **only** lightweight inline tags, bridge pills, legend chips, or bottom foundation chips (never big multi-line containers).
- **Zero visual noise**: No drop shadows (`box-shadow: none`), no heavy gradients on text cards, no glowing borders, no dense background textures behind text-heavy grids.
- **Canvas width & print safety**:
  - Target desktop viewport width `1280px–1440px` (`max-width: 1420px; margin: 0 auto;`) with responsive wrapping on narrow screens.
  - Include `@media print` with `-webkit-print-color-adjust: exact; print-color-adjust: exact;` and `@page { size: landscape; margin: 8mm; }`.
- **Visual QC before delivery**: Export a `@2x` PNG via `scripts/render_png.py` and visually inspect the rendered image to catch cramped cards, clipped labels, awkward line wraps, or prose creep before handing off the HTML.
