"""Plan-driven adjustments for the bundled 16:9 layouts. No external deck mutation."""
import math
import re
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_LABEL_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Pt

FONT = "Microsoft YaHei"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, allowed, required=()):
    require(isinstance(obj, dict), f"Expected fields {allowed}")
    extra, missing = set(obj) - set(allowed), set(required) - set(obj)
    require(not extra and not missing, f"Unknown fields {extra}, missing {missing}")


def numeric(value):
    return type(value) in (int, float) and math.isfinite(value)


def color(value):
    require(isinstance(value, str) and re.fullmatch(r"[0-9a-fA-F]{6}", value),
            f"Use a six-digit RGB color: {value!r}")
    return RGBColor.from_string(value.upper())


def box_pt(deck, box):
    require(isinstance(box, list) and len(box) == 4 and all(map(numeric, box)),
            f"Expected [left, top, width, height] in points: {box}")
    x, y, w, h = box
    require(min(x, y) >= 0 and min(w, h) > 0 and
            Pt(x+w) <= deck.slide_width+1 and Pt(y+h) <= deck.slide_height+1,
            f"Off-slide or empty box: {box}")
    return tuple(Pt(v) for v in box)


def format_run(run, style):
    if "font_pt" in style:
        size = style["font_pt"]
        require(numeric(size) and 1 <= size <= 200, "Invalid font_pt")
        run.font.size = Pt(size)
    if "color" in style:
        run.font.color.rgb = color(style["color"])
    if "bold" in style:
        require(type(style["bold"]) is bool, "bold must be true or false")
        run.font.bold = style["bold"]


def label(deck, slide, item):
    fields(item, ("text", "box_pt", "font_pt", "color", "fill", "bold", "group_id"),
           ("box_pt", "text", "font_pt"))
    require(isinstance(item["text"], str) and "\n" not in item["text"],
            "Use one line per added label")
    shape = slide.shapes.add_textbox(*box_pt(deck, item["box_pt"]))
    shape.name = f"Label {shape.shape_id} {item['text'][:20]}"
    frame = shape.text_frame
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.word_wrap = False
    frame.auto_size = None
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    paragraph = frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.CENTER
    run = paragraph.add_run()
    run.text = item["text"]
    run.font.name = FONT
    format_run(run, {"bold": True, "color": "123962", **item})
    if "fill" in item:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color(item["fill"])
    return shape


def attach(shape, item, shapes):
    """Place annotations into their owning group without rasterizing the group."""
    if "group_id" in item:
        group = shapes.get(item["group_id"])
        require(hasattr(group, "shapes"), f"Invalid group_id: {item['group_id']}")
        group._element.insert_element_before(shape._element, "p:extLst")


def refresh_groups(slide):
    # Bundled layouts use unscaled groups. Recompute selection bounds after edits.
    for group in list(slide.shapes):
        if hasattr(group, "shapes"):
            if not len(group.shapes):
                group._element.getparent().remove(group._element)
            else:
                group._element.recalculate_extents()


def apply_design(deck, slide, shapes, design):
    fields(design, ("title_band", "colors", "boxes_pt", "omit", "labels", "source", "group_names"))
    names = design.get("group_names", {})
    groups = {k: s for k, s in shapes.items() if hasattr(s, "shapes")}
    fields(names, groups)
    for key, value in names.items():
        require(isinstance(value, str) and value.strip(), f"Empty group name at {key}")
        groups[key].name = value
    mapping = design.get("colors", {})
    require(isinstance(mapping, dict), "colors must be a mapping")
    palette = {str(color(k)): str(color(v)) for k, v in mapping.items()}
    if palette:
        nodes = [slide._element] + [s.chart._element for s in shapes.values() if s.has_chart]
        for node in nodes:
            for c in node.xpath(".//a:srgbClr"):
                if c.get("val") in palette:
                    c.set("val", palette[c.get("val")])
    omit, boxes = design.get("omit", []), design.get("boxes_pt", {})
    require(isinstance(omit, list) and isinstance(boxes, dict), "Invalid omit or boxes_pt")
    require(not set(omit).intersection(boxes), "Cannot move and omit the same object")
    for key in [*omit, *boxes]:
        s = shapes.get(key)
        require(s is not None and not hasattr(s, "shapes"), f"Unknown or grouped ID {key}")
        if key in omit:
            require(not s.has_chart and not s.is_placeholder, f"Cannot omit chart or title {key}")
            s._element.getparent().remove(s._element)
        else:
            # The bundled groups have identical slide and child coordinate systems.
            s.left, s.top, s.width, s.height = box_pt(deck, boxes[key])
    if "title_band" in design:
        opt = design["title_band"]
        fields(opt, ("top", "bottom", "box_pt"))
        title = slide.shapes.title
        require(str(title.shape_id) not in boxes, "Set the title box in title_band only")
        for original in list(slide.shapes):
            if original.name.startswith("标题区|标题带_"):
                original._element.getparent().remove(original._element)
        box = opt.get("box_pt", [62, 24, 836, 45])
        title.left, title.top, title.width, title.height = box_pt(deck, box)
        for p in title.text_frame.paragraphs:
            for run in p.runs:
                run.font.color.rgb = color("FFFFFF")
        band = label(deck, slide, {"text": "", "font_pt": 1, "box_pt": box})
        band.name = "Title band"
        band.fill.gradient()
        band.fill.gradient_angle = 270
        stops = band.fill.gradient_stops
        stops[0].color.rgb = color(opt.get("top", "3186CE"))
        stops[-1].color.rgb = color(opt.get("bottom", "114C94"))
        title._element.addprevious(band._element)
    for item in design.get("labels", []):
        attach(label(deck, slide, item), item, shapes)
    if "source" in design:
        label(deck, slide, {"box_pt": [30, 505.5, 900, 19], "text": design["source"],
                            "bold": False, "font_pt": 10, "color": "43586B"})


