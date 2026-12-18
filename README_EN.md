![leelee-PPTDesigner · 15 editable PowerPoint layouts for research](docs/images/cover-en.svg)

**English** · [简体中文](README.md)　｜　[Layouts](#15-research-layouts) · [Installation](#installation) · [Prompts](#example-prompts) · [Working example](#run-the-machining-example) · [FAQ](#frequently-asked-questions)

## leelee-PPTDesigner · PowerPoint layouts for academic presentations

**leelee-PPTDesigner** works with Codex, Claude Code, Antigravity and WorkBuddy for research talks, coursework and competitions. Attach a paper (PDF or Word), figures, field notes or an existing deck. Specify your audience, speaking time and slide count. The skill identifies the main finding on each slide, then decides what to compare side by side, which steps to show in sequence and what to leave in the speaker notes.

The 15 editable layouts cover economics, management, computational science, engineering, medicine, the humanities and social sciences. The three studies below show how the layout changes with the question.

[![Six slides on tourism efficiency, rural development and logistics planning](docs/images/six-slide-overview.jpg)](docs/images/six-slide-overview.jpg?raw=true)

[Full-size image](docs/images/six-slide-overview.jpg?raw=true) · [Download the project ZIP](https://github.com/XiangLi/leelee-PPTDesigner/archive/refs/heads/main.zip) · [All 15 layouts](leelee-pptdesigner/assets/previews/overview.jpg?raw=true)

### How to read the six-slide gallery

| Project | First slide | Second slide |
|---|---|---|
| Tourism efficiency | **03** pairs three years of average efficiency with counts. In 2021, 18 of 31 regions (58.1%) reached the frontier. | **10** aligns three measures for Hainan and Shandong. Hainan reached 1 for pure technical efficiency but only 0.388 for scale efficiency. Shandong came closer to the scale efficiency frontier. |
| Rural development | **01** connects interviews, dividends and employment to explain how residents benefit from guesthouses. | **07** pairs each observation with a proposed change across navigation, travel and dining. The grid keeps recommendations distinct from observed results. |
| Distribution planning | **05** places order locations and freight sensitivity beside a model that selects two depots at baseline rates. | **06** compares simulations with three, five and six trucks. The six-truck finding applies to the modeled demand and delivery conditions. |

The gallery shows how the layouts adapt to each study. To try an editable deck with source data, open the [machining example](examples/single-slide/demo.pptx). The gallery, example slides and detailed layout guides are in Chinese. You can request slides and speaker notes in English.

## Choose a workflow

| Starting point | First step | What you get |
|---|---|---|
| A template you like | Open a PPTX from the [layout table](#15-research-layouts) and save a copy | Editable text, shapes and groups without installing Python |
| A paper or figures | [Install the skill](#installation) and specify the audience and slide count with your materials | An editable deck, previews and optional speaker notes |
| Existing slides | Identify the pages to change and the objects to preserve | A revised copy for comparison with the original |
| Measurements that change often | Copy the [sample plan](examples/single-slide/plan.json) | A repeatable way to build, render and check the deck |

### From source material to slides

1. **Set the scope.** A lab meeting might focus on one unexpected result. A defense might need to explain why the method works. The default canvas is 16∶9. Asking for one slide keeps the output to one slide.
2. **Trace the evidence.** Keep figure numbers, page references, units, controls and experimental conditions. Separate reported results from calculations and untested hypotheses.
3. **Choose a structure.** Try 03 when several measures support one finding, 06 for a sequence and 10 for a comparison. You can also ask your agent to compare two or three layouts and explain what each would leave out.
4. **Build the deck.** Your agent prepares the plan. Python fills the selected templates. Native charts have embedded workbooks. Photos, micrographs and supplied chart images remain pictures.
5. **Review at presentation size.** Check labels, cropping, arrows, units and scientific claims. Request a timed script once the visual reading order is settled.

## 15 research layouts

[![Layouts 01 through 15, read left to right and top to bottom](leelee-pptdesigner/assets/previews/overview.jpg)](leelee-pptdesigner/assets/previews/overview.jpg?raw=true)

Select a layout name for its guide, **Preview** for a full-size image or **PPTX** for the template. The chart count refers to native charts already in the template. A zero means the page starts with shapes and text.

| Layout and guide | Question or task | Charts | Files |
|---|---|:---:|---|
| [01 · Two-sided evidence](leelee-pptdesigner/references/layouts/layout-01.md) | How do households and the village collective share returns from guesthouses? | 2 | [Preview](leelee-pptdesigner/assets/previews/layout-01.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-01.pptx) |
| [02 · Radial paths](leelee-pptdesigner/references/layouts/layout-02.md) | Which cost, schedule and performance limits constrain the same goal? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-02.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-02.pptx) |
| [03 · Central decision](leelee-pptdesigner/references/layouts/layout-03.md) | Which feed rate balances cycle time against surface quality? | 2 | [Preview](leelee-pptdesigner/assets/previews/layout-03.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-03.pptx) |
| [04 · Shared validation](leelee-pptdesigner/references/layouts/layout-04.md) | Can measured and simulated results use the same validation data? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-04.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-04.pptx) |
| [05 · Three-column diagnosis](leelee-pptdesigner/references/layouts/layout-05.md) | How do order locations and freight rates affect depot selection? | 2 | [Preview](leelee-pptdesigner/assets/previews/layout-05.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-05.pptx) |
| [06 · Stepped sequence](leelee-pptdesigner/references/layouts/layout-06.md) | At which step does a fleet of three to six trucks meet all demand? | 1 | [Preview](leelee-pptdesigner/assets/previews/layout-06.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-06.pptx) |
| [07 · Matrix](leelee-pptdesigner/references/layouts/layout-07.md) | Match observations to recommendations for navigation, travel and dining. | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-07.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-07.pptx) |
| [08 · Cross-scale links](leelee-pptdesigner/references/layouts/layout-08.md) | How can a specimen-level finding be checked on a full component? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-08.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-08.pptx) |
| [09 · Factor network](leelee-pptdesigner/references/layouts/layout-09.md) | Which factors are associated with the outcome in each setting? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-09.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-09.pptx) |
| [10 · Paired comparison](leelee-pptdesigner/references/layouts/layout-10.md) | Where do Hainan and Shandong differ on the same efficiency measures? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-10.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-10.pptx) |
| [11 · Parallel workstreams](leelee-pptdesigner/references/layouts/layout-11.md) | What does each team deliver at the shared milestones? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-11.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-11.pptx) |
| [12 · Layered dependencies](leelee-pptdesigner/references/layouts/layout-12.md) | How does an assumption inform an algorithm and its evaluation? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-12.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-12.pptx) |
| [13 · Feedback loop](leelee-pptdesigner/references/layouts/layout-13.md) | How does one round of errors change the next set of parameters? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-13.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-13.pptx) |
| [14 · Evidence synthesis](leelee-pptdesigner/references/layouts/layout-14.md) | How do sensor readings, field notes and model output inform one decision? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-14.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-14.pptx) |
| [15 · Coupled loops](leelee-pptdesigner/references/layouts/layout-15.md) | How do predictions guide the next experiment and new data recalibrate the model? | 0 | [Preview](leelee-pptdesigner/assets/previews/layout-15.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-15.pptx) |

