#!/usr/bin/env python3
"""Parametric SVG generator for Pattern 4 (2D Capability Matrix / Smooth Bezier Ribbons).

Separates declarative capability specs (grouped columns, Y-axis tiers L1-L4, ribbon spans/thickness)
from Bezier curve math so agents never hand-calculate dozens of SVG control points.

Usage:
  python3 render_capability_band.py spec.json -o band.svg
  python3 render_capability_band.py --demo -o /tmp/demo_band.svg
"""

from __future__ import annotations

import argparse
import json
import sys
from html import escape
from pathlib import Path


DEMO_SPEC = {
    "id_prefix": "demo-api-cap",
    "title": "API Protocol Capabilities Across System Layers",
    "desc": "Compares REST, GraphQL, and gRPC relative coverage across capability dimensions and system layers L1-L4.",
    "width": 1240,
    "height": 420,
    "y_axis": {
        "bottom_label": "Internal · Low-level",
        "top_label": "Edge · Client-facing",
        "tiers": [
            {"id": "L1", "label": "RPC / Binary", "sub": "Contracts · Codegen"},
            {"id": "L2", "label": "Service Mesh", "sub": "East-West Traffic"},
            {"id": "L3", "label": "Public API", "sub": "Resources · Caching"},
            {"id": "L4", "label": "App Federation", "sub": "Multi-client UI"},
        ],
    },
    "column_groups": [
        {
            "title": "Transport & Schema",
            "accent": "#4f5d75",
            "columns": [
                {"title": "Type Safety", "sub": "Schema · Codegen"},
                {"title": "Streaming", "sub": "Bi-di · Push"},
                {"title": "HTTP Caching", "sub": "CDN · ETag"},
                {"title": "Browser Native", "sub": "Zero Proxy"},
            ],
        },
        {
            "title": "Composition",
            "accent": "#2d6a4f",
            "columns": [{"title": "Query Shaping", "sub": "Field Selection"}],
        },
        {
            "title": "Operations",
            "accent": "#c05621",
            "columns": [
                {"title": "Throughput", "sub": "Payload · Latency"},
                {"title": "Ecosystem", "sub": "Tooling · Debug"},
            ],
        },
    ],
    "ribbons": [
        {
            "name": "gRPC",
            "label": "gRPC · High-throughput internal mesh",
            "label_col": 1.2,
            "style": "band",
            "fill": "#4f5d75",
            "stroke": "#4f5d75",
            "opacity": 0.18,
            "points": [[0.3, 1.5], [0.4, 1.8], [0.5, 1.0], [0.4, 0.8], [0.6, 1.2], [0.4, 1.8], [0.6, 1.4]],
        },
        {
            "name": "REST",
            "label": "REST / HTTP · Universal public backbone",
            "label_col": 3.0,
            "style": "band",
            "fill": "#2d6a4f",
            "stroke": "#2d6a4f",
            "opacity": 0.22,
            "points": [[1.7, 2.5], [1.6, 2.3], [1.9, 3.2], [2.1, 3.3], [1.8, 2.5], [1.7, 2.6], [2.0, 3.2]],
        },
        {
            "name": "GraphQL",
            "label": "GraphQL · Flexible client federation",
            "label_col": 4.3,
            "style": "band",
            "fill": "#c05621",
            "stroke": "#c05621",
            "opacity": 0.24,
            "points": [[2.6, 3.4], [2.5, 3.2], [2.7, 3.3], [2.8, 3.6], [2.7, 3.9], [2.5, 3.2], [2.7, 3.5]],
        },
    ],
    "footnote": "Horizontal axis: capability dimensions; ribbon thickness is a qualitative illustration, not benchmark data",
}


