# Complex Diagram Patterns

Choose the pattern that best matches the subject's natural structure. **Do not force Pattern 4 (2D capability ribbons) or multi-hue color onto regular system architectures.** In all patterns, default to the **5 Visual Primitives** (KV/Slot Grid, Micro-Pipeline, Schema Row, Split Contrast, Mini SVG) rather than multi-line prose bullet lists.

---

## Pattern 1: Panoramic Layered Blueprint *(Default)*

**Best for:** Complete framework or platform architectures where the reader needs both the big picture AND what lives inside each core module (e.g., a plugin microkernel, a distributed API platform, or a build/runtime toolchain).

**Layout structure:**
1. **Header + Top Legend Bar** (Title, 1-line thesis, compact border/accent legend)
2. **Band 1 — Entry / External Extensions** (Horizontal grid of compact extension cards with short chip tags — dashed border = pluggable)
3. **Inter-band Spine Bridge** (Centered pills showing the exact entry protocol, e.g., `register()` / `publish()` / `mount()`)
4. **Band 2 — Central Core Blueprint** (2–4 column CSS Grid unpacking every core module into recessed visual sub-blocks: KV grids, schema map rows, micro-pipelines, split contrasts, and embedded mini SVGs; focal highlight on max 2 engines)
5. **Band 3 — Shared Foundation Strip** (Horizontal equal-column grid of cross-cutting low-level utilities)
6. **Band 4 — End-to-End Mental Model Formula** (Single horizontal chain summarizing concept cardinality & flow)

**Rendering engine:** Hybrid HTML/CSS Grid + compact inline `<svg>`.  
**Default color:** Mode A (Monochrome + 1 Focal Accent).

---

## Pattern 2: Module Deep-Dive Anatomy

**Best for:** Zooming into 1 or 2 intricate subsystems (e.g., a Job Scheduler 7-state lifecycle + rollback ledger, or a Request Router's middleware + cache lookup pipeline).

**Layout structure:**
1. **Header** (Module name, source file path in mono, 1-line core invariant)
2. **3-Column Anatomy Grid** (each column uses one clear visual grammar):
   - **Left Column**: Memory / Data Structures (Schema Map rows + KV slot grids with exact keys and ownership links)
   - **Center Column**: Execution / Decision Pipeline (vertical or branching micro-pipelines + embedded mini decision-tree SVG)
   - **Right Column**: State Machine & Rollback Guarantees (inline SVG state diagram + reverse-order cleanup pipe)
3. **Bottom Invariants Strip**: 2–3 compact invariant chips (not paragraphs).

**Rendering engine:** Hybrid HTML/CSS Grid + compact inline `<svg>`.  
**Default color:** Mode A (Monochrome + 1 Focal Accent).

---

## Pattern 3: Cross-Boundary End-to-End Panorama

**Best for:** Multi-process, multi-runtime, or distributed systems (e.g., Web Client ↔ Edge Gateway ↔ Core Host ↔ Worker Sandbox / Storage).

**Layout structure:**
1. **Header + Boundary Legend** (Process boundary, wire protocol, trust boundary)
2. **Parallel Runtime Columns or Horizontal Swim-Bands**, separated by explicit dashed **Boundary Dividers** labeled with the wire format / IPC mechanism (`HTTPS / WS`, `gRPC`, `stdio`, `SQLite / WAL`)
3. **Forward & Return Request Tracks** annotated along top/bottom tracks (`① → ② → ③ → ④`) so the reader traces one concrete request end-to-end without crossing lines.
4. **Bottom Guarantees Strip**: Compact chips for reconnection, persistence, failure containment, or isolation contracts.

**Rendering engine:** Hybrid HTML/CSS Grid + compact inline `<svg>`.  
**Default color:** Mode A (with `--link` blue strictly for wire/network crossings) or opt-in Mode B (at most 2–3 hues if distinguishing independent runtime planes improves scan speed).

---

## Pattern 4: Parametric Capability Matrix / River *(Strictly Optional)*

**Best for:** Architecture or technology comparisons where **2–4 competing or complementary approaches** span a shared 2D coordinate space (X-axis = capability stages or lifecycle phases; Y-axis = abstraction tiers L1–L4) and **overlapping coverage + relative strength** is the central argument.

**When NOT to use:** Do **not** use for ordinary software module architectures, class/service relationships, or single-system internals.

**Layout structure:**
1. **Header + Visual-Encoding Pill Bar** (Explicitly maps each color/dash/thickness to an approach)
2. **Band 1 — Shared Upstream Pipeline** (Horizontal flow of shared inputs producing a unified intermediate artifact)
3. **Band 2 — 2D Capability Matrix (Parametric `<svg>` generated via `scripts/render_capability_band.py`)**:
   - Grouped X-axis column headers (2–3 phase groups → 5–8 sub-dimensions)
   - Y-axis abstraction tiers (`L1`..`L4`) with bottom-to-top axis labels and light horizontal guide bands
   - Smooth cubic-Bezier semi-transparent ribbons (`fill-opacity: 0.16–0.32`, crisp strokes) computed parametrically from per-column `[y_low, y_high]` specs
   - Labels placed strictly inside non-overlapping wide pockets of each ribbon
   - Explicit qualitative caption (`Qualitative illustration, not benchmark data`) when values are illustrative rather than measured
4. **Band 3 — Shared Foundation Strip** (Horizontal row of common infrastructure pills)
5. **Band 4 — Synergy Formula Bar** (How the approaches compose together).

**Rendering engine:** Hybrid HTML shell + **Parametric Python SVG** (`scripts/render_capability_band.py`) so curves stay smooth and data tweaks require editing only the JSON spec. Validate with `check_detail.py --allow-curves`.  
**Color:** Opt-in Mode B (3–4 muted semantic hues max, with optional soft gradients inside envelopes).
