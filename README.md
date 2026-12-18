![leelee-PPTDesigner｜从论文到可编辑的科研汇报 · 15 套科研版式](docs/images/cover.png)

**简体中文** · [English](README_EN.md)　｜　[选版式](#15-套科研版式) · [安装](#安装) · [复制提示词](#可直接使用的提示词) · [运行示例](#用一页实验数据跑通流程) · [常见问题](#常见问题)

## leelee-PPTDesigner · 科研学术 PPT 智能排版助手

**leelee-PPTDesigner** 适用于 Codex、Claude Code、Antigravity 和 WorkBuddy，可用于科研汇报、课程作业和学科竞赛。上传论文（PDF 或 Word）、实验图表、调研记录或已有幻灯片，再说明听众、汇报时长和页数。它会先提炼每页的核心结论，再安排哪些证据并排比较、哪些步骤依次展开、哪些细节留到演讲者备注。

15 套可编辑版式覆盖经管实证、计算科学、理工医学和人文社科等场景。下面用三组研究案例展示同一项目如何随问题切换版式。

[![六页科研 PPT 总览。三组案例分别呈现旅游业效率分析、乡村旅游调研和物流运力优化](docs/images/six-slide-overview.jpg)](docs/images/six-slide-overview.jpg?raw=true)

[放大查看六页总览](docs/images/six-slide-overview.jpg?raw=true)　·　[下载完整项目 ZIP](https://github.com/XiangLi/leelee-PPTDesigner/archive/refs/heads/main.zip)　·　[查看 15 套版式大图](leelee-pptdesigner/assets/previews/overview.jpg?raw=true)

### 拆解上面的六页示例

| 研究项目 | 第一页怎么讲 | 第二页为什么换版式 |
|---|---|---|
| 经管实证 · 中国旅游业效率 | **03** 把三年平均效率和达标地区数放在中心模型两侧。2021 年有 18 个地区达到前沿，占 31 个地区的 58.1%。 | **10** 让海南、山东共用三行指标。海南的纯技术效率为 1，规模效率为 0.388。山东则更接近规模效率前沿。 |
| 人文社科 · 乡村旅游 | **01** 用民宿经营机制串起访谈、分红和就业数据，解释村民怎样参与并获益。 | **07** 把找路、通行、用餐分成三列，逐列对齐现场观察和改进建议，避免把待验证的建议写成成效。 |
| 物流优化 · 配送网络 | **05** 将订单分布和费率敏感性放在选址模型两侧，解释基准运价下为什么选两个分拣中心。 | **06** 依次展示 3、5、6 辆卡车的仿真结果，把“6 辆车满足需求”限定在图中的订单与配送条件下。 |

总览用于展示构图和叙事顺序。想亲手修改一份完整的演示，可打开[加工参数示例 PPTX](examples/single-slide/demo.pptx)，在 PowerPoint 里编辑两张图表的数据。

## 选择使用方式

| 你现在有什么 | 从哪里开始 | 可以得到什么 |
|---|---|---|
| 想直接套用一张模板 | 在[版式表](#15-套科研版式)点 PPTX，下载后另存为副本 | 一张可改文字、形状和分组的幻灯片，无需安装 Python |
| 一篇论文或一组图表 | [安装 Skill](#安装)，上传材料并指定听众和页数 | 可编辑的 PPTX、逐页预览，以及按需编写的讲稿 |
| 已有答辩稿，只想调整几页 | 指定页码、必须保留的对象和目标风格 | 在副本中重排指定页，保留原稿供核对 |
| 有一组会反复更新的数据 | 从[可运行示例](#用一页实验数据跑通流程)复制页面计划 | 可反复生成的 PPTX、预览图和检查报告 |

### 从材料到幻灯片

1. **确定听众要记住的一句话。** 组会可以突出一个异常结果，答辩可以解释方法为何有效，申请书可以突出尚待解决的问题。新建演示默认采用 16∶9。指定只做一页时，只交付这一页。
2. **给证据找出处。** 保留图号、页码、指标单位、对照组和试验条件。把论文结论、根据数据换算出的数值、尚未验证的假设分开标注。只有截图时，优先使用清晰原图，读不准的数字留待确认。
3. **按关系选版。** 多个指标指向同一个判断时试 03，展示先后步骤时试 06，比较两个对象时试 10。也可以让助手先给两三种候选，说明每种方案要压缩什么。
4. **生成可编辑页面。** 助手整理文字、数据、图片和来源，脚本按对象编号填入模板。原生图表带独立工作簿，照片和论文原图保留为图片。显微照片中的标尺、地图和复杂图例要随原图保留。
5. **按真实放映效果复核。** 逐页检查标题、坐标单位、图片裁切、文字溢出和箭头方向。需要汇报稿时，再按最终画面上的阅读顺序写入备注。

## 15 套科研版式

[![15 套版式，按编号从左到右、从上到下排列](leelee-pptdesigner/assets/previews/overview.jpg)](leelee-pptdesigner/assets/previews/overview.jpg?raw=true)

点击**版式名**查看布局说明，点**预览**查看单页大图，点 **PPTX** 打开模板下载页。表中的数字是模板自带的原生图表数量。没有预置图表的版式适合用形状和文字组织关系，也可以插入论文原图。

| 版式与说明 | 适合回答的问题 | 图表数 | 文件 |
|---|---|:---:|---|
| [01 · 青蓝酒红中轴对称分栏](leelee-pptdesigner/references/layouts/layout-01.md) | 村民、村集体各自怎样从民宿经营中获益？ | 2 | [预览](leelee-pptdesigner/assets/previews/layout-01.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-01.pptx) |
| [02 · 藏蓝浅蓝环形辐射](leelee-pptdesigner/references/layouts/layout-02.md) | 围绕一个目标，成本、工期和性能各有哪些约束？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-02.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-02.pptx) |
| [03 · 渐变蓝橙中心聚合](leelee-pptdesigner/references/layouts/layout-03.md) | 提高进给速度后，哪一档兼顾加工效率和表面质量？ | 2 | [预览](leelee-pptdesigner/assets/previews/layout-03.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-03.pptx) |
| [04 · 靛蓝红心多环联动](leelee-pptdesigner/references/layouts/layout-04.md) | 实验和仿真能否用同一组观测值验证？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-04.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-04.pptx) |
| [05 · 蓝橙三栏双向汇聚](leelee-pptdesigner/references/layouts/layout-05.md) | 订单分布与运价变化分别怎样影响仓库选址？ | 2 | [预览](leelee-pptdesigner/assets/previews/layout-05.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-05.pptx) |
| [06 · 深蓝浅紫阶梯递进](leelee-pptdesigner/references/layouts/layout-06.md) | 从 3 辆车增至 6 辆车，在哪一步满足了全部需求？ | 1 | [预览](leelee-pptdesigner/assets/previews/layout-06.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-06.pptx) |
| [07 · 蓝紫青绿矩阵分区](leelee-pptdesigner/references/layouts/layout-07.md) | 沿找路、通行、用餐三个环节，逐项对应观察与建议。 | 0 | [预览](leelee-pptdesigner/assets/previews/layout-07.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-07.pptx) |
| [08 · 亮蓝金黄菱形放射](leelee-pptdesigner/references/layouts/layout-08.md) | 材料试样上的发现，如何在构件尺度复核？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-08.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-08.pptx) |
| [09 · 靛蓝红绿多色环形网络](leelee-pptdesigner/references/layouts/layout-09.md) | 在不同环境条件下，哪些因素与观测结果相关？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-09.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-09.pptx) |
| [10 · 蓝绿红双柱对照](leelee-pptdesigner/references/layouts/layout-10.md) | 按同一组效率指标，海南和山东的短板有何不同？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-10.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-10.pptx) |
| [11 · 青绿紫蓝横带分层](leelee-pptdesigner/references/layouts/layout-11.md) | 课题组各自交付什么，哪些节点需要共同验收？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-11.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-11.pptx) |
| [12 · 蓝绿红立体透视分层](leelee-pptdesigner/references/layouts/layout-12.md) | 理论假设如何落实为算法，又用什么指标检验？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-12.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-12.pptx) |
| [13 · 墨绿紫红循环箭头](leelee-pptdesigner/references/layouts/layout-13.md) | 上一轮的误差如何决定下一轮的参数调整？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-13.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-13.pptx) |
| [14 · 深蓝红箭头多路汇聚](leelee-pptdesigner/references/layouts/layout-14.md) | 传感器、现场记录与模型输出如何合成一次判断？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-14.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-14.pptx) |
| [15 · 紫红双环对称联动](leelee-pptdesigner/references/layouts/layout-15.md) | 模型如何指导下一次试验，新数据又如何校准模型？ | 0 | [预览](leelee-pptdesigner/assets/previews/layout-15.png) · [PPTX](leelee-pptdesigner/assets/templates/layout-15.pptx) |

