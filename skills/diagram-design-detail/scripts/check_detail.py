#!/usr/bin/env python3
"""Unified verifier for diagram-design-detail HTML files.

Checks:
1. Single-file self-contained safety (no local external scripts/images; --offline forbids Google Fonts).
2. Editorial hygiene (no JetBrains Mono, no box-shadow halos, @media print present).
3. Document completeness (non-empty <title>, <h1>, .canvas/.frame layout container).
4. Accessible SVG contract on embedded non-decorative <svg> elements.
5. Visual-first prose-density soft lint (WARN by default, silenced by --allow-prose):
   flags long bullet sentences or boxed paragraphs inside architecture cards.
6. Automatic cascade to sibling ../diagram-design/scripts/self_check.py and
   verify_geometry.py (unless --skip-upstream) for deep SVG geometry verification.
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

# Classes exempt from in-card prose warnings (page/band chrome, captions)
PROSE_EXEMPT_CLASSES = {
    "eyebrow",
    "thesis",
    "band-sub",
    "caption",
    "footnote",
    "qualitative-note",
}

VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


def effective_text_len(text: str) -> float:
    """Estimate visual reading weight: CJK/fullwidth=1.0, ASCII non-space char=0.5."""
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return 0.0
    total = 0.0
    for ch in cleaned:
        if ch.isspace():
            continue
        if ord(ch) > 127:
            total += 1.0
        else:
            total += 0.5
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
        self.has_canvas = False
        self.svg_stack: list[dict] = []
        self.svgs: list[dict] = []
        self._capture_svg_text: tuple[dict, str] | None = None

        # Tag-accurate card nesting stack for prose-density linting
        self._card_depth = 0
        self._tag_is_card_stack: list[tuple[str, bool]] = []
        self._ul_stack: list[dict] = []
        self._capture_prose: dict | None = None
        self.prose_blocks: list[dict] = []
        self.prose_uls: list[dict] = []

    def _is_card_class(self, cls_set: set[str]) -> bool:
        return bool(cls_set & {"module-card", "sub-block", "ext-card", "card"})

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        cls_set = set(attr_map.get("class", "").split())

        if "id" in attr_map and attr_map["id"]:
            ident = attr_map["id"]
            if ident in self.ids:
                self.duplicate_ids.append((ident, self.ids[ident], line))
            else:
                self.ids[ident] = line

        is_card = self._is_card_class(cls_set)
        if tag not in VOID_TAGS:
            self._tag_is_card_stack.append((tag, is_card))
            if is_card:
                self._card_depth += 1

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
        elif tag in ("main", "div"):
            if "canvas" in cls_set or "frame" in cls_set:
                self.has_canvas = True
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
            }
            self.svg_stack.append(svg_info)
            self.svgs.append(svg_info)
        elif self.svg_stack:
            if tag not in ("tspan",):
                cur = self.svg_stack[-1]
                if not cur.get("_depth", 0):
                    cur["children"].append(tag)
                cur["_depth"] = cur.get("_depth", 0) + 1

        if not self.svg_stack and self._card_depth > 0:
            if tag in ("ul", "ol"):
                self._ul_stack.append({"line": line, "items": []})
            elif tag == "li":
                self._capture_prose = {
                    "tag": "li",
                    "line": line,
                    "classes": cls_set,
                    "text": "",
                }
            elif tag == "p" and not (cls_set & PROSE_EXEMPT_CLASSES):
                self._capture_prose = {
                    "tag": "p",
                    "line": line,
                    "classes": cls_set,
                    "text": "",
                }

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

        if self._capture_prose and self._capture_prose["tag"] == tag:
            item = self._capture_prose
            self._capture_prose = None
            item["text"] = re.sub(r"\s+", " ", item["text"]).strip()
            item["weight"] = effective_text_len(item["text"])
            self.prose_blocks.append(item)
            if tag == "li" and self._ul_stack:
                self._ul_stack[-1]["items"].append(item)
        elif tag in ("ul", "ol") and self._ul_stack:
            self.prose_uls.append(self._ul_stack.pop())

        for i in range(len(self._tag_is_card_stack) - 1, -1, -1):
            if self._tag_is_card_stack[i][0] == tag:
                _, was_card = self._tag_is_card_stack.pop(i)
                if was_card:
                    self._card_depth = max(0, self._card_depth - 1)
                break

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
        elif self._capture_prose is not None:
            self._capture_prose["text"] += data


def run_upstream_checks(path: Path, allow_curves: bool = False) -> tuple[list[str], list[str]]:
    """Cascade sibling ../diagram-design/scripts/self_check.py and verify_geometry.py."""
    errors: list[str] = []
    notes: list[str] = []
    skill_root = Path(__file__).resolve().parent.parent
    upstream_scripts = skill_root.parent / "diagram-design" / "scripts"
    if not upstream_scripts.is_dir():
        notes.append("sibling ../diagram-design/scripts not found; skipped upstream cascade")
        return errors, notes

    self_check = upstream_scripts / "self_check.py"
    if self_check.is_file():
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
    allow_prose: bool = False,
    allow_curves: bool = False,
    skip_upstream: bool = False,
) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    if not path.is_file():
        return [f"file not found: {path}"], warnings, notes

    text = path.read_text(encoding="utf-8")
    parser = DetailParser()
    parser.feed(text)

    if not parser.doc_title.strip():
        errors.append("missing or empty <title>")
    if not parser.h1_text.strip():
        errors.append("missing or empty <h1>")
    if not parser.has_canvas:
        errors.append("missing top-level .canvas or .frame layout container")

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

    for idx, svg in enumerate(parser.svgs, start=1):
        if svg["aria_hidden"]:
            continue
        line = svg["line"]
        if svg["role"] != "img":
            errors.append(f"svg #{idx} (line {line}): non-decorative <svg> must have role=\"img\" (or aria-hidden=\"true\" if decorative)")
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

    if not allow_prose:
        for ul in parser.prose_uls:
            items = ul["items"]
            if not items:
                continue
            avg_w = sum(i["weight"] for i in items) / len(items)
            max_w = max(i["weight"] for i in items)
            if len(items) >= 3 and avg_w > 16:
                warnings.append(
                    f"line {ul['line']}: prose bullet list ({len(items)} items, avg weight {avg_w:.0f}) — "
                    "prefer KV chip grid, schema row, micro-pipeline, or mini SVG (pass --allow-prose for annotated mode)"
                )
            elif max_w > 24:
                worst = max(items, key=lambda i: i["weight"])
                snippet = worst["text"][:28] + ("…" if len(worst["text"]) > 28 else "")
                warnings.append(
                    f"line {worst['line']}: long bullet <li> (weight {worst['weight']:.0f}: {snippet!r}) — "
                    "convert prose sentence into visual chips/pipeline or pass --allow-prose"
                )
        for blk in parser.prose_blocks:
            if blk["tag"] != "p":
                continue
            limit = 26 if "module-role" in blk["classes"] else 28
            if blk["weight"] > limit:
                snippet = blk["text"][:28] + ("…" if len(blk["text"]) > 28 else "")
                warnings.append(
                    f"line {blk['line']}: dense paragraph <p> inside card (weight {blk['weight']:.0f}: {snippet!r}) — "
                    "tighten to short tag/visual primitive or pass --allow-prose"
                )

    if not skip_upstream:
        up_errs, up_notes = run_upstream_checks(path, allow_curves=allow_curves)
        errors.extend(up_errs)
        notes.extend(up_notes)

    return errors, warnings, notes


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Validate diagram-design-detail HTML diagrams.")
    ap.add_argument("files", nargs="+", type=Path, help="HTML file(s) to check")
    ap.add_argument("--offline", action="store_true", help="Forbid external Google Fonts links")
    ap.add_argument("--allow-prose", action="store_true", help="Silence visual-first prose-density warnings (annotated mode)")
    ap.add_argument("--strict-prose", action="store_true", help="Treat prose-density warnings as errors")
    ap.add_argument("--allow-curves", action="store_true", help="Exempt smooth Bezier curves in Pattern 4 from upstream diagonal-line checks")
    ap.add_argument("--skip-upstream", action="store_true", help="Do not cascade sibling diagram-design self_check/verify_geometry scripts")
    args = ap.parse_args(argv)

    failed = False
    for path in args.files:
        errs, warns, notes = check_file(
            path,
            offline=args.offline,
            allow_prose=args.allow_prose,
            allow_curves=args.allow_curves,
            skip_upstream=args.skip_upstream,
        )
        if args.strict_prose and warns:
            errs.extend([f"[strict-prose] {w}" for w in warns])
            warns = []

        if errs:
            failed = True
            print(f"FAIL {path}:")
            for err in errs:
                print(f"  - ERROR: {err}")
            for w in warns:
                print(f"  - WARN: {w}")
        elif warns:
            print(f"OK (with {len(warns)} prose warning(s)) {path}:")
            for w in warns:
                print(f"  - WARN: {w}")
        else:
            print(f"OK {path}")
        for note in notes:
            print(f"  - NOTE: {note}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