def picture(slide, path, box, options):
    """PowerPoint-native cropping. All crop coordinates refer to the original raster."""
    x, y, w, h = box
    require(path.is_file() and w > 0 and h > 0, f"Invalid image or box: {path}")
    with Image.open(path) as im:
        sw, sh = im.size
    region = options.get("crop_px", [0, 0, sw, sh])
    require(isinstance(region, list) and len(region) == 4 and all(map(numeric, region)),
            "crop_px must be [left, top, width, height]")
    left, top, width, height = region
    require(min(left, top) >= 0 and min(width, height) > 0 and
            left+width <= sw and top+height <= sh, f"Invalid crop for {sw}x{sh}: {region}")
    fit = options.get("fit", "contain")
    require(fit in ("contain", "cover"), "fit must be contain or cover")
    scale = (min if fit == "contain" else max)(w / width, h / height)
    if fit == "cover":
        left += (width - w / scale) / 2
        top += (height - h / scale) / 2
        width, height = w / scale, h / scale
    pw, ph = round(width * scale), round(height * scale)
    require(min(pw, ph) > 0, "Image rectangle too small")
    pic = slide.shapes.add_picture(str(path), round(x + (w-pw)/2),
                                   round(y + (h-ph)/2), pw, ph)
    if region != [0, 0, sw, sh] or fit == "cover":
        pic.crop_left, pic.crop_top = left/sw, top/sh
        pic.crop_right, pic.crop_bottom = 1-(left+width)/sw, 1-(top+height)/sh
    return pic


def chart_details(chart, spec):
    """Reject clipping and style actual data labels, not independent text overlays."""
    limits = spec.get("axis", {})
    fields(limits, ("min", "max", "step"))
    require(all(map(numeric, limits.values())), "Axis limits must be finite")
    points = [v for series in spec["series"] for v in series["values"]]
    lo, hi, step = limits.get("min"), limits.get("max"), limits.get("step")
    require((lo is None or lo <= min(points)) and (hi is None or hi >= max(points)),
            "Axis would clip data")
    require((lo is None or hi is None or lo < hi) and (step is None or step > 0),
            "Invalid axis range or tick spacing")
    is_line = bool(chart._element.xpath(".//c:lineChart"))
    if not is_line:
        require((lo is None or lo <= 0) and (hi is None or hi >= 0),
                "Column axis must include zero")
    axis = chart.value_axis
    axis.minimum_scale, axis.maximum_scale = lo, hi
    axis.major_unit, axis.minor_unit = step, None
    if "label_format" in spec:
        fmt = spec["label_format"]
        require(isinstance(fmt, str) and fmt.strip(), "Specify an Excel label format")
        plot = chart.plots[0]
        plot.has_data_labels = True
        labels = plot.data_labels
        labels.show_value = True
        labels.show_legend_key = labels.show_category_name = labels.show_series_name = False
        labels.number_format = fmt
        labels.position = XL_LABEL_POSITION.ABOVE if is_line else XL_LABEL_POSITION.OUTSIDE_END
        labels.font.name = FONT
        labels.font.size = Pt(11)
        labels.font.bold = True
        labels.font.color.rgb = color("123962")
    # Match the embedded data sheet font to projected labels.
    part = chart.part.chart_workbook.xlsx_part
    result = BytesIO()
    with ZipFile(BytesIO(part.blob)) as src, ZipFile(result, "w", ZIP_DEFLATED) as dst:
        for name in src.namelist():
            blob = src.read(name)
            if name == "xl/styles.xml":
                blob = blob.replace(b'val="Calibri"', b'val="Microsoft YaHei"')
                blob = blob.replace(b'<scheme val="minor"/>', b'')
            dst.writestr(name, blob)
    part.blob = result.getvalue()
