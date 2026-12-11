"""Makes the README's tiles and the strip at its foot: docs/media/tile-*.webp, docs/media/foot.webp.

  py -3.13 -B capture_tiles.py      run tools/build_list.py and record_demo.py first: the tiles show the list's numbers
                                    and lines of the recording (demo-run.tsv)

Every tile in tiles.html is photographed at 2x on a transparent page, so the rounded corners stay rounded on GitHub's light theme.
The little scene at the foot is one moment of the moving picture (hero.js): the hat, the stand and the lights, cut out.
"""
import base64
import io
import sys

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

from render_hero import HERE, MEDIA, PAGES, quiet, serve_from

FONTS = ['700 35px "Cinzel Decorative"', '400 11px "DM Mono"', '500 13px "DM Mono"']


def scene(browser, phase):
    """Hat, stand and lights at one moment, cut out and cropped to what is there."""
    page = browser.new_page(viewport={"width": 1200, "height": 630})
    page.set_default_timeout(300_000)
    serve_from(page)
    page.goto(f"{PAGES}/hero.html?w=1200&h=630")
    page.wait_for_function("document.body.dataset.ready === '1' || !!document.body.dataset.error")
    if err := page.evaluate("document.body.dataset.error || ''"):
        sys.exit("the page says: " + err)
    layers = []
    for name in ("solid", "fx"):                                              # what comes back is already weighted with its alpha
        url = page.evaluate(f"renderFrame({phase}, '{name}')")
        layers.append(np.asarray(Image.open(io.BytesIO(base64.b64decode(url.split(",", 1)[1]))).convert("RGBA"), np.float32) / 255)
    page.close()
    solid, fx = layers
    both = solid * (1 - fx[..., 3:]) + fx
    alpha = both[..., 3:]
    plain = np.concatenate([np.where(alpha > 0, both[..., :3] / np.maximum(alpha, 1e-6), 0), alpha], -1)
    cut = Image.fromarray((plain.clip(0, 1) * 255 + 0.5).astype(np.uint8), "RGBA")
    cut = cut.crop((330, 40, 870, 500))                                       # the globe; the rings on the floor are left out
    out = io.BytesIO()
    cut.save(out, "PNG")
    return "data:image/png;base64," + base64.b64encode(out.getvalue()).decode()


def main():
    quiet()
    if not (HERE / "demo-run.tsv").exists():
        sys.exit("run record_demo.py first: the tiles show lines of its recording")
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        page = browser.new_page(viewport={"width": 1240, "height": 900}, device_scale_factor=2)
        page.set_default_timeout(120_000)
        serve_from(page)
        page.goto(f"{PAGES}/tiles.html")
        page.add_style_tag(content="body { background: transparent !important }")
        page.wait_for_function("document.body.dataset.ready === '1'")
        page.evaluate("b => { document.getElementById('cut').src = b; }", scene(browser, 0.06))
        page.wait_for_function("[...document.images].every(i => i.complete && i.naturalWidth)")
        page.evaluate("document.fonts.ready")
        if not page.evaluate("fonts => fonts.every(f => document.fonts.check(f))", FONTS):
            sys.exit("a font is missing")
        if cut := page.evaluate("tooBig()"):
            sys.exit("cut off: " + "; ".join(cut))
        MEDIA.mkdir(parents=True, exist_ok=True)
        for name in page.evaluate("[...document.querySelectorAll('.tile, .foot')].map(t => t.id)"):
            png = page.locator("#" + name).screenshot(omit_background=True)
            file = MEDIA / f"{name}.webp"
            Image.open(io.BytesIO(png)).save(file, quality=84, method=6)
            print(f"{file.name}: {file.stat().st_size // 1024} KB")
        browser.close()


if __name__ == "__main__":
    main()
