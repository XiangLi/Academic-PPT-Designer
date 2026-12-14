[![三项研究的六页 PPT 总览：中国旅游业投入产出效率、乡村旅游与乡村振兴、区域物流网络与运力优化](docs/images/six-slide-overview.jpg)](docs/images/six-slide-overview.jpg?raw=true)

**简体中文** · [English](README_EN.md)　·　[查看原图](docs/images/six-slide-overview.jpg?raw=true)　·　[15 套版式](academic-ppt-designer/assets/previews/overview.jpg)　·　[安装指南](#安装到-codex)　·　[MIT](LICENSE)

**Academic PPT Designer** 是一个 Codex Skill。它引导 Codex 从论文、图表或已有演示中提炼问题、核对依据、选择版式并填写页面计划。配套脚本把计划生成可编辑 PPTX。你也可以只下载上面的模板，直接在 PowerPoint 中修改。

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

## 生成一页加工参数对比图

下面的命令用[模拟加工数据](examples/single-slide/plan.json)生成一页 PPT，比较不同进给速度下的单件加工时间和表面粗糙度。[查看成品](examples/single-slide/demo.pptx) · [预览图片](examples/single-slide/preview.png)

```sh
python academic-ppt-designer/scripts/generate_pptx.py examples/single-slide/plan.json -o work/demo.pptx
python academic-ppt-designer/scripts/render_slides.py work/demo.pptx -o work/preview
python academic-ppt-designer/scripts/check_layout.py work/demo.pptx --render work/preview
```

- [Skill 入口](academic-ppt-designer/SKILL.md) · [提图、排版与检查](academic-ppt-designer/references/automation.md) · [版式索引](academic-ppt-designer/assets/layout-catalog.json)

## 自定义与贡献

调整配色、标题栏和图文位置时，先在页面计划里修改 `design`。新增版式时，请配套提交单页模板、预览图、版式说明和索引记录。报告排版问题时请附可公开的最小计划、渲染环境和截图。请勿提交未授权论文、原始访谈照片或私人文件路径。

```sh
python -m unittest discover -s tests
```

设置环境变量 `APD_RENDER_TEST=1` 可加入原生渲染测试。下一步计划验证更多渲染环境，并补充跨学科的公开示例。

## 许可

本项目代码、自制 PowerPoint 模板和自制示例采用 [MIT 许可](LICENSE)。请保留版权和许可声明。用户导入的论文、图片、字体与其他第三方材料遵循各自的授权条件。
