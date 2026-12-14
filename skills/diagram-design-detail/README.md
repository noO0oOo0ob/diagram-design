# `diagram-design-detail`

Additive companion skill to `diagram-design` for **large layered architecture panoramas, service topology diagrams, extended multi-service sequence diagrams, and complex flowcharts** — preserving `diagram-design`'s calm editorial aesthetic while relaxing its small-diagram element ceilings.

## Four Distinct Archetypes (v2.2)

1. **Layered Panorama / Capability Blueprint (`assets/template-layered-panorama.html`):** Top-to-bottom horizontal layers, optional cross-cutting side pillar, bare leaf capability tiles (zero subtitles, zero corner tags), 0–4 macro inter-layer arrows, optional 3-state muted color legend, and bottom superscript footnotes (`¹ ² ³`).
2. **Service / Module Topology (`assets/template-service-topology.html`):** Pure editorial `<svg>` for runtime call graphs (10–28 bare module boxes, `r=8` orthogonal arrows, bottom legend) + external keyed detail cards (`① ② ③`) strictly outside the `<svg>`.
3. **Extended Sequence Diagram (`assets/template-sequence-detail.html`):** First choice for detailed multi-service flows (6–10 lifelines, activation bars, sync/return/async arrows, `ALT`/`OPT`/`LOOP` frames); Flowchart/Swimlane second for decision-heavy single-actor flows.
4. **Parametric 2D Capability Matrix (`scripts/render_capability_band.py`):** Strictly opt-in smooth Bezier ribbon generator for multi-approach 2D coverage comparisons.

## Tools & Quick Verification

- `scripts/check_detail.py` — Archetype-aware verifier (cascades upstream `self_check.py` + `verify_geometry.py`, validates bare-leaf discipline, rejects nested dashboard box-soup, enforces 1-to-1 callout/footnote anchor sync).
- `scripts/render_png.py` — Zero-Playwright Chrome/Chromium Headless `@2x` PNG exporter for visual QC and direct inline Markdown image delivery (paired with the `.html` source, without raw `.png` file links).

```bash
python3 skills/diagram-design-detail/scripts/check_detail.py --strict \
  skills/diagram-design-detail/assets/template-layered-panorama.html \
  skills/diagram-design-detail/assets/template-service-topology.html \
  skills/diagram-design-detail/assets/template-sequence-detail.html
python3 scripts/test-diagram-design-detail.py
```
