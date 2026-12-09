#!/usr/bin/env python3
"""Self-test suite for the additive skills/diagram-design-detail companion skill (v2.0)."""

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
ARCH_TEMPLATE = DETAIL_DIR / "assets" / "template-architecture-panorama.html"
SEQ_TEMPLATE = DETAIL_DIR / "assets" / "template-sequence-detail.html"
UPSTREAM_VERIFY_GEO = ROOT / "skills" / "diagram-design" / "scripts" / "verify_geometry.py"


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


def test_shipped_templates_strict() -> None:
    for tpl in (ARCH_TEMPLATE, SEQ_TEMPLATE):
        res = run([sys.executable, str(CHECK_DETAIL), "--strict", str(tpl)])
        assert res.returncode == 0, f"{tpl.name} failed check_detail --strict:\n{res.stdout}\n{res.stderr}"
        assert "OK " in res.stdout


def test_callout_anchor_sync_check() -> None:
    broken = ARCH_TEMPLATE.read_text(encoding="utf-8").replace('data-callout-key="3"', 'data-callout-key="99"')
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
    print("OK: template-architecture-panorama.html and template-sequence-detail.html pass check_detail --strict + upstream self_check/verify_geometry")
    test_callout_anchor_sync_check()
    print("OK: external keyed callout anchor 1-to-1 sync check rejects mismatches")
    test_rejects_html_only_box_soup()
    print("OK: HTML-only nested box-soup dashboard without primary SVG is rejected")
    test_parametric_capability_band()
    print("OK: render_capability_band.py --demo produces accessible SVG with 0 upstream geometry findings")
    test_hermes_install_scan()
    print("OK: skills/diagram-design-detail passes Hermes install-scan rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