**选择容易混淆的版式时**，先检查箭头的含义。一次性流程用 06。只有前一轮结果会改变下一轮输入时才用 13。实验与模型双向修正才适合 15。仅看到因素之间存在关联时，用 09 更稳妥。

[选版规则与评分方法](leelee-pptdesigner/references/layout-selection.md) · [版式索引 JSON](leelee-pptdesigner/assets/layout-catalog.json)

## 安装

[下载 leelee-PPTDesigner ZIP](https://github.com/XiangLi/leelee-PPTDesigner/archive/refs/heads/main.zip) 并解压，或克隆仓库。打开含有 `README.md` 的根目录，找到 [`leelee-pptdesigner/`](leelee-pptdesigner/)。技能名和目录名按 [Agent Skills 规范](https://agentskills.io/specification)使用小写。请保留文件夹中的 `SKILL.md`、`assets/`、`references/` 和 `scripts/`。

| 平台 | 安装方式（`~` 表示用户主目录） | 在新会话中调用 |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | 将整个技能文件夹复制到 `~/.agents/skills/` | 输入 `$leelee-pptdesigner` |
| [Claude Code](https://code.claude.com/docs/en/skills) | 将整个技能文件夹复制到 `~/.claude/skills/` | 输入 `/leelee-pptdesigner` |
| [Antigravity](https://antigravity.google/docs/skills/) | 将整个技能文件夹复制到 `~/.gemini/config/skills/` | 在 App 或 CLI 输入 `/leelee-pptdesigner`，在 IDE 中直接说出技能名 |
| [WorkBuddy](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) | 单独压缩 `leelee-pptdesigner/` 文件夹，通过「技能 → 添加技能 → 上传技能」导入 ZIP | 在「已安装」中启用，然后输入「使用 leelee-pptdesigner」 |

**使用命令安装**时，展开对应平台，在仓库根目录运行适合你系统的命令。复制命令会保留已有的同名目录。WorkBuddy 用户按表格操作即可，上传时请选择技能包，避免上传整个仓库。

<details>
<summary><strong>Codex</strong> · 安装命令</summary>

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
<summary><strong>Claude Code</strong> · 安装命令</summary>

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
<summary><strong>Antigravity</strong> · 安装命令</summary>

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
<summary><strong>WorkBuddy</strong> · 打包与导入</summary>

1. 在文件管理器中选中 `leelee-pptdesigner` 文件夹，将它压缩为 `leelee-pptdesigner.zip`。如果已安装 Python，也可以在仓库根目录运行下方命令。
2. 在 WorkBuddy 的「技能」页选择「添加技能 → 上传技能」，上传刚生成的 ZIP。
3. 在「已安装」中找到 `leelee-pptdesigner`，确认已启用。

```sh
python -m zipfile -c leelee-pptdesigner.zip leelee-pptdesigner
```

</details>

### 确认安装

复制安装后，检查目标目录中是否有 `leelee-pptdesigner/SKILL.md`。例如，Claude Code 应能找到 `~/.claude/skills/leelee-pptdesigner/SKILL.md`。使用 WorkBuddy 时，检查「已安装」列表中的技能开关。

新建会话，按上表调用技能，接着发送下面的请求。浏览内置预览无需安装 Python 或渲染器。

> 展示版式 03、06 和 10 的预览，用一句话说明每套版式适合回答什么问题。等我选定后再制作 PPT。

### 配置生成环境

需要生成 PPTX 时，在仓库根目录运行以下命令。建议使用 Python 3.12。先创建虚拟环境，再按操作系统激活。让助手运行脚本时也使用这个虚拟环境的解释器。

```sh
python -m venv .venv
```

Windows PowerShell 运行 `.\.venv\Scripts\Activate.ps1`。macOS 或 Linux 运行 `source .venv/bin/activate`。系统只有 `python3` 时，创建环境的命令用 `python3`。

```sh
python -m pip install -r leelee-pptdesigner/requirements.txt
```

生成 PPTX 无需安装 Office。导出图片需要 Windows 桌面版 PowerPoint，或可在命令行运行的 LibreOffice。PowerPoint 还能测量文字实际边界。其他环境会估算文字范围，需人工看图复核。

## 可直接使用的提示词

按[安装表](#安装)调用技能后，附上材料，说明**给谁讲、讲几分钟、需要几页、哪些内容必须保留**。如果只有摘要，也可以先让助手标出缺少的证据。

**组会 · 只做一页**

> 阅读附件论文。给熟悉本领域的课题组做一页中文结果汇报，限时 90 秒。保留图 3 和表 2 的单位、对照组与误差范围。标题写最重要的发现，备注标出页码和图号。只输出一页可编辑 PPTX 和预览图。

**答辩 · 两页递进**

> 做两页答辩 PPT。第一页用 03 说明两个指标如何支持主要结论，第二页用 10 对比实验组和对照组。两页中同一组别用同一种颜色。缺少的数值不要补零。每页写 45 秒的演讲者备注。

**基金申请 · 先选方案**

> 根据研究目标和三项任务推荐两种技术路线图。给我看预览，并指出哪套更突出任务依赖，哪套更适合展示并行分工。把计划开展的工作与已有成果分开。等我选定后再制作。

**已有稿件 · 按参考图重排**

> 只改附件中的第 4、5 页。参考截图的中轴结构和蓝橙配色，保留原稿公式、图例和数据来源。另存为副本，说明哪些对象仍能在 PowerPoint 中编辑，哪些需要保留原图。

**讲稿 · 不改页面**

> 为当前页写一段 60 秒讲稿。先说明研究问题，再引导听众看左右两张图，最后用一句话说明结论的适用条件。只给讲稿，不修改 PPT。

## 用一页实验数据跑通流程

[![版式 03 加工参数示例，左图比较加工时间，右图比较表面粗糙度](examples/single-slide/preview.png)](examples/single-slide/demo.pptx)

[查看完整计划](examples/single-slide/plan.json) · [下载可编辑 PPTX](examples/single-slide/demo.pptx) · [查看大图](examples/single-slide/preview.png?raw=true)

**怎样在满足质量约束的前提下缩短加工时间？** 这组模拟数据中，进给速度越快，时间越短，表面粗糙度也越高。先看右图排除超过 1.6 μm 的两档，再从左图比较剩下三档的加工时间。

| 进给速度（mm/min） | 40 | 60 | **80** | 100 | 120 |
|---|---:|---:|---:|---:|---:|
| 加工时间（秒/件） | 120 | 80 | **60** | 48 | 40 |
| 粗糙度 Ra（μm） | 0.8 | 1.1 | **1.5** | 1.9 | 2.3 |
| 满足 Ra ≤ 1.6 μm | 是 | 是 | **是** | 否 | 否 |

在这五档中，**80 mm/min** 是满足质量要求时耗时最短的一档。若将上限改为 1.2 μm，结论就要改成 **60 mm/min**。可以用这个变化练习同步更新图表、约束文字和结论。

从仓库根目录运行。第一条命令生成 PPTX，后两条依次导出预览和检查报告。已有同名文件时换用新路径。

```sh
python leelee-pptdesigner/scripts/generate_pptx.py examples/single-slide/plan.json -o work/demo.pptx
python leelee-pptdesigner/scripts/render_slides.py work/demo.pptx -o work/preview
python leelee-pptdesigner/scripts/check_layout.py work/demo.pptx --render work/preview -o work/check.json
```

在 `work/preview` 查看每一页 PNG，再打开 `work/check.json`。先排查 `errors`，再按 `issues` 里的对象编号检查警告。`measured_text` 记录实际测量过的文字对象数量。即使报告没有错误，也要人工核对图例、箭头、研究结论和单位。

## 换成自己的研究数据

<details>
<summary><strong>第一步 · 从 PDF、Word 或 PPT 中取图</strong></summary>

把示例文件名换成自己的文件。第一条命令提取 PDF 内嵌位图，第二条导出完整的第 2、4 页，适合查看矢量图和组合图。

```sh
python leelee-pptdesigner/scripts/extract_figures.py paper.pdf -o work/figures
python leelee-pptdesigner/scripts/extract_figures.py paper.pdf --pages 2 4 -o work/pages
```

第一条命令也可传入 `.docx` 或 `.pptx`。导出目录里的 `manifest.json` 记录图片来源和重复出现的位置。Word 图注是候选文字，使用前请对照原文。裁切后 PowerPoint 可能仍保留完整图片，公开分享前应先处理原文件里的隐私信息。

</details>

<details>
<summary><strong>第二步 · 查看对象编号，填写页面计划</strong></summary>

```sh
python leelee-pptdesigner/scripts/inspect_template.py 03 -o work/map.json --plan work/plan.json
```

`map.json` 记录模板对象的编号、位置和所属组合。`plan.json` 是空白计划，可对照[已填好的 03 示例](examples/single-slide/plan.json)逐项填写。更换版式后需要重新取得对象表。

| 字段 | 怎么填 |
|---|---|
| `layout` | 使用 `"01"` 到 `"15"` 的字符串编号。多页按顺序放入 `slides` 数组。 |
| `text` | 按对象 ID 填写文字。03 示例中，`"34"` 是质量要求，`"37"` 是结论。 |
| `charts` | 03 示例中，`"10"` 是加工时间，`"17"` 是粗糙度。每组数值个数须与分类数相同。也可换成原图或移除槽位。 |
| `images` | 图片路径相对于计划文件。可以按整页百分比定位，或用磅指定左、上、宽、高。 |
| `design` | 可选。调整标题带、分组名、色值、标签、底部来源或对象位置。 |
| `notes` | 记录图号、数据来源、适用条件或逐页讲稿。 |

填完后将生成命令里的 `examples/single-slide/plan.json` 换成 `work/plan.json`。请先处理所有未填的 `null`。有意留空的次要标签可填空字符串。缺少原始测量值时保留原图或注明缺失。

</details>

<details>
<summary><strong>第三步 · 复核多页成品和汇报稿</strong></summary>

- 检查同组数据的颜色、单位、缩写和量纲是否跨页一致。原生图表可在 PowerPoint 的“编辑数据”中复核。
- 重新生成后使用新的预览目录。检查工具会核对演示文件摘要，避免拿旧图检查新稿。
- 讲稿按读图顺序试讲。30 秒保留问题、证据和结论，1 分钟补充方法与对照条件，2 分钟可再解释局限。

</details>

## 常见问题

| 问题 | 处理方式 |
|---|---|
| 没有 PowerPoint 能用吗？ | 可先生成 PPTX。安装 LibreOffice 并让系统能找到 `soffice` 后，可在渲染命令末尾加 `--engine libreoffice`。交付前建议再用放映设备检查字体。 |
| 能把 PDF 直接传给生成脚本吗？ | 先让助手读论文、选图并填写计划。`generate_pptx.py` 的输入是 JSON。提图脚本只负责提取素材。 |
| 能用自己的学校模板吗？ | 可让助手在原稿副本中编辑。`inspect_template.py` 能列出外部 PPTX 对象，自动填充脚本支持仓库配套的 15 套模板。 |
| 图表为什么不能编辑数值？ | 先确认选中的是原生图表还是图片。若只有截图，提供原始数表后再重建图表。 |
| 文字溢出或中文换行异常怎么办？ | 先核对字体，再缩短标题、拆分长标签或扩大文字框。重新渲染后检查同一页。 |
| 怎么更新已安装的 Skill？ | 先备份自定义文件，将旧技能目录移出技能搜索路径，再按[安装步骤](#安装)复制新版。WorkBuddy 用户可卸载旧版后重新上传。 |

## 深入了解与贡献

| 想了解什么 | 项目文件 |
|---|---|
| Skill 如何工作 | [入口说明](leelee-pptdesigner/SKILL.md) · [科研内容提炼](leelee-pptdesigner/references/content-analysis.md) · [证据关系](leelee-pptdesigner/references/logic-structure.md) |
| 怎样改配色和排版 | [视觉设计](leelee-pptdesigner/references/visual-design.md) · [文字排版](leelee-pptdesigner/references/typography.md) · [图表处理](leelee-pptdesigner/references/figure-processing.md) |
| 怎样检查和交付 | [脚本完整参数](leelee-pptdesigner/references/automation.md) · [质量检查](leelee-pptdesigner/references/quality-check.md) · [讲稿规则](leelee-pptdesigner/references/speaker-notes.md) |

欢迎[反馈排版问题](https://github.com/XiangLi/leelee-PPTDesigner/issues)或贡献新版式。复现问题时请附脱敏计划、渲染环境和截图。新增版式时请一并提交单页模板、预览图、版式说明和索引条目。请勿上传未获授权的论文、访谈照片或私人路径。

```sh
python -m unittest discover -s tests
```

设置环境变量 `APD_RENDER_TEST=1` 可加入实际渲染测试。

## 许可

本项目代码、自制 PowerPoint 模板和自制示例采用 [MIT 许可](LICENSE)。请保留版权和许可声明。论文、照片、字体及其他第三方材料遵循各自的授权条件。