Use 06 for a one-way sequence. Choose 13 when an earlier result changes a later input. Use 15 when a model and an experiment inform each other in both directions. If the evidence establishes only an association, consider 09.

[Selection criteria](leelee-pptdesigner/references/layout-selection.md) · [Machine-readable catalog](leelee-pptdesigner/assets/layout-catalog.json)

## Installation

[Download the leelee-PPTDesigner ZIP](https://github.com/XiangLi/leelee-PPTDesigner/archive/refs/heads/main.zip) and extract it, or clone the repository. Open the folder containing `README.md` and locate [`leelee-pptdesigner/`](leelee-pptdesigner/). The skill name and folder follow the lowercase naming rule in the [Agent Skills specification](https://agentskills.io/specification). Install the entire folder, including `SKILL.md`, `assets/`, `references/` and `scripts/`.

| Platform | Installation (`~` is your home directory) | Invoke in a new chat |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | Copy the skill folder into `~/.agents/skills/` | Type `$leelee-pptdesigner` |
| [Claude Code](https://code.claude.com/docs/en/skills) | Copy the skill folder into `~/.claude/skills/` | Type `/leelee-pptdesigner` |
| [Antigravity](https://antigravity.google/docs/skills/) | Copy the skill folder into `~/.gemini/config/skills/` | Type `/leelee-pptdesigner` in the App or CLI. In the IDE, mention the skill by name. |
| [WorkBuddy](https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills) | Zip just the `leelee-pptdesigner/` folder and import it via **Skills → Add Skill → Upload Skill** | Enable it under **Installed**, then type “Use leelee-pptdesigner” |

**To install from a terminal**, expand your platform below and run the commands for your operating system from the repository root. They preserve any existing installation. For WorkBuddy, follow the table above and upload only the skill ZIP.

<details>
<summary><strong>Codex</strong> · Install commands</summary>

**Windows · PowerShell**

```powershell
$skills = Join-Path $HOME '.agents/skills'
$target = Join-Path $skills 'leelee-pptdesigner'
if (Test-Path -LiteralPath $target) {
    Write-Output "Already installed at $target"
} else {
    New-Item -ItemType Directory -Force -Path $skills | Out-Null
    Copy-Item -LiteralPath './leelee-pptdesigner' -Destination $target -Recurse
}
```

**macOS / Linux**

```sh
skills="$HOME/.agents/skills"
target="$skills/leelee-pptdesigner"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Already installed at $target"
else
  mkdir -p "$skills" && cp -R ./leelee-pptdesigner "$target"
fi
```

</details>

<details>
<summary><strong>Claude Code</strong> · Install commands</summary>

**Windows · PowerShell**

```powershell
$skills = Join-Path $HOME '.claude/skills'
$target = Join-Path $skills 'leelee-pptdesigner'
if (Test-Path -LiteralPath $target) {
    Write-Output "Already installed at $target"
} else {
    New-Item -ItemType Directory -Force -Path $skills | Out-Null
    Copy-Item -LiteralPath './leelee-pptdesigner' -Destination $target -Recurse
}
```

**macOS / Linux**

```sh
skills="$HOME/.claude/skills"
target="$skills/leelee-pptdesigner"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Already installed at $target"
else
  mkdir -p "$skills" && cp -R ./leelee-pptdesigner "$target"
fi
```

</details>

<details>
<summary><strong>Antigravity</strong> · Install commands</summary>

**Windows · PowerShell**

```powershell
$skills = Join-Path $HOME '.gemini/config/skills'
$target = Join-Path $skills 'leelee-pptdesigner'
if (Test-Path -LiteralPath $target) {
    Write-Output "Already installed at $target"
} else {
    New-Item -ItemType Directory -Force -Path $skills | Out-Null
    Copy-Item -LiteralPath './leelee-pptdesigner' -Destination $target -Recurse
}
```

**macOS / Linux**

```sh
skills="$HOME/.gemini/config/skills"
target="$skills/leelee-pptdesigner"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Already installed at $target"
else
  mkdir -p "$skills" && cp -R ./leelee-pptdesigner "$target"
fi
```

</details>

<details>
<summary><strong>WorkBuddy</strong> · Package and import</summary>

1. In your file manager, compress the `leelee-pptdesigner` folder into `leelee-pptdesigner.zip`. If you have Python, you can also run the command below from the repository root.
2. In WorkBuddy, open **Skills → Add Skill → Upload Skill** and select the ZIP you just created.
3. Find `leelee-pptdesigner` under **Installed** and make sure it is enabled.

```sh
python -m zipfile -c leelee-pptdesigner.zip leelee-pptdesigner
```

</details>

### Check the installation

After copying the folder, look for `leelee-pptdesigner/SKILL.md` in the target directory. For example, Claude Code should find `~/.claude/skills/leelee-pptdesigner/SKILL.md`. In WorkBuddy, check that the skill is enabled under **Installed**.

Start a new chat, invoke the skill as shown in the table and send the following request. Browsing the bundled previews requires neither Python nor a rendering engine.

> Show me previews of layouts 03, 06 and 10. Give one sentence on the question each layout answers. Wait for my choice before building the deck.

### Prepare the Python environment

To generate a PPTX, run these commands from the repository root. We recommend Python 3.12. Configure your agent to run the scripts with the same interpreter you use to install dependencies.

```sh
python -m venv .venv
```

In Windows PowerShell, run `.\.venv\Scripts\Activate.ps1`. In macOS or Linux, run `source .venv/bin/activate`. Use `python3` to create the environment if needed.

```sh
python -m pip install -r leelee-pptdesigner/requirements.txt
```

Writing a PPTX does not require Office. PNG previews require desktop PowerPoint on Windows or LibreOffice on PATH. Only PowerPoint supplies measured text bounds. Review the rendered pages for font substitution, cropping and legibility.

## Example prompts

Invoke the skill using the [platform table](#installation), then attach the source material and specify the **audience, speaking time, slide count and evidence to preserve**. With only an abstract, ask your agent to identify missing evidence before drafting.

**Lab meeting · One result**

> Present this paper in one English slide for a 90-second lab update. Preserve the controls, units and uncertainty in Figure 3 and Table 2. Use the main finding as the title. Put page and figure references in the notes. Return an editable PPTX and a preview.

**Defense · Two complementary slides**

> Make two defense slides. Use 03 to show how two measurements support the main finding and 10 to compare treatment and control. Keep group colors consistent. Flag missing values and never substitute zeros. Write 45 seconds of speaker notes for each slide.

**Grant proposal · Choose a structure first**

> Show previews of two possible layouts for these three work packages. Explain which one emphasizes dependencies and which one shows parallel responsibilities. Distinguish planned work from results already obtained. Wait for my choice.

**Existing deck · Redesign selected pages**

> Revise only slides 4 and 5. Borrow the central structure and blue-orange palette from the screenshot. Keep equations, legends and citations. Save a copy and report which objects remain editable.

**Speaker notes only**

> Draft a 60-second script for this slide. Introduce the question, walk through the left and right charts, and end with the main limitation. Leave the file unchanged.

## Run the machining example

[![Layout 03 with machining time on the left and surface roughness on the right](examples/single-slide/preview.png)](examples/single-slide/demo.pptx)

[Complete plan](examples/single-slide/plan.json) · [Editable slide](examples/single-slide/demo.pptx) · [Full-size preview](examples/single-slide/preview.png?raw=true)

**Which feed rate minimizes machining time while meeting the surface finish requirement?** In this simulation, increasing the feed rate shortens the cycle but raises surface roughness. Start with the right chart to exclude rates above the 1.6 μm limit. Then compare the remaining times on the left.

| Feed rate (mm/min) | 40 | 60 | **80** | 100 | 120 |
|---|---:|---:|---:|---:|---:|
| Time (seconds per part) | 120 | 80 | **60** | 48 | 40 |
| Roughness Ra (μm) | 0.8 | 1.1 | **1.5** | 1.9 | 2.3 |
| Meets Ra ≤ 1.6 μm | Yes | Yes | **Yes** | No | No |

Of the five settings, **80 mm/min** is the fastest that meets the requirement. Tightening the limit to 1.2 μm changes the choice to **60 mm/min**. Try editing the limit and conclusion together in the sample plan.

Run these commands from the repository root. Use fresh output paths each time. The first command builds the deck. The other two render the slides and check the result.

```sh
python leelee-pptdesigner/scripts/generate_pptx.py examples/single-slide/plan.json -o work/demo.pptx
python leelee-pptdesigner/scripts/render_slides.py work/demo.pptx -o work/preview
python leelee-pptdesigner/scripts/check_layout.py work/demo.pptx --render work/preview -o work/check.json
```

Open the PNG files in `work/preview` and read `work/check.json`. Resolve errors first, then use the object IDs in `issues` to investigate warnings. `measured_text` counts text objects with measured bounds. Review figure legends, arrows, numerical claims and units even when the report is clean.

## Use your own data

<details>
<summary><strong>1. Extract figures from a PDF, Word file or presentation</strong></summary>

Replace the example filename with your source. The first command extracts embedded bitmaps. The second renders complete PDF pages 2 and 4 to preserve the context of vector drawings and composite figures.

```sh
python leelee-pptdesigner/scripts/extract_figures.py paper.pdf -o work/figures
python leelee-pptdesigner/scripts/extract_figures.py paper.pdf --pages 2 4 -o work/pages
```

The first command also accepts `.docx` and `.pptx`. Check `manifest.json` for image locations and repeated occurrences. Verify suggested Word captions against the original. Remove private material from source images before sharing. PowerPoint can retain cropped areas.

</details>

<details>
<summary><strong>2. Inspect a template and fill its plan</strong></summary>

```sh
python leelee-pptdesigner/scripts/inspect_template.py 03 -o work/map.json --plan work/plan.json
```

`map.json` lists IDs, positions and groups. Fill the blank `plan.json` using the [completed example](examples/single-slide/plan.json) as a guide. Inspect each new layout before mapping values to its objects.

| Field | What to enter |
|---|---|
| `layout` | A string from `"01"` to `"15"`. Put pages in order in the `slides` array. |
| `text` | Text keyed by object ID. In the sample, `"34"` holds the quality limit and `"37"` the conclusion. |
| `charts` | Chart `"10"` shows time and `"17"` shows roughness. Match each series length to the category count. You can also replace a chart with an image or remove it. |
| `images` | Image paths relative to the plan file. Position images in points or percentages of the page. |
| `design` | Optional settings for the title band, group names, colors, labels, source line and object positions. |
| `notes` | Source references, assumptions or a script for the presenter. |

Replace `examples/single-slide/plan.json` in the generation command with `work/plan.json`. Resolve every `null` field. Use an empty string to clear a secondary label and flag any missing measurements.

</details>

<details>
<summary><strong>3. Check the final deck and speaking time</strong></summary>

- Check group colors, units and acronyms across slides. Use **Edit Data** in PowerPoint to inspect a native chart.
- Render again after any edit. The report is tied to a particular PPTX by its file hash.
- Read the notes aloud. A 30-second explanation can cover the question, evidence and conclusion. With a minute, explain the comparison. With two, discuss limitations.

</details>

## Frequently asked questions

| Question | Answer |
|---|---|
| Can I work without PowerPoint? | You can build a PPTX without Office. To render with LibreOffice, put `soffice` on PATH and add `--engine libreoffice` to the render command. Check fonts on the presentation device. |
| Can I pass a paper straight to the generator? | Ask your agent to read the paper and fill the plan. The generator takes JSON. The extraction script collects images. |
| Can I use a university template? | Ask your agent to work on a copy. The inspection script lists objects in external decks. The generator fills the 15 bundled layouts. |
| Why can’t I edit the values in a chart? | Check whether it is a native chart or an image. With the original numeric table, you can rebuild an image as a native chart. |
| What if the text wraps differently on another computer? | Check font availability, shorten the title or widen the frame. Render again on the target system. |
| How do I update an installation? | Back up custom files, move the previous skill folder outside the search path and [install the new version](#installation). In WorkBuddy, uninstall the old version and upload the new package. |

## Further reading and contributions

The detailed guides below are in Chinese.

| Topic | Files |
|---|---|
| How the skill works | [Instructions](leelee-pptdesigner/SKILL.md) · [Content analysis](leelee-pptdesigner/references/content-analysis.md) · [Evidence structure](leelee-pptdesigner/references/logic-structure.md) |
| Presentation design | [Visual design](leelee-pptdesigner/references/visual-design.md) · [Typography](leelee-pptdesigner/references/typography.md) · [Figures](leelee-pptdesigner/references/figure-processing.md) |
| Review and delivery | [Script options](leelee-pptdesigner/references/automation.md) · [Quality checks](leelee-pptdesigner/references/quality-check.md) · [Speaker notes](leelee-pptdesigner/references/speaker-notes.md) |

To [report an issue](https://github.com/XiangLi/leelee-PPTDesigner/issues), include a minimal plan with private data removed, the rendering environment and a screenshot. A new layout should include a one-slide template, preview, guide and catalog entry. Keep private manuscripts, interview photos and personal file paths out of public issues.

```sh
python -m unittest discover -s tests
```

Set `APD_RENDER_TEST=1` to include the rendering test.

## License

The code, original PowerPoint templates and original examples use the [MIT License](LICENSE). Retain the copyright and permission notices. Third-party papers, images and fonts retain their own terms.
