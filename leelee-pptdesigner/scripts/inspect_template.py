"""Inspect a bundled layout or a PPTX. Coordinates are in slide points."""
import argparse
import json
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(__file__).resolve().parents[1]
PT = 12700


def read_json(path):
    def unique(pairs):
        obj = {}
        for k, v in pairs:
            if k in obj:
                raise ValueError(f"Duplicate key: {k}")
            obj[k] = v
        return obj
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def write_json(obj, path=None):
    payload = json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False)
    if not path:
        print(payload)
        return
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        stream.write(payload + "\n")


def layout(number):
    code = str(number).zfill(2)
    catalog = read_json(ROOT / "assets/layout-catalog.json")
    for item in catalog["layouts"]:
        if item["id"] == code:
            return item
    raise ValueError(f"Unknown layout {number}, expected 01–15")


def walk(shapes, groups=(), mapping=(0, 0, 1, 1)):
    """Apply nested group child offsets and scale to unrotated shape rectangles."""
    ox, oy, sx, sy = mapping
    for s in shapes:
        x, y = ox + sx * (s.left or 0), oy + sy * (s.top or 0)
        w, h = sx * (s.width or 0), sy * (s.height or 0)
        yield s, groups, tuple(round(v / PT, 3) for v in (x, y, w, h))
        if s.shape_type == MSO_SHAPE_TYPE.GROUP:
            t = s._element.grpSpPr.xfrm
            transform = mapping
            if t is not None and t.chOff is not None and t.chExt is not None:
                ax = w / t.chExt.cx if t.chExt.cx else sx
                ay = h / t.chExt.cy if t.chExt.cy else sy
                transform = (x - ax * t.chOff.x, y - ay * t.chOff.y, ax, ay)
            yield from walk(s.shapes, groups + (s.name,), transform)


def font_size(s, slide):
    for p in s.text_frame.paragraphs:
        for r in p.runs:
            if r.font.size:
                return r.font.size.pt
    if s.is_placeholder:
        base = slide.slide_layout.placeholders.get(s.placeholder_format.idx)
        if base is not None:
            sizes = base._element.xpath(".//a:defRPr/@sz")
            if sizes:
                return int(sizes[0]) / 100
    return None


def describe(slide):
    result = []
    for s, parents, bounds in walk(slide.shapes):
        item = dict(id=str(s.shape_id), name=s.name, groups=parents,
                    kind=getattr(s.shape_type, "name", "unknown"), box_pt=bounds,
                    rotation=s.rotation)
        if s.has_text_frame and s.text.strip():
            item.update(text=s.text, font_pt=font_size(s, slide))
        if s.has_chart:
            item["chart"] = s.chart.chart_type.name
            item["series"] = [series.name for series in s.chart.series]
        result.append(item)
    return result


def skeleton(code, items):
    return {"layout": code, "text": {i["id"]: None for i in items if "text" in i},
            "charts": {i["id"]: None for i in items if "chart" in i},
            "images": [], "notes": ""}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Layout number 01–15 or a PPTX file")
    parser.add_argument("-o", "--output", help="Inventory JSON, default stdout")
    parser.add_argument("--plan", help="Create a blank input plan for a bundled layout")
    args = parser.parse_args()
    item = layout(args.source) if args.source.isdecimal() else None
    if args.plan and not item:
        parser.error("--plan requires a layout number")
    deck = Presentation(ROOT / item["template"] if item else args.source)
    slides = [describe(s) for s in deck.slides]
    write_json(dict(size_pt=[deck.slide_width / PT, deck.slide_height / PT],
                    layout=item and item["id"], slides=slides), args.output)
    if args.plan:
        write_json({"slides": [skeleton(item["id"], slides[0])]}, args.plan)


if __name__ == "__main__":
    main()
