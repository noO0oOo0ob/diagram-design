#!/usr/bin/env python3
"""Zero-Playwright PNG exporter for diagram-design-detail HTML files using local Chrome/Chromium Headless.

Features:
- Pure Python stdlib (no Playwright, no Pillow required).
- Automatically measures exact rendered document height via a temporary wrapper + --dump-dom
  so tall panoramas are never clipped and never have excess empty bottom margins.
- Uses an isolated temporary --user-data-dir and --screen-info virtual display bounds so
  screenshots stay crisp and artifact-free on macOS, Linux, and Windows.
- Renders @2x Retina PNG by default (--scale 2).
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
]


def find_chrome(explicit: str | None = None) -> str:
    if explicit:
        if Path(explicit).is_file() or shutil.which(explicit):
            return explicit
        raise FileNotFoundError(f"Chrome binary not found: {explicit}")
    for cand in CHROME_CANDIDATES:
        if cand.startswith("/"):
            if Path(cand).is_file():
                return cand
        else:
            found = shutil.which(cand)
            if found:
                return found
    raise FileNotFoundError(
        "No local Chrome/Chromium executable found. Pass --chrome /path/to/chrome or open the HTML directly."
    )


def measure_height(chrome: str, html_path: Path, width: int, user_data_dir: Path, budget_ms: int) -> int:
    """Measure exact rendered scrollHeight via Chrome --dump-dom on a temporary instrumented copy."""
    raw = html_path.read_text(encoding="utf-8")
    base_tag = f'<base href="{html_path.parent.resolve().as_uri()}/">'
    probe_script = (
        "<script>"
        "function __measureDiagramHeight(){"
        "var h=Math.max(document.body?document.body.scrollHeight:0,document.documentElement.scrollHeight);"
        "var m=document.querySelector('meta[name=\"__diagram_h\"]');"
        "if(!m){m=document.createElement('meta');m.name='__diagram_h';document.head.appendChild(m);}"
        "m.content=String(Math.ceil(h));"
        "}"
        "window.addEventListener('load',__measureDiagramHeight);"
        "if(document.fonts&&document.fonts.ready){document.fonts.ready.then(__measureDiagramHeight);}"
        "__measureDiagramHeight();"
        "</script>"
    )
    if re.search(r"<head[^>]*>", raw, flags=re.IGNORECASE):
        injected = re.sub(r"(<head[^>]*>)", r"\1" + base_tag, raw, count=1, flags=re.IGNORECASE)
    else:
        injected = base_tag + raw

    if re.search(r"</body>", injected, flags=re.IGNORECASE):
        injected = re.sub(r"</body>", probe_script + "</body>", injected, count=1, flags=re.IGNORECASE)
    else:
        injected += probe_script

    probe_file = user_data_dir / "probe.html"
    probe_file.write_text(injected, encoding="utf-8")

    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={user_data_dir / 'profile'}",
        "--hide-scrollbars",
        f"--window-size={width},900",
        f"--virtual-time-budget={budget_ms}",
        "--dump-dom",
        probe_file.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    m = re.search(r'<meta[^>]+name="__diagram_h"[^>]+content="(\d+)"', res.stdout)
    if not m:
        m = re.search(r'<meta[^>]+content="(\d+)"[^>]+name="__diagram_h"', res.stdout)
    if m:
        return max(400, int(m.group(1)))
    return 1200


def render_png(
    html_path: Path,
    out_path: Path,
    width: int = 1480,
    height: int | None = None,
    scale: float = 2.0,
    budget_ms: int = 1800,
    chrome_bin: str | None = None,
) -> tuple[int, int]:
    chrome = find_chrome(chrome_bin)
    html_abs = html_path.resolve()
    out_abs = out_path.resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="diagram-chrome-") as tmp:
        tmp_dir = Path(tmp)
        target_height = height if height is not None else measure_height(chrome, html_abs, width, tmp_dir, budget_ms)
        screen_w = max(width + 120, 1920)
        screen_h = max(target_height + 200, 3000)

        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={tmp_dir / 'profile-shot'}",
            "--hide-scrollbars",
            f"--screen-info={{{screen_w}x{screen_h}}}",
            f"--window-size={width},{target_height}",
            f"--force-device-scale-factor={scale}",
            f"--screenshot={out_abs}",
            html_abs.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not out_abs.is_file() or out_abs.stat().st_size == 0:
            raise RuntimeError(f"Chrome screenshot failed (exit={res.returncode}):\n{res.stderr.strip()}")
        return width, target_height


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Render diagram-design-detail HTML to PNG via local Chrome Headless.")
    ap.add_argument("html", type=Path, help="Input self-contained HTML file")
    ap.add_argument("output", nargs="?", type=Path, help="Output PNG path (default: <html_stem>.png)")
    ap.add_argument("--width", type=int, default=1480, help="Viewport CSS width (default: 1480)")
    ap.add_argument("--height", type=int, default=None, help="Explicit CSS height (default: auto-measure exact page height)")
    ap.add_argument("--scale", type=float, default=2.0, help="Device scale factor (default: 2.0 for @2x Retina)")
    ap.add_argument("--budget-ms", type=int, default=1800, help="Virtual time budget for height probe (default: 1800)")
    ap.add_argument("--chrome", type=str, default=None, help="Explicit path to Chrome/Chromium binary")
    args = ap.parse_args(argv)

    if not args.html.is_file():
        print(f"ERROR: HTML file not found: {args.html}", file=sys.stderr)
        return 1

    out_path = args.output or args.html.with_suffix(".png")
    try:
        w, h = render_png(
            args.html,
            out_path,
            width=args.width,
            height=args.height,
            scale=args.scale,
            budget_ms=args.budget_ms,
            chrome_bin=args.chrome,
        )
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    size_kb = out_path.stat().st_size / 1024.0
    print(f"OK rendered {out_path} ({w}x{h} CSS px @ {args.scale:g}x, {size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
