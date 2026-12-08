"""Capture the illustrated hero screens for preview.

Requires Python Playwright + Pillow:
    python tool/capture_hero_illustrated.py

Renders `tool/hero_illustrated.html` at 2x and saves 540x960 JPEGs to
`public/apps/hero-illustrated/`. These are preview assets until approved.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HTML = (ROOT / "tool" / "hero_illustrated.html").read_text(encoding="utf-8")
OUT = ROOT / "public" / "apps" / "hero-illustrated"
SCREENS = ("business", "games", "wellbeing")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(
            viewport={"width": 1800, "height": 1040},
            device_scale_factor=2,
        )
        page.set_content(HTML, wait_until="load")
        page.wait_for_timeout(250)

        for slug in SCREENS:
            source = OUT / f"{slug}-2x.png"
            page.locator(f"#{slug}").screenshot(path=str(source))

            image = Image.open(source).convert("RGB")
            image = image.resize((540, 960), Image.Resampling.LANCZOS)
            target = OUT / f"{slug}.jpg"
            image.save(target, "JPEG", quality=86, optimize=True, progressive=True)
            source.unlink()
            print(f"{target.relative_to(ROOT)}  {target.stat().st_size:,} bytes")

        browser.close()


if __name__ == "__main__":
    main()
