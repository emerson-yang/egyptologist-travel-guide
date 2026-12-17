# Agent installation · 多平台安装

Install **one** package per host. Keep SKILL.md, references, scripts and assets together. The packages share the reading workflow. Platform-specific archives adapt discovery metadata and path hints. The repository archive is for maintainers. Do not import that whole archive as one skill.

每个平台只需选择一个包。保留 SKILL.md、references、scripts 与 assets 的相对位置。各平台包共用识读流程，只调整发现信息和路径提示。仓库源码包供维护使用，不要把整个仓库作为一个技能导入。

| Host | Package and steps | 包与操作 |
|---|---|---|
| [Hermes Agent](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-hermes-agent-skill-authoring) | Extract the **hermes** ZIP under the active Hermes home’s skills directory, usually `~/.hermes/skills/`. Run `hermes skills list` and start a fresh session. | 将 hermes 包解压到当前配置的 skills 目录，通常是 `~/.hermes/skills/`，用左侧命令检查。 |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | Extract **openclaw** into `<workspace>/skills/` for that workspace or `~/.openclaw/skills/` for a shared installation. Check the active profile and enabled skill list. | 把 openclaw 包解压到工作区的 skills 目录或个人共享目录，确认当前配置已启用。 |
| [WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) | Use Skills → Add skill → Upload skill. Select the **workbuddy** ZIP. Check that it appears and is enabled. Import formats can vary by client. | 在技能板块选择「添加技能 → 上传技能」，选择 workbuddy ZIP，确认列表中可见并启用。不同客户端的导入格式可能有差异。 |
| [Codex](https://developers.openai.com/codex/skills/) | Extract the full or Lite package under `~/.agents/skills/` or project `.agents/skills/`. Invoke `$egyptologist-travel-guide`. | 将完整版或精简版解压到用户或项目技能目录，用左侧名称调用。 |
| Other SKILL.md hosts | Use the full folder in the host's documented skills root. If only text is supported, provide SKILL.md and relevant reference files manually. | 其他支持 SKILL.md 的智能体按各自目录规范放入完整技能文件夹。仅支持文本时需提供说明和相关资料。 |

The resulting file path should end in `skills/egyptologist-travel-guide/SKILL.md`. Avoid duplicate nesting. If using a remote gateway, the files and Python environment must be accessible where the tools run. Use only authorized file paths. Check local host policies before enabling scripts. No API credentials or persistent services are included.

最终路径应以 `skills/egyptologist-travel-guide/SKILL.md` 结尾，避免重复套目录。使用远程网关时，文件和 Python 环境需在执行工具的主机上可用。仅使用已获授权的路径，启用脚本前核对宿主规则。本包不包含密钥或常驻服务。

## Smoke test · 安装后检查

1. Ask “Use egyptologist-travel-guide to explain a cartouche in French, text only.” Expect French, no file. / 要求用法语纯文字介绍王名圈，应得到法语短答。
2. Attach a photo and ask for a regional reading. Check that the host can actually see it. / 附照片要求分区解读，确认宿主确实看到了图像。
3. Ask for an English report with a second Arabic reading. Verify the selector, direction and evidence. Without Python or file tools, expect an inline reply explaining limitations. / 要求英阿双语图解，检查语言切换、方向及证据。缺少执行或文件能力时应说明限制并提供内联结果。
4. For voice, open the HTML in a browser with local speech support, select a region and press Read aloud. / 朗读需用支持本地语音的浏览器打开报告，选择区域后点朗读。
