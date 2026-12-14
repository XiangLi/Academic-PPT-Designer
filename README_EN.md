[![Six research slides on tourism efficiency, rural development and logistics network design](docs/images/six-slide-overview.jpg)](docs/images/six-slide-overview.jpg?raw=true)

**English** · [简体中文](README.md)　·　[Full-size image](docs/images/six-slide-overview.jpg?raw=true)　·　[15 layouts](academic-ppt-designer/assets/previews/overview.jpg)　·　[Installation](#install-in-codex)　·　[MIT](LICENSE)

**Academic PPT Designer** is a Codex skill for turning papers, figures and existing slides into research presentations. Codex selects evidence and fills a slide plan. Python scripts turn the plan into an editable PPTX. You can also open the templates directly in PowerPoint. The skill instructions and detailed layout guides are in Chinese.

## 15 research layouts

[![Contact sheet of all 15 layouts](academic-ppt-designer/assets/previews/overview.jpg)](academic-ppt-designer/references/layout-selection.md)

| Question | Open a PPTX by layout number |
|---|---|
| How do multiple inputs support a finding? | [01](academic-ppt-designer/assets/templates/layout-01.pptx) · [02](academic-ppt-designer/assets/templates/layout-02.pptx) · [03](academic-ppt-designer/assets/templates/layout-03.pptx) · [05](academic-ppt-designer/assets/templates/layout-05.pptx) · [08](academic-ppt-designer/assets/templates/layout-08.pptx) · [14](academic-ppt-designer/assets/templates/layout-14.pptx) |
| Where do methods or groups differ? | [04](academic-ppt-designer/assets/templates/layout-04.pptx) · [07](academic-ppt-designer/assets/templates/layout-07.pptx) · [10](academic-ppt-designer/assets/templates/layout-10.pptx) · [15](academic-ppt-designer/assets/templates/layout-15.pptx) |
| How do the stages fit together? | [06](academic-ppt-designer/assets/templates/layout-06.pptx) · [11](academic-ppt-designer/assets/templates/layout-11.pptx) · [12](academic-ppt-designer/assets/templates/layout-12.pptx) |
| How do interactions and feedback work? | [09](academic-ppt-designer/assets/templates/layout-09.pptx) · [13](academic-ppt-designer/assets/templates/layout-13.pptx) |

## Install in Codex

Download and extract the repository ZIP or clone the repository. Run the commands below from the directory containing this README. Copy the subdirectory that contains `SKILL.md`.

**Windows · PowerShell**

```powershell
$skills = Join-Path $HOME '.agents/skills'
$target = Join-Path $skills 'academic-ppt-designer'
if (Test-Path -LiteralPath $target) { throw "Already installed at $target" }
New-Item -ItemType Directory -Force -Path $skills | Out-Null
Copy-Item -LiteralPath './academic-ppt-designer' -Destination $target -Recurse
```

**macOS / Linux**

```sh
mkdir -p "$HOME/.agents/skills"
target="$HOME/.agents/skills/academic-ppt-designer"
if [ -e "$target" ]; then
  echo "Already installed at $target"
else
  cp -R academic-ppt-designer "$target"
fi
```

These commands use the [Codex user skill directory](https://developers.openai.com/codex/skills/) and leave any existing installation intact. Restart Codex if the skill does not appear.

### Prepare the Python environment

Use Python 3.12 and keep the same interpreter for dependency installation and script execution.

```sh
python -m venv .venv
```

In Windows PowerShell, run `.\.venv\Scripts\Activate.ps1`. In macOS or Linux, run `source .venv/bin/activate`. Use `python3` to create the environment if needed.

```sh
python -m pip install -r academic-ppt-designer/requirements.txt
```

Writing a PPTX does not require Office. PNG previews require desktop PowerPoint on Windows or LibreOffice on PATH. Only PowerPoint supplies measured text bounds. Review the rendered pages for font substitution, cropping and legibility.

## Example prompts

> Use $academic-ppt-designer to suggest three single-slide layouts for my paper. Explain what each would emphasize. Show previews and wait for my choice.

> Use $academic-ppt-designer to make two slides in English. Use layout 03 for the mechanism and 10 for the comparison. Keep original units and cite figure numbers in speaker notes.

## Generate a machining comparison slide

This example uses [simulated data](examples/single-slide/plan.json) to compare machining time and surface roughness at different feed rates. [Open the editable slide](examples/single-slide/demo.pptx) · [Preview](examples/single-slide/preview.png)

```sh
python academic-ppt-designer/scripts/generate_pptx.py examples/single-slide/plan.json -o work/demo.pptx
python academic-ppt-designer/scripts/render_slides.py work/demo.pptx -o work/preview
python academic-ppt-designer/scripts/check_layout.py work/demo.pptx --render work/preview
```

- [Skill instructions](academic-ppt-designer/SKILL.md) · [Script guide · 中文](academic-ppt-designer/references/automation.md) · [Layout catalog](academic-ppt-designer/assets/layout-catalog.json)

## Customization and contributions

Use `design` in a slide plan to change the palette, title band or object positions. For new layouts, include a one-slide template, preview, layout guide and catalog entry. To report a layout issue, share a minimal reproducible plan, rendering environment and screenshot. Remove private data and obtain permission for any third-party material.

```sh
python -m unittest discover -s tests
```

Set `APD_RENDER_TEST=1` to include the rendering test. Planned work includes testing additional rendering environments and adding public examples from more disciplines.

## License

The code, original PowerPoint templates and original examples are distributed under the [MIT License](LICENSE). Retain the copyright and permission notices. Papers, images, fonts and other third-party materials retain their own terms.
