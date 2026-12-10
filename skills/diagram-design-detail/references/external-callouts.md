# External Keyed Notes (Cards & Superscript Footnotes)

In large panoramas and service topologies, **the diagram body must stay clean, bare, and immediately scannable**. Place necessary explanations, caveats, and invariants **strictly outside** the diagram body and link them back to exact positions via one of two visual keying patterns.

---

## Pattern A: External Keyed Detail Cards (`① ② ③` — Best for Service Topologies)

Use when explaining **2–5 major architectural hotspots** (e.g., an ingress gateway, a transactional core, or an async decoupling boundary) on a pure `<svg>` Service Topology.

- **Placement:** Directly below `.diagram-container` in a varied-width grid (`grid-template-columns: 1.08fr 1fr 0.96fr`), OR in a right-side margin rail (`minmax(0, 1fr) 300px`) on wide viewports.
- **Visual link:** Matching colored numbered circle badge (`accent` `#bf4520`, `ink` `#2d3142`, `link` `#2e5aa8`, `muted` `#4f5d75`) — or matching Tabler/Simple icon — on the exact SVG node/zone (`data-callout-anchor="1"`) and on its paired external `.detail-card` (`data-callout-key="1"`).

```svg
<!-- Inside <svg> after the node box -->
<g data-callout-anchor="1">
  <circle cx="444" cy="216" r="11" fill="#f5f5f5"/>
  <circle cx="444" cy="216" r="9" fill="#bf4520"/>
  <text x="444" y="219.5" fill="#ffffff" font-size="9.5" font-weight="600"
        font-family="'Geist Mono', monospace" text-anchor="middle">1</text>
</g>
```

```html
<!-- Outside .diagram-container -->
<article class="detail-card" data-callout-key="1">
  <div class="detail-card-head">
    <span class="key-badge accent">1</span>
    <h3>API Gateway · Unified Ingress</h3>
  </div>
  <ul>
    <li>Single TLS termination, rate-limiting, and JWT verification boundary</li>
  </ul>
</article>
```

---

## Pattern B: Superscript Footnotes (`¹ ² ³` — Best for Layered Panoramas)

Use on **Layered Panoramas / Capability Blueprints** with 20–70 bare leaf tiles where even a 20px circle badge would compete with compact capability tiles.

- **Visual link:** A tiny monospace superscript (`<sup class="fn-ref" data-callout-anchor="1">1</sup>`) attached to the exact leaf tile or sub-group title, paired 1-to-1 with a compact external legend + numbered footnote strip (`<div class="fn-item" data-callout-key="1">`) cleanly below the bottom layer.

```html
<!-- Inside a bare leaf tile -->
<div class="leaf-tile obs">Feature Flags<sup class="fn-ref" data-callout-anchor="1">1</sup></div>

<!-- Inside the external footer bar -->
<div class="fn-item" data-callout-key="1">
  <span class="fn-num">1</span>
  <span>Feature Flags support per-tenant percentage rollout without redeployment.</span>
</div>
```

---

## Discipline Rules (Both Patterns)

1. **Strict 1-to-1 sync:** Every `data-callout-anchor="k"` inside the diagram must have a matching `data-callout-key="k"` outside (and vice versa). `scripts/check_detail.py` enforces this automatically.
2. **Bounded count:** Keep external keyed cards to **2–5** and superscript footnotes to **1–6**. If you need 15 footnotes, extract a separate drill-down or sequence diagram.
3. **Zero shadows, hairline borders:** External containers use `#ffffff` surface, `1px solid var(--color-rule)`, `border-radius: 6px`, `box-shadow: none`.
4. **Never duplicate external notes inside the diagram body.**
