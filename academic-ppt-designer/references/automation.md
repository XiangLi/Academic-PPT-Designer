# 运行五个排版脚本

脚本只接受用户当前任务授权的本地文件。由模型提炼论文、选版和填写计划。脚本负责定位对象、替换内容、导出和检查。把计划、提取物与成品放在用户的工作目录下，避免写入安装目录。下例从 Skill 根目录执行，实际运行可把 `scripts` 和 `work` 换成各自绝对路径。输出使用新路径，已有同名文件或导出目录时改用新版本号。

## 环境

建议 Python 3.12。缺少依赖时用独立环境，并在同一解释器中运行 `python -m pip install -r requirements.txt`。依赖见[清单](../requirements.txt)。Windows 渲染使用桌面 PowerPoint 和 PowerShell，其他系统使用 PATH 上的 LibreOffice。可以通过 `--engine libreoffice` 或 `--engine powerpoint` 指定。

## 提取、定位与制订计划

```sh
python scripts/extract_figures.py paper.docx -o work/figures
python scripts/inspect_template.py 03 -o work/map.json --plan work/plan.json
```

- [提图](../scripts/extract_figures.py)按内容哈希去重，记录每次出现的位置。查看 `manifest.json` 并对照图注与原文核实。DOCX 读取正文与表格中嵌入的图片，图注仅为候选。PPTX 读取图片对象的原图及裁剪比例。PDF 默认提取嵌入位图，矢量图或多层图用 `--pages 2 4` 导出完整的第 2、4 页供定位。不会自动复原独立文字、绘图或复合图组。
- [检查模板](../scripts/inspect_template.py)支持编号或现有 PPTX 路径。只有编号可以生成空白计划。按 `map.json` 的 `groups`、`text` 和 `id` 找到语义与位置，`box_pt` 顺序为左、上、宽、高，单位为磅。用字符串形式的对象 ID 匹配当前模板，不能把对象名称末尾数字当成 ID。
- 计划顶层为 `{"slides":[…]}`，每页使用一个空白计划中的完整对象，多页按顺序合并。重复使用同一套版式时分别填值。页码随数组顺序确定。只把模型根据用户材料审阅后创建的计划交给脚本。

## 填写字段

| 字段 | 规则 |
|---|---|
| `layout` | 01–15 的版式编号。更换编号要重新获取对象表。 |
| `text` | 除明确移除的元素外，每个有字对象均须给出字符串，换行用 JSON 的 `\n`。有意清除次要标签时填空字符串。可用 `{"text":"阶段结论","font_pt":16}` 指定字号。标题不可为空。 |
| `charts` | 原生图表位置逐一填写下列三类对象之一。使用第一种时保留模板原有折线图或柱图类型。 |
| `images` | 额外图片列表，单项如 `{"image":"figures/figure-001.png","box_pct":[10,25,32,38]}`，分别为左、上、宽、高占整页的百分比。等比居中插入，先清出对应区域。 |
| `notes` | 需要的来源或讲稿。不填时清空模板用法及其旧备注。 |

图表字段的三种写法如下。数字只为说明格式。相对图片路径基于计划文件所在目录。

```json
{"categories":["A","B","C"],"series":[{"name":"响应时间（秒）","values":[1.2,2.3,1.9]}]}
```

```json
{"image":"figures/figure-001.png"}
```

```json
{"remove":true}
```

图表必须有 1–5 个系列，每组数值个数与分类一致。标签用字符串，数值用有限数字，不得用 0 填补缺失数据。类别轴等距，非等距自变量请使用原图或专门绘制数值轴图。同步修改图注、单位和支撑结论。`null` 表示未完成，生成器会拒绝。额外图片不能自动重排原图形。

## 高密度页面与图片适配

需要改动模板时，将可复现的调整写回页面计划。`design` 是每个幻灯片对象中的可选字段。原有计划可以直接运行。先读对象表中的 `id` 和 `box_pt`，以字符串 ID 定位。下例是版式 03 的一组可选设置，合并到该页，保留其他必填内容。

