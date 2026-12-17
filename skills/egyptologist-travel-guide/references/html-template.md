# 固定 HTML 模板

照片识别的 HTML 阶段使用，初步聊天结论无需等待本模板。脚本依赖 Python 3 与 Pillow；HEIC 等格式的转换与检查见[现场工具](field-tools.md)。脚本执行 EXIF 方向归一化；区域坐标必须对应正向图像像素，而非带旋转标记的原始像素。不要手动旋转后保留旧 EXIF 方向。

运行：`python3 scripts/render_photo_report.py data.json upright.jpg report.html`（路径按当前环境调整）。

JSON 顶层必填：`title`、`summary`、`limits`、`date`、`version`、`regions`。可选 `background`、`sources`。

每个 region 必填：
- `id`：唯一 ASCII 标识，如 A1；位置编号不是阅读次序。
- `box`：正向母图的 `[left, top, right, bottom]` 像素坐标。
- `title`、`status`、`text`：本次标题、释读状态与正文（纯文本，换行保留）。
- 可选 `direction`：具体读序及已知／候选／未知状态；不要给图像对象强行加文字读序。
- 可选 `evidence`、`sources`：证据类别和来源。

sources 为 `{ "title": "来源标题", "url": "https://…" }` 数组；不是任意 HTML。转写、约定读音和未决问题放进 text。背景只填本次相关内容。详细任务的所有可见文字区均须列入，未开始与未释读分别标注。

模板提供全图热点、缩放／滚动／鼠标拖动、区域导航、相邻局部图与正文、可展开证据、完整静态正文。默认区域导航不表达确定读序；若需已确认读序箭头，在现有模板上按证据补充，不让箭头制作阻塞初步文字。核心内容内嵌，无后台或自动联网研究；外部来源链接需联网。

已有验证不能替代对新图片方向、区域位置、事实与来源的核对。维护模板时检查图片解码、正文转义、桌面／窄屏、区域导航和缩放；没有实际目标手机测试不声称手机已验证。

## 复核清单

在初读时另存 review.json，键为全部区域 ID，值为本区要核对的非空短语数组。例如两行中都出现神名，需要独立复查后接部分时，可记录

```json
{"L1":["神名","尊号"],"L2":["神名","尊号"],"C":["亲属"]}
```

`python scripts/render_photo_report.py data.json upright.jpg report.html --review review.json --log run.jsonl`

每区 text、evidence、status 必须有内容。每个短语要原样出现在该区的 text 或 evidence，其他区、标题和链接均不计。短语与报告使用相同语言。不要求指定答案，例如“神名后有两处残迹，尊号未读定”可保留未决。可同时启用 --check。区域增删、漏词或缺证据会中止替换，回看原图并处理差异后重试。不得为通过检查而插入无内容的词表。此功能只查漏写和错区，不能判断释读是否正确，也无法发现初读清单自身漏掉的字。

## Languages

Set `"lang": "fr"` in report JSON or override with `--lang fr`. The full package includes en, fr, es, pt, ar, zh-Hans and zh-Hant. Region tags such as pt-BR, ar-EG and zh-TW select the appropriate family. For missing resources, see [optional packs](language-packs.md). If omitted, standalone rendering uses English. For other languages write the content in the requested language and supply a translated `ui` object using keys from `assets/ui.json` (missing labels fall back to English). The renderer never sends text or images to a translation service. It only localizes controls and defaults. Author title, summary, limits, version, background, source descriptions and every region in the selected language. Keep review phrases in sync. Arabic text uses right-to-left layout while photo coordinates remain left-based. For in-page switching pass --alternate with each complete translation. See [multilingual reports and audio](en/reports.md).
