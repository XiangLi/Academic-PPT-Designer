![Academic PPT Designer](docs/images/banner-en.png)

**English** · [简体中文](README_ZH.md)　·　[Five-slide demo · 中文](examples/cooling/showcase.pptx)　·　[All layouts](academic-ppt-designer/assets/previews/overview.jpg)　·　[MIT](LICENSE)

[![Finding the lowest-power flow setting that keeps peak temperature under 70 °C](examples/cooling/english.png)](examples/cooling/english.pptx)

**Which flow setting uses the least power?** In this simulation, three settings meet the 70 °C limit. At 6 L/min, the pump draws 22 W less than at 8 L/min. Select the slide to open the editable [English example](examples/cooling/english.pptx).

| 06 · Screen the settings | 10 · Compare two operating points |
|:---:|:---:|
| [![Four steps from test conditions to operating point](examples/cooling/page-2.png)](examples/cooling/showcase.pptx) | [![Compare 6 and 8 L/min](examples/cooling/page-3.png)](examples/cooling/showcase.pptx) |
| **13 · Repeat the measurements** | **15 · Calibrate and validate the model** |
| [![Proposed repeat-test loop](examples/cooling/page-4.png)](examples/cooling/showcase.pptx) | [![Proposed model validation](examples/cooling/page-5.png)](examples/cooling/showcase.pptx) |

The five-slide Chinese deck presents simulated readings on pages 1–3 and proposes follow-up tests on pages 4–5. [Deck plan](examples/cooling/showcase.json) · [English plan](examples/cooling/english.json)

## From lab notes to a decision

| Text-only slide · 中文 | Layout 03 · Two charts, one choice |
|:---:|:---:|
| [![Original notes](examples/cooling/before.png)](examples/cooling/before.pptx) | [![Temperature and power comparison](examples/cooling/page-1.png)](examples/cooling/showcase.pptx) |

The draft lists flow, temperature and power in separate sentences. Matching the readings takes work. The redesigned slide aligns the two charts by flow rate. The left chart shows which settings meet the temperature limit. The right chart compares their power draw. Both charts have editable, embedded workbooks.

## 15 research layouts

[![Contact sheet of all 15 layouts](academic-ppt-designer/assets/previews/overview.jpg)](academic-ppt-designer/references/layout-selection.md)

| Question | Open a PPTX by layout number |
|---|---|
| How do multiple inputs support a finding? | [01](academic-ppt-designer/assets/templates/layout-01.pptx) · [02](academic-ppt-designer/assets/templates/layout-02.pptx) · [03](academic-ppt-designer/assets/templates/layout-03.pptx) · [05](academic-ppt-designer/assets/templates/layout-05.pptx) · [08](academic-ppt-designer/assets/templates/layout-08.pptx) · [14](academic-ppt-designer/assets/templates/layout-14.pptx) |
| Where do methods or groups differ? | [04](academic-ppt-designer/assets/templates/layout-04.pptx) · [07](academic-ppt-designer/assets/templates/layout-07.pptx) · [10](academic-ppt-designer/assets/templates/layout-10.pptx) · [15](academic-ppt-designer/assets/templates/layout-15.pptx) |
| How do the stages fit together? | [06](academic-ppt-designer/assets/templates/layout-06.pptx) · [11](academic-ppt-designer/assets/templates/layout-11.pptx) · [12](academic-ppt-designer/assets/templates/layout-12.pptx) |
| How do interactions and feedback work? | [09](academic-ppt-designer/assets/templates/layout-09.pptx) · [13](academic-ppt-designer/assets/templates/layout-13.pptx) |

**Academic PPT Designer** is a Codex skill for turning papers, figures and existing slides into research presentations. Codex selects evidence and fills a slide plan. Python scripts turn the plan into an editable PPTX. You can also open the templates directly in PowerPoint. The skill instructions and detailed layout guides are in Chinese.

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

## Reproduce the example

The commands below build a deck from a completed JSON plan. The command-line scripts expect structured input. Use new paths on subsequent runs to protect existing output.

```sh
python academic-ppt-designer/scripts/generate_pptx.py examples/cooling/english.json -o work/demo.pptx
python academic-ppt-designer/scripts/render_slides.py work/demo.pptx -o work/preview
python academic-ppt-designer/scripts/check_layout.py work/demo.pptx --render work/preview
```

To change the data, edit `charts` and revise the corresponding titles, conclusions and notes. Chart labels update with the values. Verify the narrative separately.

- [Single-slide machining example](examples/single-slide/demo.pptx) · [JSON](examples/single-slide/plan.json)
- [Skill instructions](academic-ppt-designer/SKILL.md) · [Script guide · 中文](academic-ppt-designer/references/automation.md) · [Layout catalog](academic-ppt-designer/assets/layout-catalog.json)

## Customization and contributions

Use `design` in a slide plan to change the palette, title band or object positions. For new layouts, include a one-slide template, preview, layout guide and catalog entry. To report a layout issue, share a minimal reproducible plan, rendering environment and screenshot. Remove private data and obtain permission for any third-party material.

```sh
python -m unittest discover -s tests
```

Set `APD_RENDER_TEST=1` to include the rendering test. Planned work includes testing additional rendering environments and adding public examples from more disciplines.

## License

The code, original PowerPoint templates and original examples are distributed under the [MIT License](LICENSE). Retain the copyright and permission notices. Papers, images, fonts and other third-party materials retain their own terms.
