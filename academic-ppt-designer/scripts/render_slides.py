"""Export a PPTX to numbered PNGs with PowerPoint or LibreOffice."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image
from pptx import Presentation

from inspect_template import read_json, write_json

# The PowerPoint process can be shared with the user's other windows.
# Open read-only without a window and close only our own presentation.
POWERPOINT = r"""
$ErrorActionPreference = 'Stop'
$rows = New-Object 'System.Collections.Generic.List[object]'
function Read-TextBounds($item, $page) {
    if ($item.Type -eq 6) {
        foreach ($child in $item.GroupItems) { Read-TextBounds $child $page }
    } elseif ($item.HasTextFrame -and $item.TextFrame.HasText) {
        $r = $item.TextFrame.TextRange
        $rows.Add([ordered]@{
            page=$page; id=[string]$item.Id
            bounds_pt=@($r.BoundLeft, $r.BoundTop, $r.BoundWidth, $r.BoundHeight)
        })
    }
}
$app = New-Object -ComObject PowerPoint.Application
$deck = $app.Presentations.Open($env:APD_SRC, -1, 0, 0)
try {
    foreach ($s in $deck.Slides) {
        $page = $s.SlideIndex
        $file = Join-Path $env:APD_DIR ('slide-{0:D3}.png' -f $page)
        $s.Export($file, 'PNG', [int]$env:APD_W, [int]$env:APD_H)
        foreach ($item in $s.Shapes) { Read-TextBounds $item $page }
    }
    $json = ConvertTo-Json -Depth 6 -InputObject $rows.ToArray() -Compress
    [IO.File]::WriteAllText((Join-Path $env:APD_DIR 'bounds.json'), $json)
} finally { $deck.Close() }
"""


def fingerprint(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def powerpoint(source, target, width, height):
    shell = shutil.which("powershell.exe") or shutil.which("pwsh.exe")
    if not shell:
        raise RuntimeError("PowerPoint rendering needs Windows PowerShell and PowerPoint")
    env = dict(os.environ, APD_SRC=str(source), APD_DIR=str(target),
               APD_W=str(width), APD_H=str(height))
    subprocess.run([shell, "-NoProfile", "-NonInteractive", "-Command", POWERPOINT],
                   env=env, check=True, timeout=240)
    result = read_json(target / "bounds.json")
    (target / "bounds.json").unlink()
    return result or []


def libreoffice(source, target, width, height):
    import pypdfium2 as pdfium
    office = shutil.which("soffice") or shutil.which("libreoffice")
    if not office:
        raise RuntimeError("Add soffice to PATH or select PowerPoint on Windows")
    with TemporaryDirectory() as tmp:
        profile = (Path(tmp) / "profile").as_uri()
        subprocess.run([office, f"-env:UserInstallation={profile}", "--headless",
                        "--convert-to", "pdf", "--outdir", tmp, str(source)],
                       check=True, timeout=240)
        with pdfium.PdfDocument(str(Path(tmp) / (source.stem + ".pdf"))) as pdf:
            for n in range(len(pdf)):
                page = pdf[n]
                try:
                    bmp = page.render(scale=width / page.get_width())
                    bmp.to_pil().resize((width, height)).save(target / f"slide-{n+1:03}.png")
                finally:
                    page.close()
    return []


def render(source, output, engine="auto", width=1600):
    source, output = Path(source).resolve(), Path(output).resolve()
    if source.suffix.lower() != ".pptx" or not 320 <= width <= 7680:
        raise ValueError("Use a PPTX file and width between 320 and 7680 pixels")
    if output.exists():
        raise FileExistsError(f"Choose a new render directory: {output}")
    deck = Presentation(source)
    height = round(width * deck.slide_height / deck.slide_width)
    count = len(deck.slides)
    digest = fingerprint(source)
    output.parent.mkdir(parents=True, exist_ok=True)
    if engine == "auto":
        engine = "powerpoint" if os.name == "nt" else "libreoffice"
    with TemporaryDirectory(dir=output.parent) as tmp:
        work = Path(tmp) / "rendered"
        work.mkdir()
        fn = {"powerpoint": powerpoint, "libreoffice": libreoffice}[engine]
        bounds = fn(source, work, width, height)
        for i in range(1, count + 1):
            with Image.open(work / f"slide-{i:03}.png") as im:
                if im.size != (width, height):
                    raise ValueError(f"Unexpected size on slide {i}")
                im.verify()
        if len(list(work.glob("*.png"))) != count or fingerprint(source) != digest:
            raise ValueError("Slide count or input changed during rendering")
        write_json(dict(engine=engine, sha256=digest, slides=count, size_px=[width, height],
                        text_bounds=bounds), work / "render.json")
        work.rename(output)
    return count


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--engine", choices=["auto", "powerpoint", "libreoffice"], default="auto")
    ap.add_argument("--width", default=1600, type=int)
    args = ap.parse_args()
    print(f"{render(args.source, args.output, args.engine, args.width)} slide(s) in {args.output}")
