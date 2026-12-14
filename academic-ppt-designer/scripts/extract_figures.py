"""Extract embedded DOCX, PPTX or PDF images into a new directory, with source locations."""
import argparse
import hashlib
import io
import re
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from inspect_template import walk, write_json


def word_images(path):
    from docx import Document
    from docx.oxml.ns import qn

    doc = Document(path)
    paragraphs = doc.element.body.xpath(".//w:p")
    lines = ["".join(node.xpath(".//w:t/text()")).strip() for node in paragraphs]
    for i, paragraph in enumerate(paragraphs):
        refs = paragraph.xpath(".//a:blip/@r:embed")
        refs += [n.get(qn("r:id")) for n in paragraph.iter(
            "{urn:schemas-microsoft-com:vml}imagedata")]
        for rid in refs:
            if not rid or rid not in doc.part.rels or doc.part.rels[rid].is_external:
                continue
            part = doc.part.related_parts[rid]
            candidates = lines[i:i + 4] + lines[max(0, i - 1):i]
            caption = next((s for s in candidates if re.match(
                r"^(?:fig(?:ure)?s?\.?|图)\s*[\d一二三四五六七八九十A-Z]", s, re.I)), "")
            yield part.blob, Path(str(part.partname)).suffix, {
                "paragraph": i + 1, "part": str(part.partname),
                "caption_candidate": caption[:500]}


def slide_images(path):
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE

    for i, slide in enumerate(Presentation(path).slides, 1):
        for s, parents, box in walk(slide.shapes):
            if s.shape_type == MSO_SHAPE_TYPE.PICTURE:
                img = s.image
                yield img.blob, "." + img.ext, dict(slide=i, shape_id=s.shape_id,
                    groups=parents, box_pt=box, crop_ltrb=[s.crop_left, s.crop_top,
                                                        s.crop_right, s.crop_bottom])


def pdf_images(path, pages):
    if pages:
        import pypdfium2 as pdfium
        with pdfium.PdfDocument(str(path)) as doc:
            for n in dict.fromkeys(pages):
                if n < 1 or n > len(doc):
                    raise ValueError(f"Page {n} out of range")
                page = doc[n - 1]
                try:
                    out = io.BytesIO()
                    page.render(scale=2.5).to_pil().save(out, format="PNG")
                    yield out.getvalue(), ".png", dict(page=n, kind="full-page")
                finally:
                    page.close()
    else:
        from pypdf import PdfReader
        with path.open("rb") as stream:
            for n, page in enumerate(PdfReader(stream).pages, 1):
                for j, obj in enumerate(page.images, 1):
                    yield obj.data, Path(obj.name).suffix, dict(page=n, image=j)


def extract(source, dest, pages=None):
    source, dest = Path(source), Path(dest)
    if dest.exists():
        raise FileExistsError(f"Choose a new directory: {dest}")
    kind = source.suffix.lower()
    if pages and kind != ".pdf":
        raise ValueError("--pages is only available for PDF files")
    if kind == ".pdf":
        stream = pdf_images(source, pages)
    elif kind in (".docx", ".pptx"):
        stream = (word_images if kind == ".docx" else slide_images)(source)
    else:
        raise ValueError("Supported: .docx, .pptx, .pdf")
    dest.parent.mkdir(parents=True, exist_ok=True)
    files = {}
    with TemporaryDirectory(dir=dest.parent) as tmp:
        work = Path(tmp) / "images"
        work.mkdir()
        for blob, suffix, loc in stream:
            digest = hashlib.sha256(blob).hexdigest()
            if digest not in files:
                suffix = suffix.lower() if re.fullmatch(r"\.[a-zA-Z0-9]{1,6}", suffix) else ".bin"
                name = f"figure-{len(files) + 1:03}{suffix}"
                size = None
                try:
                    with Image.open(io.BytesIO(blob)) as im:
                        size = im.size
                except (OSError, ValueError):
                    pass  # Preserve vector media even if Pillow cannot decode it.
                (work / name).write_bytes(blob)
                files[digest] = dict(file=name, sha256=digest, pixels=size, locations=[])
            files[digest]["locations"].append(loc)
        write_json(dict(source=source.name, images=list(files.values())), work / "manifest.json")
        work.rename(dest)
    return len(files)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--pages", type=int, nargs="+", help="Render complete PDF pages (1-based)")
    args = ap.parse_args()
    print(f"{extract(args.source, args.output, args.pages)} image(s) in {args.output}")