```json
{
  "design": {
    "title_band": {"top":"3186CE","bottom":"114C94","box_pt":[62,24,836,45]},
    "group_names": {"1002":"左侧实测结果","1003":"右侧对照结果"},
    "colors": {"EB7E33":"B95D18"},
    "omit": ["7","8","9"],
    "boxes_pt": {"10":[78,136,224,142]},
    "labels": [{"text":"研究范围","box_pt":[32,78,96,18],"font_pt":11,
                "color":"125B5B","fill":"E1F3ED","bold":true}],
    "source": "数据来源与统计口径"
  }
}
```

- 坐标均为左、上、宽、高。内置页面为 960 × 540 磅。`boxes_pt` 调整组内或组外单个对象。`omit` 移除多余文本和装饰，同时从 `text` 删除这些键。组合整体、标题和图表不能这样删除。移动标题带时只设 `title_band.box_pt`。
- `title_band` 使用渐变背景和原生标题。先压缩标题，再按需拉宽标题带。设置前确认顶部空间足够。`colors` 只替换模板页面与图表中明确指定的 RGB 色值。热图和带物理含义的图例不要换色。`text` 内单项支持 `{"text":"核心发现","font_pt":16,"color":"1457A4","bold":true}`。
- `labels` 为可编辑的单行文字或色块，`source` 在页面底部加入一行来源。标签和新增图片可用 `group_id` 归入模板已有组合。用 `group_names` 给已有组合改名，使用与新学科一致的名称。编辑后脚本重算组合边界。
- 图表槽位和新增图片都可用 `{"image":"figures/map.png","fit":"contain","crop_px":[40,20,800,450]}`。`crop_px` 从原始图像左上角起按像素指定区域，PowerPoint 仍保留完整图片。`contain` 等比完整显示选区，`cover` 再从中心裁满图框。新增图片用 `box_pt` 或 `box_pct` 指定位置，二选一。竖幅现场照先尝试图文并排。复合图先按分面裁出，保留原坐标、图例和单位。裁切不能用于隐去敏感内容。
- 图表可加 `"label_format":"0.000"` 让数据显示在点或柱上，避免再用文本框抄写一遍。`"axis":{"min":0,"max":1,"step":0.25}` 控制数值轴，默认自动。坐标范围必须容纳全部数据，柱图必须包含零。标签靠近图框上沿时增加轴上限或扩大图框。原数值 0.58 用 `0%` 显示为 58%，原数值 58 不可再直接套此格式。
- 这些位置由计划指定。脚本不自动推断照片主体，不判断箭头、图例与结论是否正确。审阅 PNG 后修改计划再生成，保留最终对应的计划和相对路径资源。

## 生成、渲染和检查

```sh
python scripts/generate_pptx.py work/plan.json -o work/report.pptx
python scripts/render_slides.py work/report.pptx -o work/render --width 1600
python scripts/check_layout.py work/report.pptx --render work/render -o work/check.json
```

1. [生成](../scripts/generate_pptx.py)只针对内置 15 套同源模板。保留主题、分组、标题布局，逐图更新独立工作簿。新增结构、调整箭头或美化外部演示时，用其他可用编辑工具在副本中先完成必要调整。不能把任意 PPTX 作为生成模板。
2. [渲染](../scripts/render_slides.py)输出逐页 PNG 与 `render.json`。PowerPoint 同时输出实际文字边界。报告按 PPTX 文件摘要绑定，修改文件后必须重新渲染。
3. [检查](../scripts/check_layout.py)读取对象边界、媒体及文字交叠、旧模板标记与图表工作簿状态。无实测边界时按字号与字符宽度估计。旋转、复杂遮罩、箭头压字、图表内部和科研含义须视觉复核。LibreOffice 的排版可能与 PowerPoint 有差异。
4. 查看 `errors`、`warnings`、`measured_text` 和逐项 `issues`。发现错误退出码为 2，`--strict` 也将警告视为失败。命令异常时先解决异常。对照[质量检查](quality-check.md)审阅所有页面，修正计划或原生对象后用新输出路径重新跑检查。不得把脚本通过等同于完成视觉审阅。
