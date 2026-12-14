"""Flag potential layout issues. Exit 2 on errors, or on warnings with --strict."""
import argparse
from itertools import combinations
from pathlib import Path
import re
import unicodedata

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

from inspect_template import PT, font_size, read_json, walk, write_json
from render_slides import fingerprint


def outside(rect, box, margin=1.5):
    x, y, w, h = rect
    a, b, c, d = box
    return x < a-margin or y < b-margin or x+w > a+c+margin or y+h > b+d+margin


def overlap(a, b):
    x, y, w, h = a
    i, j, m, n = b
    dx = min(x+w, i+m) - max(x, i)
    dy = min(y+h, j+n) - max(y, j)
    return 0 if min(dx, dy) < 1.5 else dx*dy / max(1, min(w*h, m*n))


def estimate(text, pt):
    # Approximation only, not a substitute for font shaping by PowerPoint.
    lines = text.replace("\v", "\n").split("\n")
    width = max(sum(1 if unicodedata.east_asian_width(c) in "FW" else .52
                    for c in line) for line in lines)
    return width * pt, len(lines) * pt * 1.15


def check(source, render=None):
    source = Path(source)
    deck = Presentation(source)
    canvas = (0, 0, deck.slide_width / PT, deck.slide_height / PT)
    metrics = {}
    engine = None
    if render:
        report = read_json(Path(render) / "render.json")
        if report["sha256"] != fingerprint(source) or report["slides"] != len(deck.slides):
            raise ValueError("Render report does not belong to this PPTX")
        metrics = {(r["page"], r["id"]): r["bounds_pt"] for r in report["text_bounds"]}
        engine = report["engine"]
    issues = []
    measured = total = 0
    for page, slide in enumerate(deck.slides, 1):
        visible = []
        seen = set()

        def flag(kind, sid, message, level="warning"):
            issues.append(dict(slide=page, id=sid, code=kind, severity=level, detail=message))

        for s, _, box in walk(slide.shapes):
            sid = str(s.shape_id)
            if sid in seen:
                flag("duplicate_id", sid, "Duplicate shape ID", "error")
            seen.add(sid)
            if s.shape_type == MSO_SHAPE_TYPE.GROUP:
                if s.rotation:
                    flag("rotation", sid, "Rotated group requires visual review")
                continue
            if outside(box, canvas):
                flag("off_slide", sid, f"Object box {box} exceeds slide", "error")
            if s.has_chart:
                if s.chart.part.chart_workbook.xlsx_part is None:
                    flag("chart_data", sid, "No embedded workbook")
                if any("演示值" in (v.name or "") for v in s.chart.series):
                    flag("sample_data", sid, "Template series name remains", "error")
            if s.has_chart or s.shape_type in (MSO_SHAPE_TYPE.PICTURE, MSO_SHAPE_TYPE.TABLE):
                visible.append((sid, box, "media"))
            if not s.has_text_frame or not s.text.strip():
                continue
            total += 1
            if re.search(r"示例|占位符|\{\{[^}]+\}\}", s.text):
                flag("sample_label", sid, "Check for sample or placeholder text")
            if s.rotation:
                flag("rotation", sid, "Rotated text requires visual review")
                continue
            extent = metrics.get((page, sid))
            if extent is not None:
                measured += 1
                if outside(extent, box):
                    flag("text_overflow", sid, f"Rendered text {extent} exceeds {box}", "error")
                if outside(extent, canvas):
                    flag("text_off_slide", sid, "Rendered text crosses slide edge", "error")
            else:
                size = font_size(s, slide)
                if size:
                    w, h = estimate(s.text, size)
                    if w > box[2]+2 or h > box[3]+2:
                        flag("possible_overflow", sid, "Estimated text exceeds frame")
                extent = box
            visible.append((sid, extent, "text"))
        for (i, a, kind_a), (j, b, kind_b) in combinations(visible, 2):
            ratio = overlap(a, b)
            if ratio > .08:
                flag("overlap", f"{i},{j}", f"{kind_a}/{kind_b} overlap {ratio:.0%} of smaller box")
        if slide.has_notes_slide and "本页为可替换的科研表述示例" in slide.notes_slide.notes_text_frame.text:
            flag("sample_notes", "notes", "Template guidance remains", "error")
    return dict(slides=len(deck.slides), renderer=engine, text_objects=total,
                measured_text=measured, errors=sum(x["severity"] == "error" for x in issues),
                warnings=sum(x["severity"] == "warning" for x in issues), issues=issues)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("--render", help="Directory containing render.json for this output")
    ap.add_argument("-o", "--output")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    report = check(args.source, args.render)
    write_json(report, args.output)
    if report["errors"] or (args.strict and report["warnings"]):
        raise SystemExit(2)
