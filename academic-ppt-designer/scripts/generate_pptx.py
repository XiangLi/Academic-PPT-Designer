"""Fill bundled academic layouts from an explicit, fully populated JSON plan."""
import argparse
from copy import deepcopy
from io import BytesIO
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.parts.chart import ChartPart
from pptx.parts.slide import SlideLayoutPart

from inspect_template import ROOT, layout, read_json, walk
from slide_design import (apply_design, attach, box_pt, chart_details, fields, format_run,
                          numeric, picture, refresh_groups, require)


def add_slide(deck, source, layouts, code):
    """Copy the known single-master layout and create independent chart parts."""
    pkg = deck.part.package
    if code not in layouts:
        master = deck.slides[0].slide_layout.slide_master
        original = source.slide_layout.part
        new = SlideLayoutPart.load(pkg.next_partname("/ppt/slideLayouts/slideLayout%d.xml"),
                                   original.content_type, pkg, original.blob)
        new.relate_to(master.part, RT.SLIDE_MASTER)
        rid = master.part.relate_to(new, RT.SLIDE_LAYOUT)
        ids = master._element.find(qn("p:sldLayoutIdLst"))
        link = deepcopy(ids[-1])
        link.set("id", str(max(int(i.get("id")) for i in ids) + 1))
        link.set(qn("r:id"), rid)
        ids.append(link)
        layouts[code] = new.slide_layout
    dest = deck.slides.add_slide(layouts[code])
    tree = dest.shapes._spTree
    for child in list(tree):
        tree.remove(child)
    for child in source.shapes._spTree:
        tree.append(deepcopy(child))
    for el in tree.xpath(".//c:chart"):
        old = source.part.related_part(el.get(qn("r:id")))
        cp = ChartPart.load(pkg.next_partname("/ppt/charts/chart%d.xml"),
                            old.content_type, pkg, old.blob)
        # replace_data creates a new xlsx rather than sharing another page's data.
        for x in cp._element.xpath("./c:externalData"):
            cp._element.remove(x)
        el.set(qn("r:id"), dest.part.relate_to(cp, RT.CHART))
    return dest


def set_text(shape, value):
    if isinstance(value, str):
        value = {"text": value}
    fields(value, ("text", "font_pt", "color", "bold"), ("text",))
    text = value["text"]
    require(isinstance(text, str), f"Text {shape.shape_id} must be a string")
    body = shape.text_frame._txBody
    original = list(body.findall(qn("a:p")))
    for paragraph in original:
        body.remove(paragraph)
    for i, line in enumerate(text.replace("\r\n", "\n").split("\n")):
        p = deepcopy(original[min(i, len(original) - 1)])
        runs = p.findall(qn("a:r"))
        require(len(runs) == 1, f"Unexpected template runs at {shape.shape_id}")
        runs[0].find(qn("a:t")).text = line
        body.append(p)
    for paragraph in shape.text_frame.paragraphs:
        for run in paragraph.runs:
            format_run(run, value)
    if not shape.is_placeholder:
        shape.name = f"Text {shape.shape_id} {text.split(chr(10))[0][:20]}"


def replace_chart(shape, values):
    fields(values, ("categories", "series", "label_format", "axis"), ("categories", "series"))
    categories, series = values["categories"], values["series"]
    require(isinstance(categories, list) and categories, "Missing categories")
    require(all(isinstance(t, str) and t.strip() and not t.startswith("=")
                for t in categories), "Categories must be nonempty plain strings")
    require(isinstance(series, list) and series, "Missing series")
    data = CategoryChartData()
    data.categories = categories
    for item in series:
        fields(item, ("name", "values"), ("name", "values"))
        name, points = item["name"], item["values"]
        require(isinstance(name, str) and name.strip() and not name.startswith("="),
                "Invalid series label")
        require(isinstance(points, list) and len(points) == len(categories) and
                all(numeric(x) for x in points), "Series length or numeric value invalid")
        data.add_series(name, points)
    chart = shape.chart
    chart.replace_data(data)
    chart_details(chart, values)
    if len(series) > 1:
        chart.has_legend = True
    # Cloned series otherwise inherit the first series' colour.
    palette = ("188470", "9B4788", "75552C", "456499")
    require(len(series) <= len(palette) + 1, "Use at most five series per small chart")
    for idx, series_obj in enumerate(chart.series):
        if hasattr(series_obj, "smooth"):
            series_obj.smooth = False
        if idx:
            rgb = RGBColor.from_string(palette[idx - 1])
            series_obj.format.fill.solid()
            series_obj.format.fill.fore_color.rgb = rgb
            series_obj.format.line.color.rgb = rgb
            if hasattr(series_obj, "marker"):
                series_obj.marker.format.fill.solid()
                series_obj.marker.format.fill.fore_color.rgb = rgb
    shape.name = f"Chart {shape.shape_id}"


