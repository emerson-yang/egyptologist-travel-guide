# Egyptologist Travel Guide · 埃及学旅行向导

[English](#english) · [中文](#chinese) · [Language packs / 语言包](skills/egyptologist-travel-guide/references/language-packs.md) · [MIT](LICENSE)

**Explore ancient Egypt in your language.** Ask about a temple, examine a cartouche, or compare an inscription with evidence in a zoomable photo report.

**用熟悉的语言探索古埃及。** 了解神庙、辨认王名圈，或在可缩放的照片图解中对照铭文和释读依据。

| Language / 语言 | Try asking / 示例 |
|---|---|
| English | Explain this relief in English. Show me what is uncertain. |
| Français | Explique cette inscription en français et indique les passages incertains. |
| Español | ¿Qué dice esta estela? Prepara un informe en español. |
| Português | Explica este relevo em português e indica o que ainda é incerto. |
| العربية | اشرح هذا النقش بالعربية ووضّح الأجزاء غير المؤكدة. |
| 简体中文 | 请用简体中文解读这块碑，标出还不能确定的地方。 |
| 繁體中文 | 請用繁體中文解讀這段銘文，並附上局部圖解。 |

## English

### Start here

1. Download the repository ZIP or a standalone package. Copy the entire [egyptologist-travel-guide](skills/egyptologist-travel-guide) directory containing SKILL.md into `~/.agents/skills/` for personal use or `.agents/skills/` in a project. Back up an older version before replacing it. See [OpenAI skill documentation](https://developers.openai.com/codex/skills/).
2. Open a new Codex session and type `$egyptologist-travel-guide`. Attach a photo if the client supports vision. If the skill is missing, check for nested folders or duplicate installs and restart the client.
3. Choose a language in your message. You can ask for “English chat, French report” or change languages later. Without a preference, the guide follows your question or recent conversation. For an image alone with no context, it offers choices and starts in English if no language is selected.

### What you get

A reliable preliminary reading when possible, then a self-contained HTML report with photo details, region navigation, evidence and open questions. Ask for text only, line-by-line analysis or PDF if preferred. Reopen the latest file for revisions. A downloaded report has no background service or live translator. Local installation does not install the skill on your phone. Transfer the complete HTML to read it in a browser.

### Full or Lite

- **Full** includes the seven interface variants above for offline use. Arabic uses right-to-left text while photos stay in their original orientation.
- **Lite** includes English and both Chinese variants. For French, Spanish, Portuguese or Arabic, install only the desired JSON pack. See [commands below](#commands). A GitHub download requires an actual public repository with the matching version tag. An offline file works without GitHub.
- The assistant writes the content. The renderer changes interface labels only. Other languages can use custom labels or English controls. Chat does not need a language pack.

### Requirements and privacy

Text guidance and the [local reference index](skills/egyptologist-travel-guide/references/offline-index.md) need no Python packages. The reference notes are primarily in Chinese. Photo interpretation requires a vision-capable host. Live information needs web access. Use Python 3.11+ with Pillow for reports. HEIC decoding and automated browser tests are optional. See [setup](#commands).

Local scripts process images on your device. Your AI client may process uploads remotely. Reports embed the photo and details. Check faces, locations and reuse rights before sharing. A language download sends a request for a versioned JSON file to GitHub, without photos or report content.

### Quality and contributions

The [reading workflow](skills/egyptologist-travel-guide/references/reading-review.md) checks repeated formulas and uncertain titles. A checklist can flag omissions but cannot establish an accurate translation. Review [sources](skills/egyptologist-travel-guide/references/sources-and-verification.md) before citing a reading. To suggest a correction, include the region, evidence and publication or museum link. Share only material you may redistribute. Run tests and check the [regression cases](skills/egyptologist-travel-guide/references/regression-cases.md) before contributing.

<a id="chinese"></a>
## 中文

### 安装与使用

1. 下载仓库 ZIP 或独立安装包，解压后将包含 SKILL.md 的整个 [egyptologist-travel-guide](skills/egyptologist-travel-guide) 目录放进个人目录 `~/.agents/skills/` 或项目的 `.agents/skills/`。更新前备份旧版。可参考 [OpenAI 技能文档](https://developers.openai.com/codex/skills/)。
2. 在 Codex 新会话中输入 `$egyptologist-travel-guide`，支持视觉的客户端可附照片。找不到时检查目录嵌套、重复安装并重启客户端。
3. 直接指定语言，例如“用中文讲解、法语出报告”，也可以中途切换。未指定时跟随提问或近期对话语言。首次只发照片且没有语言线索时会提供选项，未选择时先用英文。

### 交付内容

证据充分时先给出初步判断，再提供可离线打开的交互式 HTML，包含局部照片、区域导航、证据和未决问题。可以明确要求只给文字、逐行翻译或 PDF。更新后重新打开最新文件。下载的报告没有后台服务或实时翻译功能。本机安装不会自动同步到手机，完整 HTML 可传到手机浏览器查看。

### 完整版与精简版

- **完整版**内置上表七种界面版本，可离线使用。阿拉伯语从右向左排版，照片和标注方位保持不变。
- **精简版**内置英语及简繁中文。法语、西班牙语、葡萄牙语、阿拉伯语可分别[按需安装](#commands)。从 GitHub 下载需要已公开且包含对应版本标签的仓库。也可以离线安装 JSON。
- 正文由助手按要求撰写，渲染器负责界面文字。其他语言可提供自定义标签，未提供的控件使用英文。多语言聊天无需安装语言包。

### 运行条件与隐私

纯文字讲解和查阅[本地资料](skills/egyptologist-travel-guide/references/offline-index.md)无需 Python 依赖，内部资料以中文为主。识图需要支持视觉的客户端，实时信息需要联网。建议使用 Python 3.11 以上版本和 Pillow 生成报告，HEIC 解码和浏览器自动检查可选。见[下方命令](#commands)。

本地脚本在设备上处理图片，AI 客户端可能远程处理上传内容。报告含照片和局部图，分享前请检查人脸、地点和授权。语言包下载只向 GitHub 请求对应版本的 JSON，不发送照片或报告正文。

### 质量与贡献

[逐区复核](skills/egyptologist-travel-guide/references/reading-review.md)关注重复公式和不确定的称号。清单能提醒遗漏，译文是否正确仍需核实[文献和馆藏资料](skills/egyptologist-travel-guide/references/sources-and-verification.md)。欢迎提交纠错建议，请注明区域、依据和文献或馆藏链接，仅分享允许再分发的材料。提交前请运行测试并核对[回归案例](skills/egyptologist-travel-guide/references/regression-cases.md)。

<a id="commands"></a>
## Commands · 操作命令

**First install from the repository root · 在仓库根目录首次安装**

macOS / Linux

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/egyptologist-travel-guide" && cp -R skills/egyptologist-travel-guide "$HOME/.agents/skills/"
```

Windows PowerShell

```powershell
$Root = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $Root | Out-Null
if (-not (Test-Path (Join-Path $Root 'egyptologist-travel-guide'))) {
    Copy-Item -Recurse -Path skills/egyptologist-travel-guide -Destination $Root
}
```

**Optional UI packs · 可选语言包**

Run one command inside the writable installed skill folder. Replace OWNER/REPO with the published repository, or use a local JSON file. Codes are fr, es, pt and ar. The installer checks SHA-256. See [pack instructions](skills/egyptologist-travel-guide/references/language-packs.md).

在可写的已安装技能目录中任选一种方式。将 OWNER/REPO 替换为已发布的仓库，或指定本地 JSON。语言代码为 fr、es、pt、ar。安装前会校验 SHA-256。详见[语言包说明](skills/egyptologist-travel-guide/references/language-packs.md)。

```sh
python scripts/language_pack.py fr --repo OWNER/REPO
python scripts/language_pack.py ar --file /path/to/ar.json
```

**Reports, tests and samples · 生成报告、运行测试及演示**

From the full repository root. In PowerShell replace the activation command with `.venv\Scripts\Activate.ps1`. Use the same Python environment for the assistant. Standalone users can install requirements.txt from their skill folder.

从完整仓库根目录运行。PowerShell 请用 `.venv\Scripts\Activate.ps1` 激活环境。助手需使用同一 Python 环境。独立安装包可直接在技能目录安装 requirements.txt。

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r skills/egyptologist-travel-guide/requirements.txt
python -m unittest discover -s tests -v
python tools/demo.py --all
```

Open `dist/demo/index.html` to choose a sample language. Use requirements-heic.txt or heif-convert for HEIC. Optional offline browser checks require Node.js 22 and Playwright. Run only on trusted templates.

打开 `dist/demo/index.html` 选择示例语言。HEIC 可使用 requirements-heic.txt 或 heif-convert。可选的离线浏览器检查需要 Node.js 22 和 Playwright，仅检查可信模板。

```sh
npm install --no-save playwright
npx playwright install chromium
python tools/demo.py --all --check
```

[Report format / 报告格式](skills/egyptologist-travel-guide/references/html-template.md) · [Timing tools / 计时工具](skills/egyptologist-travel-guide/references/field-tools.md)

## License · 许可

[MIT](LICENSE) covers original code and documentation. External publications, linked databases, museum images and user photos retain their respective rights.

原创代码和文档采用 [MIT](LICENSE) 许可。外部出版物、数据库、馆藏图像和用户照片的权利归各自所有者。
