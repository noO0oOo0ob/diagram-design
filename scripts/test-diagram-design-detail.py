#!/usr/bin/env python3
"""Self-test suite for the additive skills/diagram-design-detail companion skill."""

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
TEMPLATE = DETAIL_DIR / "assets" / "template-panorama.html"
UPSTREAM_VERIFY_GEO = ROOT / "skills" / "diagram-design" / "scripts" / "verify_geometry.py"


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)


def test_template_strict() -> None:
    res = run([sys.executable, str(CHECK_DETAIL), "--strict-prose", str(TEMPLATE)])
    assert res.returncode == 0, f"template failed --strict-prose:\n{res.stdout}\n{res.stderr}"
    assert "OK " in res.stdout


def test_prose_lint_modes() -> None:
    prose_html = TEMPLATE.read_text(encoding="utf-8").replace(
        '<div class="kv-grid">',
        '<ul class="sub-list">'
        "<li>This is a long explanatory prose bullet sentence describing an internal subsystem mechanism in full sentences instead of visual chips.</li>"
        "<li>Another multi-clause narrative bullet explaining synchronous validation, fallback routing, and retry scheduling inside the card.</li>"
        "<li>A third lengthy bullet paragraph that turns an architecture card into a boxed Markdown cheatsheet rather than a visual blueprint.</li>"
        '</ul><div class="kv-grid">',
        1,
    )
    with tempfile.TemporaryDirectory(prefix="test-detail-") as tmp:
        p = Path(tmp) / "prose.html"
        p.write_text(prose_html, encoding="utf-8")

        # Default mode: soft WARN (exit 0)
        res_warn = run([sys.executable, str(CHECK_DETAIL), str(p)])
        assert res_warn.returncode == 0, f"default prose lint should warn, not fail:\n{res_warn.stdout}"
        assert "WARN:" in res_warn.stdout, f"expected prose WARN:\n{res_warn.stdout}"

        # Strict mode: fails on prose wall
        res_strict = run([sys.executable, str(CHECK_DETAIL), "--strict-prose", str(p)])
        assert res_strict.returncode != 0, "expected --strict-prose to fail on prose wall"

        # Escape hatch: --allow-prose silences warning
        res_allow = run([sys.executable, str(CHECK_DETAIL), "--allow-prose", str(p)])
        assert res_allow.returncode == 0, f"--allow-prose failed:\n{res_allow.stdout}"
        assert "WARN:" not in res_allow.stdout, f"--allow-prose should silence warnings:\n{res_allow.stdout}"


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
    test_template_strict()
    print("OK: template-panorama.html passes check_detail --strict-prose + upstream self_check/verify_geometry")
    test_prose_lint_modes()
    print("OK: prose-density lint warns by default, fails with --strict-prose, silences with --allow-prose")
    test_parametric_capability_band()
    print("OK: render_capability_band.py --demo produces accessible SVG with 0 upstream geometry findings")
    test_hermes_install_scan()
    print("OK: skills/diagram-design-detail passes Hermes install-scan rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
