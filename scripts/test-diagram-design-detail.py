#!/usr/bin/env python3
"""Self-test suite for the additive skills/diagram-design-detail companion skill (v2.1)."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DETAIL_DIR = ROOT / "skills" / "diagram-design-detail"
CHECK_DETAIL = DETAIL_DIR / "scripts" / "check_detail.py"
RENDER_BAND = DETAIL_DIR / "scripts" / "render_capability_band.py"
LAYERED_TEMPLATE = DETAIL_DIR / "assets" / "template-layered-panorama.html"
TOPOLOGY_TEMPLATE = DETAIL_DIR / "assets" / "template-service-topology.html"
SEQ_TEMPLATE = DETAIL_DIR / "assets" / "template-sequence-detail.html"
UPSTREAM_VERIFY_GEO = ROOT / "skills" / "diagram-design" / "scripts" / "verify_geometry.py"


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


def test_shipped_templates_strict() -> None:
    for tpl in (LAYERED_TEMPLATE, TOPOLOGY_TEMPLATE, SEQ_TEMPLATE):
        res = run([sys.executable, str(CHECK_DETAIL), "--strict", str(tpl)])
        assert res.returncode == 0, f"{tpl.name} failed check_detail --strict:\n{res.stdout}\n{res.stderr}"
        assert "OK " in res.stdout


def test_layered_panorama_bare_leaf_and_footnote_sync() -> None:
    with tempfile.TemporaryDirectory(prefix="test-layered-") as tmp:
        # 1. Verbose prose stuffed into a leaf tile must trigger a warning (and fail --strict)
        verbose = LAYERED_TEMPLATE.read_text(encoding="utf-8").replace(
            '<div class="leaf-tile ctrl">Rate Limiting</div>',
            '<div class="leaf-tile ctrl">Rate Limiting enforces token bucket quotas across all tenant ingress routes with sliding window burst control</div>',
            1,
        )
        p_verbose = Path(tmp) / "verbose_leaf.html"
        p_verbose.write_text(verbose, encoding="utf-8")
        res_strict = run([sys.executable, str(CHECK_DETAIL), "--strict", "--skip-upstream", str(p_verbose)])
        assert res_strict.returncode != 0, "expected verbose leaf tile to fail --strict"
        assert "verbose .leaf-tile" in res_strict.stdout

        # 2. Broken superscript footnote key must fail
        broken_fn = LAYERED_TEMPLATE.read_text(encoding="utf-8").replace('data-callout-key="4"', 'data-callout-key="99"')
        p_fn = Path(tmp) / "broken_fn.html"
        p_fn.write_text(broken_fn, encoding="utf-8")
        res_fn = run([sys.executable, str(CHECK_DETAIL), "--skip-upstream", str(p_fn)])
        assert res_fn.returncode != 0, "expected mismatched footnote anchor to fail"
        assert "no matching external" in res_fn.stdout


def test_topology_callout_anchor_sync_check() -> None:
    broken = TOPOLOGY_TEMPLATE.read_text(encoding="utf-8").replace('data-callout-key="3"', 'data-callout-key="99"')
    with tempfile.TemporaryDirectory(prefix="test-detail-sync-") as tmp:
        p = Path(tmp) / "broken_sync.html"
        p.write_text(broken, encoding="utf-8")
        res = run([sys.executable, str(CHECK_DETAIL), "--skip-upstream", str(p)])
        assert res.returncode != 0, "expected anchor/card mismatch to fail"
        assert "no matching external" in res.stdout and "no matching data-callout-anchor" in res.stdout


def test_rejects_html_only_box_soup() -> None:
    box_soup = (
        "<!DOCTYPE html><html><head><title>Bad</title>"
        "<style>@media print { body { margin: 0; } }</style></head>"
        "<body><h1>Bad Wall</h1><div class='kernel-grid'><div class='module-card'><div class='sub-block'>x</div></div></div></body></html>"
    )
    with tempfile.TemporaryDirectory(prefix="test-detail-soup-") as tmp:
        p = Path(tmp) / "soup.html"
        p.write_text(box_soup, encoding="utf-8")
        res = run([sys.executable, str(CHECK_DETAIL), "--skip-upstream", str(p)])
        assert res.returncode != 0, "expected HTML-only box-soup without primary SVG to fail"
        assert "missing primary <svg" in res.stdout
        assert "nested HTML dashboard pattern" in res.stdout


def test_parametric_capability_band() -> None:
    with tempfile.TemporaryDirectory(prefix="test-band-") as tmp:
        svg_path = Path(tmp) / "demo.svg"
        res = run([sys.executable, str(RENDER_BAND), "--demo", "-o", str(svg_path)])
        assert res.returncode == 0, f"render_capability_band --demo failed:\n{res.stderr}"
        content = svg_path.read_text(encoding="utf-8")
        assert 'role="img"' in content and "<title " in content and "<desc " in content

        geo = run([sys.executable, str(UPSTREAM_VERIFY_GEO), str(svg_path)])
        assert geo.returncode == 0, f"demo SVG failed upstream verify_geometry:\n{geo.stdout}\n{geo.stderr}"


def test_hermes_install_scan() -> None:
    scanner_path = ROOT / "scripts" / "test-install-scan.py"
    spec = importlib.util.spec_from_file_location("test_install_scan", scanner_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    scanned, matches = mod.scan(DETAIL_DIR)
    assert scanned > 0, "no scannable files found in skills/diagram-design-detail"
    for rule_name, hits in matches.items():
        assert not hits, f"Hermes scanner rule {rule_name} matched:\n" + "\n".join(hits)


def main() -> int:
    test_shipped_templates_strict()
    print("OK: all 3 templates (layered-panorama, service-topology, sequence) pass check_detail --strict")
    test_layered_panorama_bare_leaf_and_footnote_sync()
    print("OK: layered-panorama bare-leaf brevity and superscript footnote sync verified")
    test_topology_callout_anchor_sync_check()
    print("OK: service-topology external keyed callout anchor 1-to-1 sync check verified")
    test_rejects_html_only_box_soup()
    print("OK: HTML-only nested box-soup dashboard is rejected")
    test_parametric_capability_band()
    print("OK: render_capability_band.py --demo produces accessible SVG with 0 upstream geometry findings")
    test_hermes_install_scan()
    print("OK: skills/diagram-design-detail passes Hermes install-scan rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