def chart_slot(slide, shape, value, folder):
    require(isinstance(value, dict), f"Specify chart, image or remove at {shape.shape_id}")
    if value != {"remove": True} and "image" not in value:
        replace_chart(shape, value)
        return
    el = shape._element
    parent = el.getparent()
    rid = el.xpath(".//c:chart")[0].get(qn("r:id"))
    if "image" in value:
        fields(value, ("image", "fit", "crop_px"))
        # Bundled chart groups use identical parent and child coordinate scales.
        pic = picture(slide, folder / value["image"],
                      (shape.left, shape.top, shape.width, shape.height), value)
        pic.name = f"Figure {shape.shape_id}"
        parent.replace(el, pic._element)
    else:
        parent.remove(el)
    slide.part.drop_rel(rid)


def fill(deck, slide, spec, folder):
    text = spec["text"]
    charts = spec.get("charts", {})
    shapes = {str(s.shape_id): s for s, _, _ in walk(slide.shapes)}
    text_ids = {k for k, s in shapes.items() if s.has_text_frame and s.text.strip()}
    chart_ids = {k for k, s in shapes.items() if s.has_chart}
    design = spec.get("design", {})
    require(isinstance(design, dict), "design must be an object")
    omit = design.get("omit", [])
    require(isinstance(omit, list) and all(isinstance(k, str) for k in omit),
            "omit must be a list of string IDs")
    text_ids -= set(omit)
    fields(text, text_ids, text_ids)
    fields(charts, chart_ids, chart_ids)
    for k in sorted(text_ids, key=int):
        require(text[k] is not None, f"Unfilled text ID {k} ({shapes[k].name})")
        set_text(shapes[k], text[k])
    require(slide.shapes.title.text.strip(), "Slide title cannot be empty")
    apply_design(deck, slide, shapes, design)
    for k, value in charts.items():
        chart_slot(slide, shapes[k], value, folder)
    for item in spec.get("images", []):
        fields(item, ("image", "box_pct", "box_pt", "fit", "crop_px", "group_id"), ("image",))
        require(("box_pct" in item) != ("box_pt" in item), "Specify box_pct or box_pt")
        if "box_pt" in item:
            box = box_pt(deck, item["box_pt"])
        else:
            pct = item["box_pct"]
            require(isinstance(pct, list) and len(pct) == 4 and all(map(numeric, pct)),
                    "Invalid box_pct")
            box = box_pt(deck, [v * d.pt / 100 for v, d in zip(
                pct, [deck.slide_width, deck.slide_height] * 2)])
        attach(picture(slide, folder / item["image"], box, item), item, shapes)
    if design or charts:
        refresh_groups(slide)
    slide.notes_slide.notes_text_frame.text = spec.get("notes", "")


def generate(plan, output):
    plan, output = Path(plan), Path(output)
    require(output.suffix.lower() == ".pptx", "Output must be .pptx")
    if output.exists():
        raise FileExistsError(output)
    config = read_json(plan)
    fields(config, ("slides",), ("slides",))
    specs = config["slides"]
    require(isinstance(specs, list) and specs, "No slides")
    layouts = {}
    for n, spec in enumerate(specs, 1):
        try:
            fields(spec, ("layout", "text", "charts", "images", "notes", "design"), ("layout", "text"))
            item = layout(spec["layout"])
            code = item["id"]
            template = Presentation(ROOT / item["template"])
            source = template.slides[0]
            if n == 1:
                deck, slide = template, source
                layouts[code] = slide.slide_layout
            else:
                slide = add_slide(deck, source, layouts, code)
            fill(deck, slide, spec, plan.parent)
        except (KeyError, TypeError, ValueError, OSError) as exc:
            raise ValueError(f"Slide {n}: {exc}") from exc
    buffer = BytesIO()
    deck.save(buffer)
    buffer.seek(0)
    reread = Presentation(buffer)
    require(len(reread.slides) == len(specs), "Slide count mismatch")
    for slide in reread.slides:
        for s, _, _ in walk(slide.shapes):
            if s.has_chart:
                require(s.chart.part.chart_workbook.xlsx_part is not None, "Missing workbook")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        stream.write(buffer.getbuffer())
    return len(specs)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    args = ap.parse_args()
    print(f"{generate(args.plan, args.output)} slide(s) in {args.output}")
