"""Regression cases for dense layouts, entirely synthetic and offline."""
from io import BytesIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from PIL import Image
from pptx import Presentation

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "academic-ppt-designer/scripts"))
from inspect_template import read_json, write_json, walk
from generate_pptx import generate
from check_layout import check


class DesignTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.config = read_json(REPO / "examples/single-slide/plan.json")
        self.spec = self.config["slides"][0]
        self.out = self.dir / "deck.pptx"

    def build(self):
        path = self.dir / "plan.json"
        write_json(self.config, path)
        generate(path, self.out)
        return Presentation(self.out).slides[0]

    def test_band_group_and_label(self):
        self.spec["design"] = {
            "title_band": {"top": "247979", "bottom": "125B5B"},
            "group_names": {"1002": "Evidence A"},
            "colors": {"1457A4": "125B5B"},
            "boxes_pt": {"10": [60, 164, 230, 110]},
            "labels": [{"text": "Additional evidence", "font_pt": 12,
                        "group_id": "1002", "box_pt": [60, 283, 175, 16]}],
            "omit": ["7"], "source": "Synthetic measurements"
        }
        self.spec["text"].pop("7")
        self.spec["text"]["3"] = {"text": "Wide title", "font_pt": 25}
        slide = self.build()
        self.assertEqual(slide.shapes.title.width.pt, 836)
        self.assertEqual(slide.shapes.title.text, "Wide title")
        self.assertEqual(sum(s.name == "Title band" for s in slide.shapes), 1)
        members = [s for s, groups, _ in walk(slide.shapes) if "Evidence A" in groups]
        self.assertTrue(any(s.has_text_frame and s.text == "Additional evidence" for s in members))
        self.assertFalse(any(s.shape_id == 7 for s in members))
        self.assertEqual(next(s for s in members if s.has_chart).left.pt, 60)
        self.assertLessEqual(next(s for s in slide.shapes if s.name == "Evidence A").left.pt, 60)
        self.assertEqual(check(self.out)["errors"], 0)

    def test_native_crop_preserves_original(self):
        Image.new("RGB", (400, 200), "green").save(self.dir / "test.png")
        self.spec["charts"]["10"] = {"image": "test.png", "crop_px": [200, 0, 200, 200]}
        self.spec["images"] = [{"image": "test.png", "box_pt": [5, 5, 100, 100], "fit": "cover"}]
        pictures = [s for s, _, _ in walk(self.build().shapes) if hasattr(s, "crop_left")]
        self.assertEqual(len(pictures), 2)
        self.assertAlmostEqual(pictures[0].crop_left, .5)
        self.assertAlmostEqual(pictures[1].crop_left, .25)
        self.assertAlmostEqual(pictures[1].crop_right, .25)
        for pic in pictures:
            self.assertEqual(pic.image.size, (400, 200))
            self.assertEqual(pic.height, pic.width)

    def test_reject_invalid_crop(self):
        Image.new("RGB", (100, 100)).save(self.dir / "small.png")
        self.spec["charts"]["10"] = {"image": "small.png", "crop_px": [50, 0, 90, 90]}
        with self.assertRaisesRegex(ValueError, "Invalid crop"):
            self.build()
        self.assertFalse(self.out.exists())

    def test_live_chart_labels_and_scales(self):
        self.spec["charts"]["10"].update(label_format="0.0", axis={"min": 0, "max": 150, "step": 30})
        chart = next(s.chart for s, _, _ in walk(self.build().shapes) if s.has_chart)
        self.assertEqual(chart.value_axis.maximum_scale, 150)
        self.assertEqual(chart.value_axis.major_unit, 30)
        self.assertTrue(chart.plots[0].data_labels.show_value)
        self.assertEqual(chart.plots[0].data_labels.number_format, "0.0")
        with ZipFile(BytesIO(chart.part.chart_workbook.xlsx_part.blob)) as book:
            self.assertIn(b"Microsoft YaHei", book.read("xl/styles.xml"))

    def test_reject_clipped_chart(self):
        self.spec["charts"]["10"]["axis"] = {"max": 80}
        with self.assertRaisesRegex(ValueError, "clip data"):
            self.build()
        self.assertFalse(self.out.exists())

    def test_reject_missing_column_baseline(self):
        self.spec["charts"]["17"]["axis"] = {"min": 0.2}
        with self.assertRaisesRegex(ValueError, "include zero"):
            self.build()

    def test_reject_conflicting_object_actions(self):
        self.spec["design"] = {"boxes_pt": {"7": [10, 15, 35, 25]}, "omit": ["7"]}
        self.spec["text"].pop("7")
        with self.assertRaisesRegex(ValueError, "move and omit"):
            self.build()

    def test_require_title(self):
        self.spec["design"] = {"omit": ["3"]}
        self.spec["text"].pop("3")
        with self.assertRaisesRegex(ValueError, "Cannot omit"):
            self.build()


if __name__ == "__main__":
    unittest.main()
