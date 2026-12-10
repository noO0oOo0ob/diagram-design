# Palette & Typography (Inherited from `diagram-design`)

This file inherits the exact editorial tokens of `../diagram-design/references/style-guide.md` so layered panoramas, service topologies, extended sequence diagrams, and concise `diagram-design` figures look like one cohesive visual family.

---

## 1. Mode A — Default: Editorial Monochrome + 1 Focal Accent

**Use Mode A by default for Service Topologies, Sequence Diagrams, and Flowcharts.**

| Role | CSS Variable | Light Value (Default) | Dark Value (Opt-in) | Usage |
|---|---|---|---|---|
| `paper` | `--color-paper` | `#f5f5f5` | `#2d3142` | Page background, opaque masks behind labels/nodes |
| `paper-2` | `--color-paper-2` | `#ececec` | `#393e53` | Optional subtle diagram container surface |
| `surface` | `--color-surface` | `#ffffff` | `#353a4e` | Core service boxes, layer bands, external keyed cards |
| `ink` | `--color-ink` | `#2d3142` | `#f5f5f5` | Primary text, core node borders, charcoal key badge |
| `muted` | `--color-muted` | `#4f5d75` | `#bfc0c0` | Secondary text, default arrows, store borders |
| `soft` | `--color-soft` | `#5a6580` | `#949eb2` | Zone eyebrows, external node borders, arrow labels |
| `rule` | `--color-rule` | `rgba(45,49,66,0.12)` | `rgba(245,245,245,0.14)` | Hairline borders for containers and external cards |
| `accent` | `--color-accent` | `#bf4520` | `#f08a59` | **1–2 focal modules**, primary headline path, focal key badge |
| `accent-tint` | `--color-accent-tint` | `rgba(191,69,32,0.08)` | `rgba(240,138,89,0.10)` | Soft wash inside focal nodes |
| `link` | `--color-link` | `#2e5aa8` | `#739fdf` | External HTTP/API calls, event bus boundary, link key badge |

---

## 2. Layered Panorama Semantic State Tints (Max 3 Muted Fills)

On **Layered Panoramas / Capability Blueprints**, bare leaf tiles may optionally encode 2–3 maturity, controllability, or ownership states using low-saturation editorial tints derived directly from `diagram-design`'s own `accent`, `link`, and `ink` hues (≥4.5:1 text contrast):

| State Role | Fill | Text Ink | Example Legend Meaning |
|---|---|---|---|
| **Primary / Active / Controllable** | `rgba(191,69,32,0.10)` | `#7d2910` | Observable & Controllable / Production GA |
| **Secondary / Observable / Partial** | `rgba(46,90,168,0.10)` | `#1e3f7a` | Observable / Read-only / Beta |
| **Neutral / Planned / Manual** | `rgba(45,49,66,0.06)` | `#4f5d75` | Planned / Unsupported / Manual |

Never exceed 3 semantic state fills in a capability panorama, and always define every active fill in the bottom legend strip.

---

## 3. Mode B — Strictly Opt-In: Muted Series Hues (2D Capability Matrices Only)

Matches `../diagram-design/references/style-guide.md` series palette (`series-1..5`) for Pattern 4 overlapping ribbon charts:

| Token | Light | Dark | Role |
|---|---|---|---|
| `accent` | `#bf4520` | `#f08a59` | Focal approach / hotspot |
| `series-1` | `#2d6a4f` / `#7c8f6f` | `#9caf8f` | Deterministic backbone |
| `series-2` | `#2e5aa8` / `#5e7a9b` | `#82a0c0` | Protocol / transport track |
| `muted` | `#4f5d75` | `#bfc0c0` | Baseline / foundational tier |

---

## 4. Typography (Latin + CJK Seamless Stack)

```html
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&family=Noto+Serif:ital@0;1&display=swap" rel="stylesheet">
```

- **Title (`--font-serif`)**: `'Instrument Serif', 'Noto Serif', 'Songti SC', 'Noto Serif SC', Georgia, serif`
- **Node names, leaf tiles & external notes (`--font-sans`)**: `'Geist', 'PingFang SC', 'Noto Sans SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif`
- **Arrow labels, zone headers, badges, superscripts (`--font-mono`)**: `'Geist Mono', ui-monospace, 'SFMono-Regular', Menlo, monospace` *(never JetBrains Mono)*

For offline output, omit the Google Fonts `<link>` and verify with `check_detail.py --offline`.
