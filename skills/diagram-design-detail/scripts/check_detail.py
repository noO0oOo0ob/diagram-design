#!/usr/bin/env python3
"""Archetype-aware unified verifier for diagram-design-detail HTML files (v2.1).

Supports all four archetypes via data-diagram-kind (or --kind):
- layered-panorama : Macro horizontal layers, optional side pillar, bare .leaf-tile capability
                     matrix (enforces bare-leaf brevity), superscript/keyed footnote 1-to-1 sync.
- service-topology : Pure editorial <svg role="img"> with orthogonal connectors + external keyed cards.
- sequence         : Pure editorial <svg role="img"> extended sequence diagram.
- capability-matrix: Parametric 2D Bezier capability matrix (use with --allow-curves).

Also cascades sibling ../diagram-design/scripts/self_check.py and verify_geometry.py automatically.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path


ALLOWED_EXTERNAL_LINK_PREFIX = "https://fonts.googleapis.com/"
BANNED_FONTS = ("jetbrains mono",)
BOX_SOUP_CLASSES = {"module-card", "sub-block", "kernel-grid", "sub-list"}
DECORATIVE_TAG_CLASSES = {"tag-chip", "mode-pill", "band-tag", "band-badge"}


def effective_text_len(text: str) -> float:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return 0.0
    total = 0.0
    for ch in cleaned:
        if ch.isspace():
            continue
        total += 1.0 if ord(ch) > 127 else 0.5
    return total


class DetailParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_style = False
        self.in_title = False
        self.in_h1 = False
        self.style_blocks: list[tuple[int, str]] = []
        self.doc_title = ""
        self.h1_text = ""
        self.ids: dict[str, int] = {}
        self.duplicate_ids: list[tuple[str, int, int]] = []
        self.external_violations: list[tuple[int, str]] = []
        self.google_fonts_lines: list[int] = []
        self.svg_stack: list[dict] = []
        self.svgs: list[dict] = []
        self._capture_svg_text: tuple[dict, str] | None = None

        # Archetype & visual-hygiene tracking
        self.diagram_kind = ""
        self.callout_anchors: list[tuple[int, str]] = []
        self.external_keys: list[tuple[int, str]] = []
        self.box_soup_hits: list[tuple[int, str]] = []
        self.decorative_tag_count = 0

        # Layered-panorama specific tracking
        self.layer_band_count = 0
        self.leaf_tiles: list[dict] = []
        self._capture_leaf: dict | None = None
        self._in_sup_inside_leaf = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        cls_set = set(attr_map.get("class", "").split())

        if not self.diagram_kind and attr_map.get("data-diagram-kind"):
            self.diagram_kind = attr_map["data-diagram-kind"].strip().lower()

        if "id" in attr_map and attr_map["id"]:
            ident = attr_map["id"]
            if ident in self.ids:
                self.duplicate_ids.append((ident, self.ids[ident], line))
            else:
                self.ids[ident] = line

        anchor = attr_map.get("data-callout-anchor", "").strip()
        if anchor:
            self.callout_anchors.append((line, anchor))

        if self.svg_stack:
            cur = self.svg_stack[-1]
            if tag in ("line", "path") and attr_map.get("marker-end"):
                cur["edge_count"] += 1
            elif tag == "rect":
                cur["rect_count"] += 1
        else:
            key = attr_map.get("data-callout-key", "").strip()
            if key:
                self.external_keys.append((line, key))
            soup = cls_set & BOX_SOUP_CLASSES
            if soup:
                self.box_soup_hits.append((line, ", ".join(sorted(soup))))
            if cls_set & DECORATIVE_TAG_CLASSES:
                self.decorative_tag_count += 1
            if "layer-band" in cls_set:
                self.layer_band_count += 1
            if "leaf-tile" in cls_set:
                self._capture_leaf = {"tag": tag, "line": line, "text": ""}
            elif self._capture_leaf is not None and tag == "sup":
                self._in_sup_inside_leaf = True

        if tag == "style":
            self.in_style = True
            self.style_blocks.append((line, ""))
        elif tag == "title":
            if self.svg_stack:
                cur = self.svg_stack[-1]
                cur["children"].append("title")
                cur["title_id"] = attr_map.get("id", "")
                self._capture_svg_text = (cur, "title")
            else:
                self.in_title = True
        elif tag == "desc" and self.svg_stack:
            cur = self.svg_stack[-1]
            cur["children"].append("desc")
            cur["desc_id"] = attr_map.get("id", "")
            self._capture_svg_text = (cur, "desc")
        elif tag == "h1":
            self.in_h1 = True
        elif tag == "link":
            href = attr_map.get("href", "")
            if href.startswith(ALLOWED_EXTERNAL_LINK_PREFIX):
                self.google_fonts_lines.append(line)
            elif href and not href.startswith("#"):
                self.external_violations.append((line, f"disallowed external <link href={href!r}>"))
        elif tag in ("script", "img", "iframe"):
            src = attr_map.get("src", "")
            if src and not src.startswith("data:"):
                self.external_violations.append((line, f"disallowed external <{tag} src={src!r}>"))
        elif tag == "svg":
            svg_info = {
                "line": line,
                "aria_hidden": attr_map.get("aria-hidden", "").lower() == "true",
                "role": attr_map.get("role", ""),
                "aria_labelledby": attr_map.get("aria-labelledby", ""),
                "viewbox": attr_map.get("viewbox", ""),
                "children": [],
                "title": "",
                "desc": "",
                "title_id": "",
                "desc_id": "",
                "edge_count": 0,
                "rect_count": 0,
            }
            self.svg_stack.append(svg_info)
            self.svgs.append(svg_info)
        elif self.svg_stack:
            if tag not in ("tspan",):
                cur = self.svg_stack[-1]
                if not cur.get("_depth", 0):
                    cur["children"].append(tag)
                cur["_depth"] = cur.get("_depth", 0) + 1

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self.in_style = False
        elif tag == "title":
            if self._capture_svg_text and self._capture_svg_text[1] == "title":
                self._capture_svg_text = None
            else:
                self.in_title = False
        elif tag == "desc":
            if self._capture_svg_text and self._capture_svg_text[1] == "desc":
                self._capture_svg_text = None
        elif tag == "h1":
            self.in_h1 = False
        elif tag == "svg" and self.svg_stack:
            self.svg_stack.pop()
        elif self.svg_stack and tag not in ("tspan",):
            cur = self.svg_stack[-1]
            if cur.get("_depth", 0) > 0:
                cur["_depth"] -= 1

        if self._capture_leaf is not None:
            if tag == "sup" and self._in_sup_inside_leaf:
                self._in_sup_inside_leaf = False
            elif tag == self._capture_leaf["tag"]:
                leaf = self._capture_leaf
                self._capture_leaf = None
                leaf["text"] = re.sub(r"\s+", " ", leaf["text"]).strip()
                leaf["weight"] = effective_text_len(leaf["text"])
                self.leaf_tiles.append(leaf)

    def handle_data(self, data: str) -> None:
        if self.in_style and self.style_blocks:
            line, prev = self.style_blocks[-1]
            self.style_blocks[-1] = (line, prev + data)
        elif self.in_title:
            self.doc_title += data
        elif self.in_h1:
            self.h1_text += data
        elif self._capture_svg_text:
            svg_info, field = self._capture_svg_text
            svg_info[field] += data
        elif self._capture_leaf is not None and not self._in_sup_inside_leaf:
            self._capture_leaf["text"] += data


def run_upstream_checks(
    path: Path,
    allow_curves: bool = False,
    has_meaningful_svg: bool = True,
) -> tuple[list[str], list[str]]:
    """Cascade sibling ../diagram-design/scripts/self_check.py and verify_geometry.py."""
    errors: list[str] = []
    notes: list[str] = []
    skill_root = Path(__file__).resolve().parent.parent
    upstream_scripts = skill_root.parent / "diagram-design" / "scripts"
    if not upstream_scripts.is_dir():
        notes.append("sibling ../diagram-design/scripts not found; skipped upstream cascade")
        return errors, notes

    self_check = upstream_scripts / "self_check.py"
    if self_check.is_file() and has_meaningful_svg:
        res = subprocess.run(
            [sys.executable, str(self_check), str(path)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            out = (res.stdout + "\n" + res.stderr).strip()
            for line in out.splitlines():
                if line.strip():
                    errors.append(f"[upstream self_check] {line.strip()}")

    verify_geo = upstream_scripts / "verify_geometry.py"
    if verify_geo.is_file():
        res = subprocess.run(
            [sys.executable, str(verify_geo), str(path)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            out = (res.stdout + "\n" + res.stderr).strip()
            kept_findings: list[str] = []
            for line in out.splitlines():
                s = line.strip()
                if not s or s.startswith("Summary:"):
                    continue
                if allow_curves and any(k in s.lower() for k in ("diagonal", "orthogonal", "curved", "curve", "oblique")):
                    notes.append(f"[upstream verify_geometry exempted by --allow-curves] {s}")
                    continue
                kept_findings.append(s)
            for finding in kept_findings:
                errors.append(f"[upstream verify_geometry] {finding}")

    return errors, notes


def check_file(
    path: Path,
    offline: bool = False,
    allow_curves: bool = False,
    skip_upstream: bool = False,
    kind_override: str | None = None,
) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    if not path.is_file():
        return [f"file not found: {path}"], warnings, notes

    text = path.read_text(encoding="utf-8")
    parser = DetailParser()
    parser.feed(text)

    kind = (kind_override or parser.diagram_kind or "service-topology").lower()

    if not parser.doc_title.strip():
        errors.append("missing or empty <title>")
    if not parser.h1_text.strip():
        errors.append("missing or empty <h1>")

    for line, msg in parser.external_violations:
        errors.append(f"line {line}: {msg}")

    if offline and parser.google_fonts_lines:
        for line in parser.google_fonts_lines:
            errors.append(f"line {line}: --offline mode forbids external Google Fonts <link>")

    for ident, first, dup in parser.duplicate_ids:
        errors.append(f"duplicate id {ident!r} (lines {first} and {dup})")

    full_css = "\n".join(css for _, css in parser.style_blocks)
    css_lower = full_css.lower()

    for font in BANNED_FONTS:
        if font in css_lower:
            errors.append(f"banned font detected in CSS: {font!r} (use Geist Mono / ui-monospace)")

    for m in re.finditer(r"box-shadow\s*:\s*([^;}{]+)", css_lower):
        val = m.group(1).strip()
        if val not in ("none", "0", "0 0 0"):
            errors.append(f"editorial anti-pattern: box-shadow is disallowed ({val!r}); use hairline borders")

    if "@media print" not in css_lower:
        errors.append("missing @media print rule for clean landscape PDF/print output")

    meaningful_svgs = [s for s in parser.svgs if not s["aria_hidden"]]

    if kind == "layered-panorama":
        if parser.layer_band_count < 2:
            errors.append(
                f"layered-panorama expects >=2 .layer-band macro layers; found {parser.layer_band_count}"
            )
        if len(parser.leaf_tiles) < 6:
            warnings.append(
                f"layered-panorama has only {len(parser.leaf_tiles)} .leaf-tile items — verify it uses clean bare capability tiles"
            )
        for leaf in parser.leaf_tiles:
            if leaf["weight"] > 16:
                snippet = leaf["text"][:26] + ("…" if len(leaf["text"]) > 26 else "")
                warnings.append(
                    f"line {leaf['line']}: verbose .leaf-tile (weight {leaf['weight']:.0f}: {snippet!r}) — "
                    "keep leaf tiles to crisp capability names and move explanations to external footnotes"
                )
    else:
        if not meaningful_svgs:
            errors.append(
                f"{kind} diagram missing primary <svg role=\"img\"> canvas — render topology/sequence in editorial SVG, not an HTML card grid"
            )

    for idx, svg in enumerate(meaningful_svgs, start=1):
        line = svg["line"]
        if svg["role"] != "img":
            errors.append(f"svg #{idx} (line {line}): non-decorative <svg> must have role=\"img\"")
        if not svg["viewbox"].strip():
            errors.append(f"svg #{idx} (line {line}): missing viewBox attribute")
        if not svg["children"] or svg["children"][0] != "title":
            errors.append(f"svg #{idx} (line {line}): <title> must be the first child of <svg>")
        if not svg["title"].strip():
            errors.append(f"svg #{idx} (line {line}): missing or empty <title>")
        if not svg["desc"].strip():
            errors.append(f"svg #{idx} (line {line}): missing or empty <desc>")
        if svg["title_id"] in ("", "title") or svg["desc_id"] in ("", "desc"):
            errors.append(f"svg #{idx} (line {line}): <title>/<desc> IDs must be prefixed (never bare 'title'/'desc')")
        labelled = set(svg["aria_labelledby"].split())
        if svg["title_id"] and svg["title_id"] not in labelled:
            errors.append(f"svg #{idx} (line {line}): aria-labelledby missing title id {svg['title_id']!r}")
        if svg["desc_id"] and svg["desc_id"] not in labelled:
            errors.append(f"svg #{idx} (line {line}): aria-labelledby missing desc id {svg['desc_id']!r}")
        if kind != "layered-panorama" and not allow_curves and svg["rect_count"] >= 10 and svg["edge_count"] == 0:
            warnings.append(
                f"svg #{idx} (line {line}): diagram has {svg['rect_count']} rects but 0 arrow connectors — "
                "ensure module relationships are drawn with orthogonal arrows (or set data-diagram-kind=\"layered-panorama\" for a layer stack)"
            )

    # Anti-box-soup / anti-tag-spam checks
    if parser.box_soup_hits:
        first_line, cls_name = parser.box_soup_hits[0]
        warnings.append(
            f"line {first_line}: detected nested HTML dashboard pattern ({cls_name!r}, {len(parser.box_soup_hits)} occurrence(s)) — "
            "use either a clean layered-panorama blueprint or pure-SVG service-topology + external keyed cards"
        )
    if parser.decorative_tag_count > 6:
        warnings.append(
            f"detected {parser.decorative_tag_count} decorative HTML tags/badges — remove corner tags and band badges to keep the diagram scannable"
        )

    # 1-to-1 sync between anchors (SVG badges or superscripts) and external detail cards/footnotes
    anchor_keys = [k for _, k in parser.callout_anchors]
    card_keys = [k for _, k in parser.external_keys]
    if anchor_keys or card_keys:
        if len(set(card_keys)) != len(card_keys):
            errors.append(f"duplicate data-callout-key values on external notes: {card_keys}")
        if kind != "layered-panorama" and len(set(anchor_keys)) != len(anchor_keys):
            errors.append(f"duplicate data-callout-anchor keys inside <svg>: {anchor_keys}")
        missing_cards = sorted(set(anchor_keys) - set(card_keys))
        missing_anchors = sorted(set(card_keys) - set(anchor_keys))
        if missing_cards:
            errors.append(f"callout anchor(s) {missing_cards} have no matching external data-callout-key note")
        if missing_anchors:
            errors.append(f"external note(s) {missing_anchors} have no matching data-callout-anchor inside diagram")
        max_notes = 6 if kind == "layered-panorama" else 5
        if len(card_keys) > max_notes:
            warnings.append(
                f"{len(card_keys)} external notes exceed recommended cap of {max_notes} — split deep specs into a companion diagram"
            )

    if not skip_upstream:
        up_errs, up_notes = run_upstream_checks(
            path,
            allow_curves=allow_curves,
            has_meaningful_svg=bool(meaningful_svgs),
        )
        errors.extend(up_errs)
        notes.extend(up_notes)

    return errors, warnings, notes


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Validate diagram-design-detail HTML diagrams (v2.1).")
    ap.add_argument("files", nargs="+", type=Path, help="HTML file(s) to check")
    ap.add_argument("--kind", choices=["layered-panorama", "service-topology", "sequence", "flowchart", "capability-matrix"], default=None, help="Explicit diagram archetype override")
    ap.add_argument("--offline", action="store_true", help="Forbid external Google Fonts links")
    ap.add_argument("--strict", action="store_true", help="Treat clutter/brevity/connectivity warnings as errors")
    ap.add_argument("--allow-curves", action="store_true", help="Exempt smooth Bezier curves in Pattern 4 from upstream diagonal-line checks")
    ap.add_argument("--skip-upstream", action="store_true", help="Do not cascade sibling diagram-design self_check/verify_geometry scripts")
    args = ap.parse_args(argv)

    failed = False
    for path in args.files:
        errs, warns, notes = check_file(
            path,
            offline=args.offline,
            allow_curves=args.allow_curves,
            skip_upstream=args.skip_upstream,
            kind_override=args.kind,
        )
        if args.strict and warns:
            errs.extend([f"[strict] {w}" for w in warns])
            warns = []

        if errs:
            failed = True
            print(f"FAIL {path}:")
            for err in errs:
                print(f"  - ERROR: {err}")
            for w in warns:
                print(f"  - WARN: {w}")
        elif warns:
            print(f"OK (with {len(warns)} warning(s)) {path}:")
            for w in warns:
                print(f"  - WARN: {w}")
        else:
            print(f"OK {path}")
        for note in notes:
            print(f"  - NOTE: {note}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
