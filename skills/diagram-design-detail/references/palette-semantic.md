# Palette & Typography (Inherited from `diagram-design`)

This file inherits the exact editorial tokens of `../diagram-design/references/style-guide.md` so large panoramic architectures, extended sequence diagrams, and concise `diagram-design` figures look like one cohesive visual family.

---

## 1. Mode A — Default: Editorial Monochrome + 1 Focal Accent

**Use Mode A by default for all architectures, sequence diagrams, and flowcharts.**

| Role | CSS Variable | Light Value (Default) | Dark Value (Opt-in) | Usage |
|---|---|---|---|---|
| `paper` | `--color-paper` | `#f5f5f5` | `#2d3142` | Page background, opaque masks behind labels/nodes |
| `paper-2` | `--color-paper-2` | `#ececec` | `#393e53` | Optional subtle diagram container surface |
| `surface` | `--color-surface` | `#ffffff` | `#353a4e` | Core service boxes, external keyed detail cards |
| `ink` | `--color-ink` | `#2d3142` | `#f5f5f5` | Primary text, core node borders, charcoal key badge |
| `muted` | `--color-muted` | `#4f5d75` | `#bfc0c0` | Secondary text, default arrows, store borders |
| `soft` | `--color-soft` | `#5a6580` | `#949eb2` | Zone eyebrows, external node borders, arrow labels |
| `rule` | `--color-rule` | `rgba(45,49,66,0.12)` | `rgba(245,245,245,0.14)` | Hairline borders for containers and external cards |
| `accent` | `--color-accent` | `#bf4520` | `#f08a59` | **1–2 focal modules**, primary headline path, focal key badge |
| `accent-tint` | `--color-accent-tint` | `rgba(191,69,32,0.08)` | `rgba(240,138,89,0.10)` | Soft wash inside focal nodes |
| `link` | `--color-link` | `#2e5aa8` | `#739fdf` | External HTTP/API calls, event bus boundary, link key badge |

### Node Treatments (Zero Corner-Tag Clutter)
Distinguish node types inside large architecture SVGs through **fill + border + zone + legend**, without corner tag boxes:
- **Focal / Core Engine (max 2)** → `fill="rgba(191,69,32,0.08)" stroke="#bf4520"`
- **Core Service** → `fill="#ffffff" stroke="#2d3142"`
- **Data Store / Cache / Index** → `fill="rgba(45,49,66,0.05)" stroke="#4f5d75"`
- **Event Bus / Async Boundary** → `fill="rgba(46,90,168,0.07)" stroke="#2e5aa8"`
- **External / Client** → `fill="rgba(79,93,117,0.09)" stroke="#5a6580"`

---

## 2. Mode B — Strictly Opt-In: Muted Series Hues (2D Capability Matrices Only)

Matches `../diagram-design/references/style-guide.md` series palette (`series-1..5`) for Pattern 4 capability matrices where overlapping curves require distinct hues:

| Token | Light | Dark | Role |
|---|---|---|---|
| `accent` | `#bf4520` | `#f08a59` | Focal approach / hotspot |
| `series-1` | `#2d6a4f` / `#7c8f6f` | `#9caf8f` | Deterministic backbone |
| `series-2` | `#2e5aa8` / `#5e7a9b` | `#82a0c0` | Protocol / transport track |
| `muted` | `#4f5d75` | `#bfc0c0` | Baseline / foundational tier |

Never backfill rainbow hues onto standard architecture or sequence diagrams.

---

## 3. Typography (Latin + CJK Seamless Stack)

```html
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&family=Noto+Serif:ital@0;1&display=swap" rel="stylesheet">
```

- **Title (`--font-serif`)**: `'Instrument Serif', 'Noto Serif', 'Songti SC', 'Noto Serif SC', Georgia, serif`
- **Node names & external cards (`--font-sans`)**: `'Geist', 'PingFang SC', 'Noto Sans SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif`
- **Arrow labels, zone headers, badges (`--font-mono`)**: `'Geist Mono', ui-monospace, 'SFMono-Regular', Menlo, monospace` *(never JetBrains Mono)*

For offline output, omit the Google Fonts `<link>` and verify with `check_detail.py --offline`.
