"""Render V01 Gate B artwork and its review sheets using the project font."""
import argparse
import base64
import json
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
POST = ROOT / "campaigns/V01"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--revision", choices=("v01", "v02"), default="v01")
REVISION = parser.parse_args().revision
ART = POST / "infographics" / REVISION
PREVIEWS = POST / "previews" / REVISION
FONT = next((ROOT / "brand/fonts").glob("*.ttf"))
FRAMES = ["01-cover", "02-question", "03-demo", "04-action"]
TITLES = ["Cover", "The parent’s question", "High School demo", "WhatsApp invitation"]
ASPECTS = {"9x16": 1920, "4x5": 1350}


def render():
    font_data = base64.b64encode(FONT.read_bytes()).decode()
    style = (
        '<style>@font-face{font-family:Inter;src:url(data:font/ttf;base64,'
        + font_data
        + ') format("truetype");font-weight:100 900}*{box-sizing:border-box}'
        'html,body{margin:0}body>svg{display:block}</style>'
    )
    boxes = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        for aspect, height in ASPECTS.items():
            page = browser.new_page(viewport={"width": 1080, "height": height})
            page.route("http**/*", lambda route: route.abort())
            frames = FRAMES + (["04-action-status"] if aspect == "9x16" else [])
            for frame in frames:
                name = f"{frame}_{aspect}"
                svg = (ART / "source" / f"{name}.svg").read_text()
                root = ElementTree.fromstring(svg)
                assert root.get("viewBox").split() == ["0", "0", "1080", str(height)], name
                page.set_content(style + svg[svg.index("<svg"):], wait_until="load")
                page.evaluate("async () => {await document.fonts.load('650 96px Inter'); await document.fonts.ready}")
                boxes[name] = page.locator("svg text").evaluate_all(
                    """els => els.map(e => {
                      const r = e.getBoundingClientRect();
                      return {text:e.textContent, x:r.x,y:r.y, right:r.right,bottom:r.bottom};
                    })"""
                )
                page.screenshot(path=ART / "png" / f"{name}.png", animations="disabled")
            page.close()
        browser.close()
    (POST / "qa" / f"{REVISION}-text-bounds.json").write_text(json.dumps(boxes, indent=2, ensure_ascii=False)+"\n")


def contact_sheets():
    phone_width, gap = 360, 22
    title = ImageFont.truetype(str(FONT), size=24)
    small = ImageFont.truetype(str(FONT), size=16)
    rows = []
    for aspect, height in ASPECTS.items():
        thumb_height = height // 3
        sheet = Image.new("RGB", (4 * (phone_width + gap) + gap, thumb_height + 116), "#DDE7E4")
        draw = ImageDraw.Draw(sheet)
        label = "Vertical · 9:16" if aspect == "9x16" else "Feed · 4:5"
        draw.text((gap, 13), "V01   /   " + label, font=title, fill="#173532")
        for index, (frame, caption) in enumerate(zip(FRAMES, TITLES)):
            x = gap + index * (phone_width + gap)
            with Image.open(ART / "png" / f"{frame}_{aspect}.png") as im:
                thumb = im.resize((phone_width, thumb_height), Image.Resampling.LANCZOS)
            sheet.paste(thumb, (x, 55))
            draw.text((x, 66 + thumb_height), caption, font=small, fill="#173532")
        rows.append(sheet)
    contact = Image.new("RGB", (rows[0].width, sum(row.height for row in rows)), "#DDE7E4")
    contact.paste(rows[0], (0, 0))
    contact.paste(rows[1], (0, rows[0].height))
    contact.save(PREVIEWS / "V01-contact-sheet.png")


if __name__ == "__main__":
    ART.joinpath("png").mkdir(parents=True, exist_ok=True)
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    render()
    contact_sheets()
