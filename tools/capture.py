"""Phase 1 capture of the live Wix site (folkloris.ch).

Renders the page in headless Chromium at desktop and mobile widths, scrolls to
trigger lazy loading, saves full-page screenshots, the rendered DOM, every
network request, computed styles of text elements, and iframe/audio sources.

Run:  ../.venv/bin/python tools/capture.py   (from the repo root)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = "https://www.folkloris.ch"
OUT = Path(__file__).resolve().parent.parent / "reference"
RAW = OUT / "raw"
RAW.mkdir(parents=True, exist_ok=True)

STYLE_JS = r"""
() => {
  const out = [];
  const els = document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,a,span,li,button');
  for (const el of els) {
    const txt = (el.innerText || '').trim();
    if (!txt || el.children.length > 3) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const cs = getComputedStyle(el);
    out.push({tag: el.tagName, text: txt.slice(0, 80), top: Math.round(r.top + scrollY),
      left: Math.round(r.left), w: Math.round(r.width), h: Math.round(r.height),
      font: cs.fontFamily, size: cs.fontSize, weight: cs.fontWeight, style: cs.fontStyle,
      lh: cs.lineHeight, ls: cs.letterSpacing, color: cs.color, align: cs.textAlign,
      transform: cs.textTransform, href: el.href || null});
  }
  return out;
}
"""

BLOCKS_JS = r"""
() => {
  // Sections / strips with their backgrounds, plus images with geometry
  const secs = [...document.querySelectorAll('section, header, footer, [data-testid="columns"], [data-testid="section-container"]')]
    .map(el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
      return {tag: el.tagName, id: el.id, testid: el.dataset.testid || null,
        top: Math.round(r.top + scrollY), h: Math.round(r.height), w: Math.round(r.width),
        bg: cs.backgroundColor, bgImg: cs.backgroundImage.slice(0, 200)}; });
  const bgs = [...document.querySelectorAll('*')].map(el => { const cs = getComputedStyle(el);
      if (cs.backgroundImage && cs.backgroundImage.includes('url(')) { const r = el.getBoundingClientRect();
        return {tag: el.tagName, id: el.id, top: Math.round(r.top+scrollY), w: Math.round(r.width), h: Math.round(r.height), bgImg: cs.backgroundImage}; }
      return null; }).filter(Boolean);
  const imgs = [...document.querySelectorAll('img')].map(img => { const r = img.getBoundingClientRect();
      const fig = img.closest('[id]');
      return {src: img.currentSrc || img.src, alt: img.alt, top: Math.round(r.top + scrollY),
        left: Math.round(r.left), w: Math.round(r.width), h: Math.round(r.height),
        objectFit: getComputedStyle(img).objectFit, containerId: fig ? fig.id : null}; });
  const frames = [...document.querySelectorAll('iframe, audio, video, wix-iframe, [data-testid*="audio"], [data-testid*="Audio"]')]
    .map(el => ({tag: el.tagName, src: el.src || el.getAttribute('data-src') || null,
      testid: el.dataset ? el.dataset.testid : null, title: el.title || null,
      top: Math.round(el.getBoundingClientRect().top + scrollY), outer: el.outerHTML.slice(0, 500)}));
  const links = [...document.querySelectorAll('a[href]')].map(a => ({text: (a.innerText||'').trim().slice(0,80), href: a.href, aria: a.getAttribute('aria-label')}));
  const bodyBg = getComputedStyle(document.body).backgroundColor;
  const fontFaces = [...document.fonts].map(f => ({family: f.family, weight: f.weight, style: f.style, status: f.status}));
  return {secs, bgs, imgs, frames, links, bodyBg, fontFaces,
    title: document.title, metaDesc: document.querySelector('meta[name=description]')?.content || null,
    ogImage: document.querySelector('meta[property="og:image"]')?.content || null,
    lang: document.documentElement.lang, scrollHeight: document.documentElement.scrollHeight};
}
"""


def capture(width: int, height: int, name: str, mobile: bool) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        if mobile:  # Wix serves its mobile layout by user agent, so emulate an iPhone
            ctx = browser.new_context(**p.devices["iPhone 13"], locale="de-CH")
        else:
            ctx = browser.new_context(viewport={"width": width, "height": height}, locale="de-CH")
        page = ctx.new_page()
        requests: list[dict] = []
        page.on("response", lambda r: requests.append(
            {"url": r.url, "status": r.status, "type": r.request.resource_type,
             "ctype": r.headers.get("content-type", "")}))
        page.goto(URL, wait_until="load", timeout=90_000)
        page.wait_for_timeout(4000)
        # Scroll slowly to trigger lazy loading
        total = page.evaluate("document.documentElement.scrollHeight")
        y = 0
        while y < total:
            y += height // 2
            page.evaluate(f"window.scrollTo(0, {y})")
            page.wait_for_timeout(400)
            total = page.evaluate("document.documentElement.scrollHeight")
        page.wait_for_timeout(2500)
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(1000)
        page.screenshot(path=str(OUT / f"original-{name}.png"), full_page=True)
        page.screenshot(path=str(RAW / f"viewport-{name}.png"))
        (RAW / f"dom-{name}.html").write_text(page.content(), encoding="utf-8")
        (RAW / f"text-{name}.txt").write_text(page.inner_text("body"), encoding="utf-8")
        (RAW / f"styles-{name}.json").write_text(json.dumps(page.evaluate(STYLE_JS), indent=1, ensure_ascii=False), encoding="utf-8")
        (RAW / f"blocks-{name}.json").write_text(json.dumps(page.evaluate(BLOCKS_JS), indent=1, ensure_ascii=False), encoding="utf-8")
        (RAW / f"requests-{name}.json").write_text(json.dumps(requests, indent=1), encoding="utf-8")
        browser.close()
    print(f"{name}: {len(requests)} requests captured")


if __name__ == "__main__":
    which = sys.argv[1:] or ["desktop", "mobile"]
    if "desktop" in which:
        capture(1440, 900, "desktop", mobile=False)
    if "mobile" in which:
        capture(390, 844, "mobile", mobile=True)
