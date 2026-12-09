# `diagram-design-detail`

Additive companion skill to `diagram-design` for **large panoramic architecture diagrams, extended multi-service sequence diagrams, and complex flowcharts** — preserving 100% of `diagram-design`'s pure editorial `<svg>` aesthetic while relaxing its small-diagram element caps.

## Core Design Principles (v2.0)

- **Pure `diagram-design` SVG aesthetic:** Dotted `#f5f5f5` paper, 4px grid, crisp `rx="6"` module boxes, calm zones, rounded `r=8` orthogonal connectors drawn behind boxes with masked labels, bottom horizontal legend, zero drop shadows, and zero nested HTML dashboard box-soup.
- **Minimal nodes, relationship-first topology:** Large architecture maps omit per-node corner tags, subtitles, and code-level details inside boxes so module relationships read in 5 seconds.
- **External keyed detail cards:** Essential notes and invariants live **outside** the `<svg>` (bottom strip or side rail) in clean hairline cards linked back to exact diagram nodes/zones via matching numbered/colored anchors (`①`, `②`, `③`).
- **Flows go to Sequence Diagrams first:** Detailed multi-service interactions route to extended Sequence Diagrams (or Flowcharts for decision-heavy single-actor flows) rather than being crammed into architecture maps.
- **Non-invasive upstream reuse:** Leaves `skills/diagram-design/` untouched and cascades its `self_check.py` and `verify_geometry.py` automatically inside `scripts/check_detail.py`.

## Templates & Tools

- `assets/template-architecture-panorama.html` — 16-node, 5-zone editorial architecture panorama + 3 external keyed cards (`①` `②` `③`).
- `assets/template-sequence-detail.html` — 6-lifeline extended sequence diagram with activation bars, async open arrows, and an `ALT` combined fragment.
- `scripts/check_detail.py` — Unified verifier (upstream `self_check.py` + `verify_geometry.py` cascade, external callout anchor sync, anti-box-soup & connectivity checks).
- `scripts/render_png.py` — Zero-Playwright Chrome/Chromium Headless `@2x` PNG exporter for visual QC.
- `scripts/render_capability_band.py` — Strictly opt-in parametric SVG generator for 2D capability matrices.

## Quick Verification

```bash
python3 skills/diagram-design-detail/scripts/check_detail.py skills/diagram-design-detail/assets/template-architecture-panorama.html skills/diagram-design-detail/assets/template-sequence-detail.html
python3 scripts/test-diagram-design-detail.py
```
