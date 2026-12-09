# `diagram-design-detail`

Additive companion skill to `diagram-design` for **high-density panoramic architecture blueprints, deep module anatomy diagrams, cross-boundary end-to-end system maps, and optional parametric 2D capability matrices**.

## Why a Sibling Skill?

`diagram-design` intentionally caps diagrams at 5–9 nodes to produce crisp magazine-style overviews. When documenting complex engineering systems with 15–50+ subcomponents, internal data structures, state machines, and explicit host-vs-extension boundaries on one canvas, `diagram-design-detail` preserves the exact same editorial aesthetic (`Instrument Serif` + `Geist` + `Geist Mono`, monochrome + 1 focal accent, hairline borders, zero shadows) while switching to **Hybrid HTML/CSS Grid + embedded SVG** and enforcing **visual-first, anti-wall-of-text discipline**.

## Key Capabilities

- **Non-invasive reuse:** Leaves `skills/diagram-design/` untouched and cascades its `self_check.py` and `verify_geometry.py` automatically inside `scripts/check_detail.py`.
- **Visual-first by default, flexible when needed:** Replaces boxed prose paragraphs with 5 compact visual primitives (KV slot grids, micro-pipelines, schema map rows, split contrasts, and embedded mini SVGs) with a soft `WARN` linter (`--allow-prose` unlocks annotated cheatsheet mode when requested).
- **Zero-Playwright PNG export (`scripts/render_png.py`):** Renders exact-height `@2x` PNGs via local Chrome/Chromium Headless for quick visual QC.
- **Parametric 2D Capability Matrices (`scripts/render_capability_band.py`):** Generates smooth cubic-Bezier capability ribbons from a clean JSON spec for Pattern 4 comparisons without hand-computing curve coordinates.

## Quick Verification

```bash
python3 skills/diagram-design-detail/scripts/check_detail.py --strict-prose skills/diagram-design-detail/assets/template-panorama.html
python3 scripts/test-diagram-design-detail.py
```
