# Egyptologist Travel Guide · 埃及学旅行向导

面向中文旅行者的 Codex 技能。拍下一块石碑、神庙浮雕或展签，先了解画面中能可靠读出的内容，再对照照片分区查看证据、释义和未解问题。

Chinese-language Egyptology guide for Codex. Includes local reference notes, a hieroglyph Unicode inspector and a self-contained HTML report generator. [English setup](#english-setup)

## 怎么使用

安装后，在支持图片的会话中附上照片，并试着这样问。

> $egyptologist-travel-guide 这块碑在说什么？先告诉我有把握的内容，再做一份分区图解。

> 这个王名圈能确认是哪位法老吗？请把能看清的符号和推断分开。

> 我在卡纳克神庙，只有两分钟，请只告诉我眼前最值得看的三个细节，不用生成文件。

默认用中文，照片任务优先给出可靠的初步判断，再在同一轮中核验。交互式 HTML 支持缩放、区域跳转和展开证据。需要逐行翻译或 PDF 时请明确提出。静态 HTML 可离线查看内嵌内容，外链需联网。修订后重新打开最新文件，已下载的旧副本不会自动更新。

## 安装

1. 下载仓库 ZIP 并解压，找到 [skills/egyptologist-travel-guide](skills/egyptologist-travel-guide)，或直接解压独立技能包。
2. 将含有 SKILL.md 的整个 egyptologist-travel-guide 目录放进个人目录 `~/.agents/skills/`，或项目的 `.agents/skills/`。已安装旧版时先备份并替换，避免同名多份。详见 [OpenAI 技能文档](https://developers.openai.com/codex/skills/)。
3. 在 Codex 中新开会话，输入 `$egyptologist-travel-guide` 选择技能。如果找不到，检查是否多套了一层目录，再重启客户端。

macOS / Linux 在解压后的仓库根目录运行以下命令可完成首次复制。

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/egyptologist-travel-guide" && cp -R skills/egyptologist-travel-guide "$HOME/.agents/skills/"
```

Windows PowerShell 首次安装可运行

```powershell
$Root = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $Root | Out-Null
if (-not (Test-Path (Join-Path $Root 'egyptologist-travel-guide'))) {
    Copy-Item -Recurse -Path skills/egyptologist-travel-guide -Destination $Root
}
```

## 可选工具和演示

纯文字问答及查阅[离线资料](skills/egyptologist-travel-guide/references/offline-index.md)无需安装依赖。识图依赖宿主的视觉能力，核验当前开放时间等信息需要联网。安装本地技能不会自动同步到手机。手机可以用浏览器打开已传到设备的完整 HTML。

生成图解需要在执行脚本的 Python 环境中安装 Pillow。推荐 Python 3.11 或更高，以下命令在仓库根目录执行。独立安装包可从技能目录直接安装 requirements.txt。使用虚拟环境时，请告知助手解释器位置。

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r skills/egyptologist-travel-guide/requirements.txt
python tools/demo.py
python -m unittest discover -s tests -v
```

Windows 使用 `.venv\Scripts\Activate.ps1` 激活环境。打开 `dist/demo/report.html` 试点两个图形，配套 data.json 可作为[报告数据示例](skills/egyptologist-travel-guide/references/html-template.md)。演示不需要私人照片或模型调用。

- HEIC 可改装 requirements-heic.txt 或使用系统 heif-convert。遇到多图容器或不支持的编码时请导出单张 JPEG/PNG。
- 自动浏览器检查可选。在仓库根目录使用 Node.js 22，运行 `npm install --no-save playwright`、`npx playwright install chromium`，然后运行 `python tools/demo.py --check`。只检查本地可信模板。
- [现场工具](skills/egyptologist-travel-guide/references/field-tools.md)提供图片准备、批量裁切及分步计时示例。脚本自动记录自身用时，聊天发送和外部检索需另记时间点。

## 准确性和隐私

- 可以查阅[识读方法](skills/egyptologist-travel-guide/references/hieroglyph-method.md)与[资料来源](skills/egyptologist-travel-guide/references/sources-and-verification.md)。这套工具不能独立完成圣书体 OCR。类例无法证明当前文物身份，教学转写和现代约定读音也有局限。
- 图片处理脚本在本机执行。模型服务、联网检索及上传行为受所用客户端和服务配置影响。生成的 HTML **内嵌照片与局部图**，请先检查人脸、展签、位置和版权。不要将私人照片、日志或报告提交到公开仓库。
- 欢迎提交纠错建议，请注明区域、可核验的出版物或馆藏链接以及不确定性。仅提供有权再分发的材料。修改后运行上面的测试并参考[识读案例](skills/egyptologist-travel-guide/references/regression-cases.md)。自动化测试只验证工具行为，不能证明译文正确。

## English setup

Copy `skills/egyptologist-travel-guide` into `~/.agents/skills/` or a project's `.agents/skills/`. Start a new Codex session and invoke `$egyptologist-travel-guide`. Chinese is the default language. Ask for English explanations if preferred. For reports, install the skill's requirements.txt in the Python environment used by Codex. Run `python tools/demo.py` from this repository for a synthetic example. Reports embed your photos. Review before sharing.

## License

[MIT](LICENSE) applies to original code and documentation. External publications, museum images, linked databases and user photos retain their respective rights.

## 2026.12.17.2 更新

- 修复计时 CSV 中阶段耗时全为零的问题。已有 JSONL 可直接[重新汇总](skills/egyptologist-travel-guide/references/field-tools.md)。
- 加入[铭文逐区复核](skills/egyptologist-travel-guide/references/reading-review.md)，区分重复公式、不同尊号与未读部分。
- 最终图解可用 [--review 清单](skills/egyptologist-travel-guide/references/html-template.md#复核清单) 检查漏区、漏词和缺失证据。旧版不带清单的命令仍可运行。
