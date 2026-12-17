# Egyptologist Travel Guide · 埃及学旅行向导

**A multilingual AI agent skill for Egyptian hieroglyphs, museum objects and temple reliefs.** Turn a photo into an interactive guide with annotated regions, source links and a clear account of what remains uncertain.

**一个能陪你逛博物馆和神庙的多语言 AI 技能。** 拍下古埃及铭文或浮雕，点选照片局部，对照释读、证据和仍有疑问的地方。

[Interactive tour / 在线体验](https://emerson-yang.github.io/egyptologist-travel-guide/) · [Install / 安装](AGENT-INSTALL.md) · [Download skill ZIP / 下载技能](https://github.com/emerson-yang/egyptologist-travel-guide/releases/download/v2026.12.17.5/egyptologist-travel-guide-2026.12.17.5.zip) · [Offline demo / 离线演示](https://github.com/emerson-yang/egyptologist-travel-guide/releases/download/v2026.12.17.5/demo-2026.12.17.5.zip) · [English](#english) · [中文](#chinese) · [MIT](LICENSE)

One SKILL.md package for **Codex, Hermes Agent, OpenClaw and WorkBuddy**. Photo analysis depends on your agent’s vision support. Open the demo ZIP and launch `multilingual.html` to try the controls with a synthetic image.
通用包适配多种智能体，识图需要宿主支持视觉。解压演示包并打开 `multilingual.html`，即可通过示意图试用语言切换、缩放与朗读。

### What can we tell from this stela? · 这块碑上能看出什么？

<table><tr><td width="32%">
<img src="benchmark/photos/03.jpg" alt="Egyptian funerary stela with a jackal-headed figure leaning over a body on a bier" width="240">
</td><td>

**Try this** — Which figure is Anubis? Point to the evidence. Can you read the line below the scene?

The canine head and the figure bending over the body on a raised bed support the identification of Anubis. The museum catalogue names the deceased. That name still needs independent verification before it can be presented as a reading of the lower line.

**试着问**　哪位是阿努比斯？依据是什么？下方的文字能读出来吗？

犬首形象和俯身照料遗体的姿态支持阿努比斯这一判断。馆藏记录给出了墓主人姓名，但要把它当作下方铭文的译文，还需逐字核对。

[The Met · 98.4.60 · Public Domain](https://www.metmuseum.org/art/collection/search/571621) · [Try four photos / 四张实物测试](benchmark/README.md)

</td></tr></table>

If this guide helped you read an object, star the project to find it again. For a correction, include the region and a museum or publication link.
如果这份向导帮你看懂了一件文物，欢迎点 Star 收藏。提出释读修正时，请附上相关区域和馆藏或出版物链接。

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

For **Hermes Agent, OpenClaw, WorkBuddy, Codex and other SKILL.md hosts**, follow the [platform guide](AGENT-INSTALL.md). Each host controls access to vision, files, networking and progress messages. With limited tools the guide falls back to an inline answer and discloses missing checks. The steps below use Codex.

1. Download the repository ZIP or a standalone package. Copy the entire [egyptologist-travel-guide](skills/egyptologist-travel-guide) directory containing SKILL.md into `~/.agents/skills/` for personal use or `.agents/skills/` in a project. Back up an older version before replacing it. See [OpenAI skill documentation](https://developers.openai.com/codex/skills/).
2. Open a new Codex session and type `$egyptologist-travel-guide`. Attach a photo if the client supports vision. If the skill is missing, check for nested folders or duplicate installs and restart the client.
3. Choose a language in your message. You can ask for “English chat, French report” or change languages later. Without a preference, the guide follows your question or recent conversation. For an image alone with no context, it offers choices and starts in English if no language is selected.

### What you get

A reliable preliminary reading when possible, then a self-contained HTML report with photo details, region navigation, evidence and open questions. Ask for text only, line-by-line analysis or PDF if preferred. Reopen the latest file for revisions. A downloaded report has no background service or live translator. Local installation does not install the skill on your phone. Transfer the complete HTML to read it in a browser.

### One package for all agents

- The universal package includes the seven interface variants above for offline use. Arabic uses right-to-left text while photos stay in their original orientation.
- The agent adapts to enabled tools. [Local preferences and wrappers](skills/egyptologist-travel-guide/references/host-extensions.md) can stay outside the shared installation. Optional packs can restore resources omitted from a custom setup.
- The assistant writes the content. The renderer changes interface labels only. Other languages can use custom labels or English controls. Chat does not need a language pack.

### Requirements and privacy

Text guidance and the [local reference index](skills/egyptologist-travel-guide/references/offline-index.md) need no Python packages. Start with the [English manual](skills/egyptologist-travel-guide/references/en/field.md), [39 signs](skills/egyptologist-travel-guide/references/en/signs.md) and [43 multilingual concepts](skills/egyptologist-travel-guide/references/glossary.tsv). Detailed specialist notes are also available in Chinese. Photo interpretation requires a vision-capable host. Live information needs web access. Use Python 3.11+ with Pillow for reports. HEIC decoding and automated browser tests are optional. See [setup](#commands).

Local scripts process images on your device. Your AI client may process uploads remotely. Reports embed the photo and details. Check faces, locations and reuse rights before sharing. A language download sends a request for a versioned JSON file to GitHub, without photos or report content.

### Quality and contributions

The [reading workflow](skills/egyptologist-travel-guide/references/reading-review.md) checks repeated formulas and uncertain titles. A checklist can flag omissions but cannot establish an accurate translation. Review [sources](skills/egyptologist-travel-guide/references/sources-and-verification.md) before citing a reading. To suggest a correction, include the region, evidence and publication or museum link. Share only material you may redistribute. Run tests and check the [regression cases](skills/egyptologist-travel-guide/references/regression-cases.md) before contributing.

<a id="chinese"></a>
## 中文

### 安装与使用

**Hermes Agent、OpenClaw、WorkBuddy、Codex 及其他 SKILL.md 宿主**请先看[分平台安装指南](AGENT-INSTALL.md)。视觉、文件、联网与进度消息取决于宿主。工具不足时提供文字结果并说明未完成的检查。下方以 Codex 为例。

1. 下载仓库 ZIP 或独立安装包，解压后将包含 SKILL.md 的整个 [egyptologist-travel-guide](skills/egyptologist-travel-guide) 目录放进个人目录 `~/.agents/skills/` 或项目的 `.agents/skills/`。更新前备份旧版。可参考 [OpenAI 技能文档](https://developers.openai.com/codex/skills/)。
2. 在 Codex 新会话中输入 `$egyptologist-travel-guide`，支持视觉的客户端可附照片。找不到时检查目录嵌套、重复安装并重启客户端。
3. 直接指定语言，例如“用中文讲解、法语出报告”，也可以中途切换。未指定时跟随提问或近期对话语言。首次只发照片且没有语言线索时会提供选项，未选择时先用英文。

### 交付内容

证据充分时先给出初步判断，再提供可离线打开的交互式 HTML，包含局部照片、区域导航、证据和未决问题。可以明确要求只给文字、逐行翻译或 PDF。更新后重新打开最新文件。下载的报告没有后台服务或实时翻译功能。本机安装不会自动同步到手机，完整 HTML 可传到手机浏览器查看。

### 多平台共用一个安装包

- 通用包内置上表七种界面版本，可离线使用。阿拉伯语从右向左排版，照片和标注方位保持不变。
- 智能体按实际可用工具调整流程。[本地偏好和扩展](skills/egyptologist-travel-guide/references/host-extensions.md)可单独保存，无需修改共享技能。自定义安装缺少资源时仍可按需补装。
- 正文由助手按要求撰写，渲染器负责界面文字。其他语言可提供自定义标签，未提供的控件使用英文。多语言聊天无需安装语言包。

### 运行条件与隐私

纯文字讲解和查阅[本地资料](skills/egyptologist-travel-guide/references/offline-index.md)无需 Python 依赖，有[英文手册](skills/egyptologist-travel-guide/references/en/field.md)、[39 个常见符号](skills/egyptologist-travel-guide/references/en/signs.md)、[43 个多语言概念](skills/egyptologist-travel-guide/references/glossary.tsv)及中文专题资料。识图需要支持视觉的客户端，实时信息需要联网。建议使用 Python 3.11 以上版本和 Pillow 生成报告，HEIC 解码和浏览器自动检查可选。见[下方命令](#commands)。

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

## Multilingual reports and speech · 多语言报告及朗读

Open `dist/demo/multilingual.html` after generating examples. A single file can switch between supplied translations without reloading photos. The assistant must translate the content first. Use one `--alternate` per translation with matching regions and sources. With JavaScript disabled, the primary text remains readable. The narration buttons read the summary or selected detail with a matching local browser voice. Voices vary by device. Read the [report instructions](skills/egyptologist-travel-guide/references/en/reports.md).

生成演示后打开 `dist/demo/multilingual.html`。同一文件可在已准备的译文间切换，照片无需重载。每份完整译文通过一个 `--alternate` 加入，分区与来源须对应。禁用脚本仍可阅读主语言正文。朗读按钮使用浏览器本地语音，朗读摘要或所选区域，实际语音取决于设备。详见[报告说明](skills/egyptologist-travel-guide/references/en/reports.md)。

## Topics and blind pilot · 专题包与盲测

The universal skill includes royal names, mythology, sites and museum research. Custom installations can [restore selected topics](skills/egyptologist-travel-guide/references/en/topics.md). The [four-object blind pilot](benchmark/README.md) is separate from the skill and uses public-domain Met photos. Scores require an independent reviewer.

通用包内置王名、神话、遗址和博物馆研究资料。自定义安装可[按需添加专题](skills/egyptologist-travel-guide/references/en/topics.md)。[四件实物盲测](benchmark/README.md)使用大都会艺术博物馆公有领域图像，与技能包分开，需独立评分。

## Releases · 发布

From a clean checkout run tests and `python tools/demo.py --all`, then `python tools/release.py`. Packages and checksums go to dist/release. Install PyYAML for the optional archive check with `python tools/check_packages.py`. Keep the SKILL.md and manifest versions in sync. Update checksums whenever pack contents change. Pushing a matching vYYYY.MM.DD.N tag to GitHub triggers tests, packaging and a GitHub Release if Actions has publication permission. A local tag never publishes by itself.

在干净的仓库运行测试和 `python tools/demo.py --all` 后执行 `python tools/release.py`，包与校验值保存在 dist/release。安装 PyYAML 后可用 `python tools/check_packages.py` 验证安装包。保持版本和资源清单一致，资源变更后更新校验值。推送匹配的 vYYYY.MM.DD.N 标签到 GitHub 时，工作流会先测试和打包，再在有权限时创建 GitHub Release。本地标签不会自行发布。

## License · 许可

[MIT](LICENSE) covers original code and documentation. External publications, linked databases, museum images and user photos retain their respective rights.

原创代码和文档采用 [MIT](LICENSE) 许可。外部出版物、数据库、馆藏图像和用户照片的权利归各自所有者。
