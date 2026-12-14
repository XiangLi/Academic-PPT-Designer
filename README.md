[![三项研究的六页 PPT 总览：中国旅游业投入产出效率、乡村旅游与乡村振兴、区域物流网络与运力优化](docs/images/six-slide-overview.jpg)](docs/images/six-slide-overview.jpg?raw=true)

**简体中文** · [English](README_EN.md)　·　[查看原图](docs/images/six-slide-overview.jpg?raw=true)　·　[15 套版式](academic-ppt-designer/assets/previews/overview.jpg)　·　[安装指南](#安装到-codex)　·　[MIT](LICENSE)

**Academic PPT Designer** 是一个 Codex Skill。它引导 Codex 从论文、图表或已有演示中提炼问题、核对依据、选择版式并填写页面计划。配套脚本把计划生成可编辑 PPTX。你也可以只下载上面的模板，直接在 PowerPoint 中修改。

## 五页示例 · 如何选择冷却水流量？

[![哪一档冷却水流量既能控制温度又能降低泵功率？](examples/cooling/page-1.png)](examples/cooling/showcase.pptx)

**五档流量，哪一档更省电？** 在这组模拟数据中，三档流量满足 70 °C 的温度上限。6 L/min 时水泵功率最低，比 8 L/min 低 22 W。[下载可编辑的五页 PowerPoint](examples/cooling/showcase.pptx)。

| 06 · 如何筛选工况 | 10 · 多降 4 °C 要付出多少功率 |
|:---:|:---:|
| [![从试验设计到选择流量](examples/cooling/page-2.png)](examples/cooling/showcase.pptx) | [![比较 6 和 8 L/min 两档流量](examples/cooling/page-3.png)](examples/cooling/showcase.pptx) |
| **13 · 如何复核温度余量** | **15 · 怎样用实测结果修正模型** |
| [![重复试验方案](examples/cooling/page-4.png)](examples/cooling/showcase.pptx) | [![实验与模型双向验证](examples/cooling/page-5.png)](examples/cooling/showcase.pptx) |

前 3 页分析模拟读数，后 2 页给出待开展的验证方案。 [五页生成计划](examples/cooling/showcase.json) · [英文单页](examples/cooling/english.pptx)

## 同一份实验记录，排版前后

| 原始文字稿 | 版式 03 · 两组证据支持一个选择 |
|:---:|:---:|
| [![文字版试验记录](examples/cooling/before.png)](examples/cooling/before.pptx) | [![温度和功率图表](examples/cooling/page-1.png)](examples/cooling/showcase.pptx) |

原稿把流量、温度和功率分别写在三行里。读者得自己把第几个数对上。改版后，两张图用相同的横轴，左侧筛温度，右侧比功率。标题直接给出选择。两张图都能在 PowerPoint 里编辑数据。

## 15 套科研版式

[![15 套可编辑科研版式总览](academic-ppt-designer/assets/previews/overview.jpg)](academic-ppt-designer/references/layout-selection.md)

| 要回答的问题 | 推荐版式 · 点击编号打开 PPTX |
|---|---|
| 哪些证据共同支持一个结论？ | [01](academic-ppt-designer/assets/templates/layout-01.pptx) · [02](academic-ppt-designer/assets/templates/layout-02.pptx) · [03](academic-ppt-designer/assets/templates/layout-03.pptx) · [05](academic-ppt-designer/assets/templates/layout-05.pptx) · [08](academic-ppt-designer/assets/templates/layout-08.pptx) · [14](academic-ppt-designer/assets/templates/layout-14.pptx) |
| 不同方法或对象的差异在哪里？ | [04](academic-ppt-designer/assets/templates/layout-04.pptx) · [07](academic-ppt-designer/assets/templates/layout-07.pptx) · [10](academic-ppt-designer/assets/templates/layout-10.pptx) · [15](academic-ppt-designer/assets/templates/layout-15.pptx) |
| 研究步骤与阶段成果如何衔接？ | [06](academic-ppt-designer/assets/templates/layout-06.pptx) · [11](academic-ppt-designer/assets/templates/layout-11.pptx) · [12](academic-ppt-designer/assets/templates/layout-12.pptx) |
| 因素如何关联，结果如何反馈？ | [09](academic-ppt-designer/assets/templates/layout-09.pptx) · [13](academic-ppt-designer/assets/templates/layout-13.pptx) |

## 安装到 Codex

下载仓库 ZIP 并解压，或克隆仓库。以下命令都从含有本文件的项目根目录运行。复制的是包含 `SKILL.md` 的子目录。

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

以上命令使用 [Codex 用户级技能目录](https://developers.openai.com/codex/skills/)，检测到同名安装时会保留旧版。若技能列表未更新，重新启动 Codex。

### 配置生成环境

建议使用 Python 3.12。先创建虚拟环境，再按操作系统激活。后续运行脚本时使用同一个解释器。

```sh
python -m venv .venv
```

Windows PowerShell 运行 `.\.venv\Scripts\Activate.ps1`。macOS 或 Linux 运行 `source .venv/bin/activate`。系统只有 `python3` 时，创建环境的命令用 `python3`。

```sh
python -m pip install -r academic-ppt-designer/requirements.txt
```

生成 PPTX 无需安装 Office。导出图片需要 Windows 桌面版 PowerPoint，或可在命令行运行的 LibreOffice。PowerPoint 还能测量文字实际边界。其他环境会估算文字范围，需人工看图复核。

## 给 Codex 的提示词

> 使用 $academic-ppt-designer，阅读我上传的论文。推荐三种适合一页汇报的构图，分别说明能突出什么。先给预览，等我选择。

> 使用 $academic-ppt-designer 做两页中文 PPT。第一页用版式 03 解释研究机制，第二页用版式 10 比较结果。请用原文数据，在备注中注明图表编号。

## 复现冷却水流量示例

下面的命令从已填写的 JSON 计划生成五页演示。脚本不会自行解读论文。再次运行时请换用新的输出文件名和预览目录。

```sh
python academic-ppt-designer/scripts/generate_pptx.py examples/cooling/showcase.json -o work/demo.pptx
python academic-ppt-designer/scripts/render_slides.py work/demo.pptx -o work/preview
python academic-ppt-designer/scripts/check_layout.py work/demo.pptx --render work/preview
```

要调整数据，修改计划里的 `charts`，同时更新相关标题、结论和备注。命令行会随数据更新图表标签，页面论点需要重新核对。

- [单页加工参数案例](examples/single-slide/demo.pptx) · [JSON](examples/single-slide/plan.json)
- [Skill 入口](academic-ppt-designer/SKILL.md) · [提图、排版与检查](academic-ppt-designer/references/automation.md) · [版式索引](academic-ppt-designer/assets/layout-catalog.json)

## 自定义与贡献

调整配色、标题栏和图文位置时，先在页面计划里修改 `design`。新增版式时，请配套提交单页模板、预览图、版式说明和索引记录。报告排版问题时请附可公开的最小计划、渲染环境和截图。请勿提交未授权论文、原始访谈照片或私人文件路径。

```sh
python -m unittest discover -s tests
```

设置环境变量 `APD_RENDER_TEST=1` 可加入原生渲染测试。下一步计划验证更多渲染环境，并补充跨学科的公开示例。

## 许可

本项目代码、自制 PowerPoint 模板和自制示例采用 [MIT 许可](LICENSE)。请保留版权和许可声明。用户导入的论文、图片、字体与其他第三方材料遵循各自的授权条件。
