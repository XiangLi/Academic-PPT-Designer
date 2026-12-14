"""Run with python -m unittest discover -s tests from the project root."""
from copy import deepcopy
import os
from pathlib import Path
import sys
import tempfile
import unittest
from zipfile import ZipFile

from PIL import Image
from docx import Document
from pptx import Presentation

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "academic-ppt-designer/scripts"))

from inspect_template import ROOT, describe, layout, read_json, skeleton, walk, write_json
from extract_figures import extract
from generate_pptx import generate
from check_layout import check
from render_slides import render


class Pipeline(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.folder = Path(td.name)
        self.plan = read_json(REPO / "examples/single-slide/plan.json")
        self.spec = self.plan["slides"][0]
        self.path = self.folder / "input.json"
        self.output = self.folder / "result.pptx"

    def build(self):
        write_json(self.plan, self.path)
        generate(self.path, self.output)
        return Presentation(self.output)

    def test_library_and_shared_layouts(self):
        specs = []
        for i in range(1, 16):
            code = f"{i:02}"
            catalog = layout(code)
            slide = Presentation(ROOT / catalog["template"]).slides[0]
            objects = describe(slide)
            spec = skeleton(code, objects)
            spec["text"] = {o["id"]: o["text"] for o in objects if "text" in o}
            self.assertEqual(len(spec["charts"]), len(catalog["sample_charts"]))
            for key in spec["charts"]:
                spec["charts"][key] = {"categories": ["A", "B"],
                    "series": [{"name": "test", "values": [-i, i*130]}]}
            spec["notes"] = "Test " + code
            specs.append(spec)
        self.plan["slides"] = specs + [self.spec]
        deck = self.build()
        self.assertEqual(len(deck.slides), 16)
        workbooks = set()
        for page, slide in enumerate(deck.slides, 1):
            self.assertEqual(slide.notes_slide.notes_text_frame.text, self.plan["slides"][page-1]["notes"])
            for shape, _, _ in walk(slide.shapes):
                if shape.has_chart:
                    chart = shape.chart
                    workbooks.add(chart.part.chart_workbook.xlsx_part.partname)
                    self.assertIsNone(chart.value_axis.maximum_scale)
                    self.assertIsNone(chart.value_axis.major_unit)
                    if page < 16:
                        self.assertEqual(chart.series[0].values, (-page, page*130))
        self.assertEqual(len(workbooks), 9)
        self.assertEqual(deck.slides[15].shapes.title.text, self.spec["text"]["3"])

    def test_repeated_layout_chart_independence(self):
        second = deepcopy(self.spec)
        second["charts"]["10"]["series"].append({"name": "B", "values": [1, 2, 3, 4, 5]})
        self.plan["slides"].append(second)
        deck = self.build()
        counts = [len(s.chart.series) for slide in deck.slides
                  for s, _, _ in walk(slide.shapes) if s.has_chart]
        self.assertEqual(counts, [1, 1, 2, 1])
        with self.assertRaises(FileExistsError):
            generate(self.path, self.output)

    def test_blank_slot_rejected(self):
        self.spec["text"]["6"] = None
        with self.assertRaisesRegex(ValueError, "Unfilled"):
            self.build()
        self.assertFalse(self.output.exists())

    def test_chart_mismatch_rejected(self):
        self.spec["charts"]["10"]["series"][0]["values"] = [1, 2]
        with self.assertRaisesRegex(ValueError, "Series length"):
            self.build()
        self.assertFalse(self.output.exists())

    def test_image_slot_and_cleanup(self):
        Image.new("RGB", (150, 72), "blue").save(self.folder / "fig.png")
        self.spec["charts"] = {"10": {"image": "fig.png"}, "17": {"remove": True}}
        self.spec["images"] = [{"image": "fig.png", "box_pct": [35, 30, 30, 30]}]
        self.spec["text"]["3"] = "标题" * 100
        self.build()
        with ZipFile(self.output) as archive:
            self.assertFalse(any(s.endswith(".xlsx") or "/charts/" in s for s in archive.namelist()))
        dest = self.folder / "extracted"
        self.assertEqual(extract(self.output, dest), 1)
        self.assertEqual(len(read_json(dest / "manifest.json")["images"][0]["locations"]), 2)
        flags = {row["code"] for row in check(self.output)["issues"]}
        self.assertTrue({"overlap", "possible_overflow"}.issubset(flags))

    def test_word_and_pdf(self):
        image = Image.new("RGB", (180, 80), "red")
        image.save(self.folder / "test.png")
        document = Document()
        document.add_picture(str(self.folder / "test.png"))
        document.add_paragraph("Fig. 1. Mock image")
        document.save(self.folder / "test.docx")
        self.assertEqual(extract(self.folder / "test.docx", self.folder / "doc"), 1)
        item = read_json(self.folder / "doc/manifest.json")["images"][0]
        self.assertIn("Fig. 1", item["locations"][0]["caption_candidate"])
        image.save(self.folder / "test.pdf")
        self.assertEqual(extract(self.folder / "test.pdf", self.folder / "pdf"), 1)
        self.assertEqual(extract(self.folder / "test.pdf", self.folder / "pages", [1]), 1)

    @unittest.skipUnless(os.environ.get("APD_RENDER_TEST") == "1", "needs a rendering engine")
    def test_native_render(self):
        self.build()
        preview = self.folder / "preview"
        render(self.output, preview, width=1280)
        report = check(self.output, preview)
        self.assertEqual(report["errors"], 0, report)
        if report["renderer"] == "powerpoint":
            self.assertEqual(report["measured_text"], 24)
        with self.output.open("ab") as stream:
            stream.write(b"changed")
        with self.assertRaisesRegex(ValueError, "does not belong"):
            check(self.output, preview)


if __name__ == "__main__":
    unittest.main()