def smooth_curve_path(pts: list[tuple[float, float]], move: bool = True) -> str:
    """Convert (x, y) polyline into smooth horizontal-tangent cubic Bezier segments."""
    if not pts:
        return ""
    parts = [f"M {pts[0][0]:.1f},{pts[0][1]:.1f}"] if move else [f"L {pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        dx = (x1 - x0) * 0.42
        parts.append(f"C {x0 + dx:.1f},{y0:.1f} {x1 - dx:.1f},{y1:.1f} {x1:.1f},{y1:.1f}")
    return " ".join(parts)


def render_svg(spec: dict) -> str:
    prefix = escape(spec.get("id_prefix", "cap-band"))
    title = escape(spec.get("title", "Capability Matrix"))
    desc = escape(spec.get("desc", "Parametric 2D capability band matrix."))
    width = int(spec.get("width", 1240))
    height = int(spec.get("height", 420))

    y_axis = spec["y_axis"]
    tiers = y_axis["tiers"]
    n_tiers = len(tiers)

    groups = spec["column_groups"]
    all_cols = [c for g in groups for c in g["columns"]]
    n_cols = len(all_cols)

    pad_l = 164.0
    pad_r = 26.0
    pad_t = 76.0
    pad_b = 34.0
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b
    col_w = plot_w / n_cols
    tier_h = plot_h / n_tiers

    def col_x(idx: float) -> float:
        return pad_l + (idx + 0.5) * col_w

    def tier_y(val: float) -> float:
        clamped = max(0.0, min(float(n_tiers), float(val)))
        return pad_t + plot_h - (clamped / n_tiers) * plot_h

    lines: list[str] = [
        f'<svg viewBox="0 0 {width} {height}" width="100%" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-labelledby="{prefix}-title {prefix}-desc">',
        f'  <title id="{prefix}-title">{title}</title>',
        f'  <desc id="{prefix}-desc">{desc}</desc>',
        "  <defs>",
        f'    <marker id="{prefix}-axis-arr" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto">',
        '      <polygon points="0 6, 3 0, 6 6" fill="#4f5d75"/>',
        "    </marker>",
    ]

    for ridx, r in enumerate(spec.get("ribbons", [])):
        fill = escape(r.get("fill", "#4f5d75"))
        op = float(r.get("opacity", 0.22))
        lines.extend(
            [
                f'    <linearGradient id="{prefix}-grad-{ridx}" x1="0%" y1="0%" x2="100%" y2="0%">',
                f'      <stop offset="0%" stop-color="{fill}" stop-opacity="{op * 0.85:.2f}"/>',
                f'      <stop offset="50%" stop-color="{fill}" stop-opacity="{min(0.45, op * 1.15):.2f}"/>',
                f'      <stop offset="100%" stop-color="{fill}" stop-opacity="{op:.2f}"/>',
                "    </linearGradient>",
            ]
        )
    lines.append("  </defs>")

    lines.append(
        f'  <rect x="{pad_l:.1f}" y="{pad_t:.1f}" width="{plot_w:.1f}" height="{plot_h:.1f}" '
        'rx="6" fill="#ffffff" stroke="rgba(45,49,66,0.14)" stroke-width="1"/>'
    )
    for tidx, tier in enumerate(tiers):
        y_top = tier_y(tidx + 1)
        if tidx % 2 == 1:
            lines.append(
                f'  <rect x="{pad_l + 1:.1f}" y="{y_top:.1f}" width="{plot_w - 2:.1f}" height="{tier_h:.1f}" '
                'fill="rgba(45,49,66,0.025)"/>'
            )
        if tidx > 0:
            lines.append(
                f'  <line x1="{pad_l:.1f}" y1="{tier_y(tidx):.1f}" x2="{pad_l + plot_w:.1f}" y2="{tier_y(tidx):.1f}" '
                'stroke="rgba(45,49,66,0.10)" stroke-dasharray="4,4"/>'
            )
        yc = y_top + tier_h / 2.0
        lines.append(
            f'  <text x="{pad_l - 16:.1f}" y="{yc - 5:.1f}" text-anchor="end" font-size="11" font-weight="600" '
            f'fill="#2d3142" font-family="Geist, PingFang SC, sans-serif">{escape(tier["id"])} {escape(tier["label"])}</text>'
        )
        if tier.get("sub"):
            lines.append(
                f'  <text x="{pad_l - 16:.1f}" y="{yc + 10:.1f}" text-anchor="end" font-size="9.5" '
                f'fill="#5a6580" font-family="Geist, PingFang SC, sans-serif">{escape(tier["sub"])}</text>'
            )

    ax_x = 22.0
    lines.append(
        f'  <line x1="{ax_x:.1f}" y1="{pad_t + plot_h - 6:.1f}" x2="{ax_x:.1f}" y2="{pad_t + 8:.1f}" '
        f'stroke="#4f5d75" stroke-width="1.2" marker-end="url(#{prefix}-axis-arr)"/>'
    )
    lines.append(
        f'  <text x="{ax_x:.1f}" y="{pad_t - 6:.1f}" text-anchor="start" font-size="9.5" font-weight="600" '
        f'fill="#4f5d75" font-family="Geist, PingFang SC, sans-serif">{escape(y_axis.get("top_label", ""))}</text>'
    )
    lines.append(
        f'  <text x="{ax_x:.1f}" y="{pad_t + plot_h + 14:.1f}" text-anchor="start" font-size="9.5" '
        f'fill="#5a6580" font-family="Geist, PingFang SC, sans-serif">{escape(y_axis.get("bottom_label", ""))}</text>'
    )

    cursor = 0
    for g in groups:
        cnt = len(g["columns"])
        gx = pad_l + cursor * col_w + 3
        gw = cnt * col_w - 6
        accent = escape(g.get("accent", "#4f5d75"))
        lines.append(
            f'  <rect x="{gx:.1f}" y="8" width="{gw:.1f}" height="24" rx="12" '
            f'fill="#f5f5f5" stroke="{accent}" stroke-opacity="0.45" stroke-width="1"/>'
        )
        lines.append(
            f'  <text x="{gx + gw / 2:.1f}" y="23.5" text-anchor="middle" font-size="11" font-weight="600" '
            f'fill="{accent}" font-family="Geist, PingFang SC, sans-serif">{escape(g["title"])}</text>'
        )
        for c_offset, col in enumerate(g["columns"]):
            ci = cursor + c_offset
            cx = col_x(ci)
            if ci > 0:
                vx = pad_l + ci * col_w
                lines.append(
                    f'  <line x1="{vx:.1f}" y1="{pad_t:.1f}" x2="{vx:.1f}" y2="{pad_t + plot_h:.1f}" '
                    'stroke="rgba(45,49,66,0.08)" stroke-dasharray="3,4"/>'
                )
            lines.append(
                f'  <text x="{cx:.1f}" y="51" text-anchor="middle" font-size="11" font-weight="600" '
                f'fill="#2d3142" font-family="Geist, PingFang SC, sans-serif">{escape(col["title"])}</text>'
            )
            if col.get("sub"):
                lines.append(
                    f'  <text x="{cx:.1f}" y="65" text-anchor="middle" font-size="9.5" '
                    f'fill="#5a6580" font-family="Geist, PingFang SC, sans-serif">{escape(col["sub"])}</text>'
                )
        cursor += cnt

    for ridx, r in enumerate(spec.get("ribbons", [])):
        pts_raw = r.get("points", [])
        stroke = escape(r.get("stroke", r.get("fill", "#4f5d75")))
        style = r.get("style", "band")
        if style == "dashed":
            mid_pts = [
                (col_x(i), tier_y((p[0] + p[1]) / 2.0 if isinstance(p, list) else float(p)))
                for i, p in enumerate(pts_raw)
                if p is not None
            ]
            d = smooth_curve_path(mid_pts, move=True)
            lines.append(
                f'  <path d="{d}" fill="none" stroke="{stroke}" stroke-width="2" stroke-dasharray="6,4"/>'
            )
        else:
            upper = [(col_x(i), tier_y(p[1])) for i, p in enumerate(pts_raw) if p is not None]
            lower = [(col_x(i), tier_y(p[0])) for i, p in enumerate(pts_raw) if p is not None]
            if len(upper) >= 2:
                d_top = smooth_curve_path(upper, move=True)
                d_bot = smooth_curve_path(list(reversed(lower)), move=False)
                lines.append(
                    f'  <path d="{d_top} {d_bot} Z" fill="url(#{prefix}-grad-{ridx})" '
                    f'stroke="{stroke}" stroke-opacity="0.72" stroke-width="1.3"/>'
                )

        if r.get("label"):
            lcol = float(r.get("label_col", len(pts_raw) / 2.0))
            ci = max(0, min(len(pts_raw) - 1, int(round(lcol))))
            p = pts_raw[ci]
            if p is not None:
                ymid = tier_y((p[0] + p[1]) / 2.0 if isinstance(p, list) else float(p))
                lx = col_x(lcol)
                lines.append(
                    f'  <text x="{lx:.1f}" y="{ymid + 4:.1f}" text-anchor="middle" font-size="11" font-weight="600" '
                    f'fill="#2d3142" font-family="Geist, PingFang SC, sans-serif">{escape(r["label"])}</text>'
                )

    if spec.get("footnote"):
        lines.append(
            f'  <text x="{pad_l + plot_w / 2:.1f}" y="{height - 10:.1f}" text-anchor="middle" font-size="10" '
            f'fill="#5a6580" font-family="Geist, PingFang SC, sans-serif">{escape(spec["footnote"])}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Generate parametric 2D capability band SVG for Pattern 4.")
    ap.add_argument("spec", nargs="?", type=Path, help="JSON spec file")
    ap.add_argument("--demo", action="store_true", help="Render built-in generic demo spec")
    ap.add_argument("-o", "--output", type=Path, default=None, help="Output .svg path (default: stdout)")
    args = ap.parse_args(argv)

    if args.demo:
        spec = DEMO_SPEC
    elif args.spec:
        spec = json.loads(args.spec.read_text(encoding="utf-8"))
    else:
        ap.error("provide a JSON spec file or --demo")

    svg = render_svg(spec)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(svg, encoding="utf-8")
        print(f"OK wrote {args.output} ({len(svg)} bytes)")
    else:
        sys.stdout.write(svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
