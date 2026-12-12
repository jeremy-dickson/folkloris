"""Phase 3: screenshot the local rebuild the same way as the original and put
the two side by side.

Needs `bundle exec jekyll serve` running on port 4000.
Run:  ../.venv/bin/python tools/compare.py
Writes reference/rebuild-{desktop,mobile}.png and
reference/compare-{desktop,mobile}.png (original left, rebuild right), and
prints every request to a host other than localhost.
"""
from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image
from playwright.sync_api import sync_playwright

URL = "http://localhost:4000/"
# Optional first argument: name prefix for the screenshots (default "rebuild")
PREFIX = sys.argv[1] if len(sys.argv) > 1 else "rebuild"
REF = Path(__file__).resolve().parent.parent / "reference"


def shoot(p, name: str, mobile: bool) -> None:
    browser = p.chromium.launch()
    if mobile:
        ctx = browser.new_context(**p.devices["iPhone 13"], locale="de-CH")
    else:
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, locale="de-CH")
    page = ctx.new_page()
    foreign, errors = [], []
    page.on("request", lambda r: urlparse(r.url).hostname not in ("localhost", "127.0.0.1")
            and not r.url.startswith("data:") and foreign.append(r.url))
    page.on("console", lambda m: m.type in ("error", "warning") and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL, wait_until="networkidle")
    # Chromium's full-page capture can drop lazy images; load them all (screenshot only)
    page.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager')")
    h = page.evaluate("document.documentElement.scrollHeight")
    for y in range(0, h, 400):        # trigger lazy images
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(60)
    page.evaluate(f"window.scrollTo(0, {h})")
    page.wait_for_load_state("networkidle")
    page.wait_for_function("[...document.images].every(i => i.complete && i.naturalWidth > 0)")
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(300)
    page.screenshot(path=str(REF / f"{PREFIX}-{name}.png"), full_page=True)
    print(f"{name}: height {h}px; third-party requests: {foreign or 'none'}; console: {errors or 'clean'}")
    browser.close()


def side_by_side(name: str) -> None:
    a = Image.open(REF / f"original-{name}.png").convert("RGB")
    b = Image.open(REF / f"{PREFIX}-{name}.png").convert("RGB")
    b = b.resize((a.width, round(b.height * a.width / b.width)))
    gap = 20
    out = Image.new("RGB", (a.width * 2 + gap, max(a.height, b.height)), "#d33")
    out.paste(a, (0, 0))
    out.paste(b, (a.width + gap, 0))
    out.save(REF / f"compare-{name}.png")


if __name__ == "__main__":
    with sync_playwright() as p:
        shoot(p, "desktop", mobile=False)
        shoot(p, "mobile", mobile=True)
    if PREFIX == "rebuild":
        side_by_side("desktop")
        side_by_side("mobile")
