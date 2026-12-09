# Palette & Typography (Inherited + Opt-In Semantic Extension)

This file inherits its base design tokens directly from `../diagram-design/references/style-guide.md` so panoramic diagrams feel like the exact same editorial family as concise `diagram-design` figures.

---

## 1. Mode A — Default: Editorial Monochrome + 1 Focal Accent

**Use Mode A by default for all complex architectures** unless comparing multiple parallel/competing solutions genuinely requires color coding.

| Semantic Role | CSS Variable | Light Value (Default) | Dark Value (Opt-in) | Usage |
|---|---|---|---|---|
| `paper` | `--paper` | `#f5f5f5` | `#242836` | Outer page background, subtle recessed zones |
| `surface` | `--surface` | `#ffffff` | `#2d3142` | Elevated module cards, bands, foundation chips |
| `surface-alt` | `--surface-alt` | `#eff1f4` | `#353a4e` | Recessed internal sub-blocks (data stores, state tables) |
| `ink` | `--ink` | `#2d3142` | `#f5f5f5` | Primary titles, module headings, strong borders |
| `muted` | `--muted` | `#4f5d75` | `#bfc0c0` | Secondary labels, strokes, arrows |
| `soft` | `--soft` | `#5a6580` | `#949eb2` | Micro-captions, eyebrows, band headers |
| `rule` | `--rule` | `rgba(45,49,66,0.12)` | `rgba(245,245,245,0.14)` | Hairline borders for cards and bands |
| `rule-strong` | `--rule-strong` | `rgba(45,49,66,0.28)` | `rgba(245,245,245,0.30)` | Dashed boundaries, key container frames |
| `accent` | `--accent` | `#bf4520` | `#f08a59` | **1–2 focal modules** and primary headline path only |
| `accent-tint` | `--accent-tint` | `rgba(191,69,32,0.06)` | `rgba(240,138,89,0.10)` | Soft wash inside focal module cards |
| `accent-border` | `--accent-border` | `rgba(191,69,32,0.42)` | `rgba(240,138,89,0.48)` | Focal card border |
| `link` | `--link` | `#2e5aa8` | `#739fdf` | External / wire / protocol calls (sparingly) |

### Hierarchy without Rainbow Color
When staying in Mode A, distinguish complex structures through **surface contrast + border style + weight**, not extra hues:
- **Core / Kernel** → solid `#2d3142` or hairline solid card on subtle `#f5f5f5` band
- **Focal Engine (max 2)** → `--accent-tint` fill + `--accent-border` + accent eyebrow tag
- **Internal Data Store / Table** → recessed `--surface-alt` fill + subtle border
- **External Extension / Optional Hook** → dashed `--rule-strong` border (`1px dashed`)

---

## 2. Mode B — Strictly Opt-In: Restrained Semantic Hues (Max 3–4 Families)

Activate Mode B **only when** the diagram compares multiple parallel solutions, tracks, or independent architectural planes where monochrome encoding would force the reader to re-read labels constantly (e.g., comparing `REST` vs `GraphQL` vs `gRPC` across system layers).

Every semantic hue ships as a **low-saturation 3-token editorial bundle** (all text tokens hold ≥4.5:1 contrast on their paired tint):

| Family | Typical Role | Tint (`fill`) | Border (`stroke`) | Text (`ink`) |
|---|---|---|---|---|
| **Neutral Slate** | Shared foundation, low-level primitives, baseline tier | `rgba(79,93,117,0.07)` | `rgba(79,93,117,0.32)` | `#3a4659` |
| **Editorial Sage** | Deterministic backbone, primary integrated track | `rgba(61,122,74,0.08)` | `rgba(61,122,74,0.42)` | `#275731` |
| **Burnt Amber / Coral** | Dynamic / adaptive engine, focal hotspot | `rgba(191,69,32,0.08)` | `rgba(191,69,32,0.45)` | `#9e3514` |
| **Dusty Blue** | Protocol boundary, remote transport, external plane | `rgba(46,90,168,0.07)` | `rgba(46,90,168,0.38)` | `#24488a` |

**Hard color rules in Mode B:**
- Never exceed **4 hue families** (including Neutral Slate).
- Every active hue **must appear in the top visual-encoding legend** with its exact meaning.
- Gradients (`linearGradient`) are allowed **only** inside dedicated 2D capability ribbons or intensity heatbars, never on ordinary box backgrounds.

---

## 3. Typography Scale (Latin + CJK Panoramic Support)

Inherits `diagram-design`'s 3-family contrast (Serif title + Sans UI + Mono technical tokens), with micro-copy sizes tuned for high-density engineering panoramas and seamless Latin + CJK fallback:

```html
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&family=Noto+Serif:ital@0;1&display=swap" rel="stylesheet">
```

- **Serif stack (`--font-serif`)**: `'Instrument Serif', 'Noto Serif', 'Songti SC', 'Noto Serif SC', Georgia, serif`
- **Sans stack (`--font-sans`)**: `'Geist', 'PingFang SC', 'Noto Sans SC', 'Hiragino Sans GB', 'Microsoft YaHei', system-ui, sans-serif`
- **Mono stack (`--font-mono`)**: `'Geist Mono', ui-monospace, 'SFMono-Regular', Menlo, monospace` *(never JetBrains Mono)*

| Role | Family | Size | Weight | Usage |
|---|---|---|---|---|
| Page H1 | Serif | `24–28px` | `400` | Panoramic diagram title |
| Subtitle / Thesis | Sans | `12–13.5px` | `400` | One-line core architectural takeaway |
| Band Header | Sans / Mono | `11–12px` / `9.5px` | `600` | Macro horizontal band title + index badge (`01`, `02`) |
| Module Title | Sans | `13px` | `600` | Core module / subsystem card heading |
| Sub-block Title | Sans | `10.5–11.5px` | `600` | Internal visual primitive header inside a module card |
| Short Tag / Role | Sans | `9.5–10.5px` | `400` | Ultra-concise labels inside chips and pipelines |
| Technical Code / Field | Mono | `9–10px` | `400–600` | Exact class/method/symbol/API names (`router.mount()`, `Record.id`) |
| Micro Badge / Tag | Mono | `8.5–9px` | `600` | Compact uppercase badges (`CORE`, `EXT`, `FSM`, `STORE`) |

**Note on offline / system fonts:** When offline output is requested, omit the Google Fonts `<link>` and verify with `--offline`; the stacks fall through cleanly to system serif, sans, CJK, and `ui-monospace` faces.
