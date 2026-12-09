# External Keyed Detail Cards (Keeping Details Outside the Canvas)

In a large panoramic architecture diagram, **the `<svg>` canvas must stay clean and relationship-first**. When essential architectural notes, invariants, or design decisions must accompany the diagram, place them **outside the `<svg>`** as standalone reference cards linked back to exact diagram locations via **matching numbered badges (`①` `②` `③`), icons, or color keys**.

---

## 1. Two Supported Placements

Choose based on viewport width and card count:

1. **Bottom Card Strip *(default, works on every screen and landscape PDF)***:
   - Place `.keyed-cards` directly beneath `.diagram-container`.
   - Use 2–4 varied-width columns (`grid-template-columns: 1.12fr 1fr 0.95fr` for 3 cards; `repeat(2, 1fr)` for 4 cards; never cramped 5-column micro-strips — wrap cleanly into 2 rows if 5 cards).
2. **Right-Side Margin Rail *(optional for tall/narrow canvases on ≥1280px viewports)***:
   - Wrap `.diagram-container` and `.keyed-cards.rail` in `.panorama-split { display: grid; grid-template-columns: minmax(0, 1fr) 300px; gap: 20px; align-items: start; }`.
   - Stack cleanly below the `<svg>` under `@media (max-width: 1180px)`.

---

## 2. Visual Cross-Reference Keys (SVG Anchor ↔ External Card)

Every external detail card MUST visually map to a concrete node, zone, or path in the `<svg>` using a shared **key color + numbered badge (or icon)**:

| Key Variant | Fill / Stroke | When to Use |
|---|---|---|
| **`accent` (`#bf4520`)** | Coral badge (`#bf4520` fill, `#ffffff` numeral) | Primary focal node or main architectural decision (max 2) |
| **`link` (`#2e5aa8`)** | Link-blue badge (`#2e5aa8` fill, `#ffffff` numeral) | Async bus, external integration boundary, or protocol gateway |
| **`ink` (`#2d3142`)** | Ink charcoal badge (`#2d3142` fill, `#ffffff` numeral) | Core domain invariant, storage guarantee, or secondary hotspot |
| **`muted` (`#4f5d75`)** | Slate badge (`#4f5d75` fill, `#ffffff` numeral) | Supporting boundary or operational constraint |

### Exact SVG Anchor Markup (perched cleanly on top-right corner of a node or zone)

```svg
<!-- Placed AFTER the node box, centered on top-right corner (X+W, Y) with a thin paper halo -->
<g data-callout-anchor="1">
  <circle cx="448" cy="212" r="11" fill="#f5f5f5"/>
  <circle cx="448" cy="212" r="9" fill="#bf4520"/>
  <text x="448" y="215.5" fill="#ffffff" font-size="9.5" font-weight="600"
        font-family="'Geist Mono', monospace" text-anchor="middle">1</text>
</g>
```

> **Note:** You can also pair or substitute the numeral with a crisp 12×12 icon from `../diagram-design/references/primitive-icons.md` using the exact same color token so the eye connects anchor ↔ card instantaneously.

### Exact External Card Markup (outside `.diagram-container`)

```html
<section class="keyed-cards" aria-label="Architecture notes">
  <article class="detail-card" data-callout-key="1">
    <div class="detail-card-head">
      <span class="key-badge accent">1</span>
      <h3>API Gateway · Unified Ingress</h3>
    </div>
    <p>Terminates TLS, validates JWT claims via Auth Service, and routes traffic to domain services over internal gRPC.</p>
  </article>
</section>
```

---

## 3. Discipline Rules

1. **Strict 1-to-1 sync:** Every `data-callout-key="k"` card outside the `<svg>` must match a `data-callout-anchor="k"` marker inside the `<svg>`. `scripts/check_detail.py` verifies this automatically.
2. **2–5 cards maximum:** If you need 10 cards, the architecture has too many concerns on one page — split into a separate drill-down or sequence diagram.
3. **Concise external prose:** Each card holds 1 short title + 1–2 crisp sentences (or 2–3 brief dash items). No shadows (`box-shadow: none`), white `#ffffff` card surface, `1px solid var(--color-rule)` hairline border, `border-radius: 6px`.
4. **Never duplicate card prose inside the SVG:** The whole point of external keyed cards is letting the `<svg>` stay 100% crisp, airy, and readable in 5 seconds.
