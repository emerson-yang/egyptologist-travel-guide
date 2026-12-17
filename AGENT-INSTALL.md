# Agent installation · 多平台安装

Use the same **egyptologist-travel-guide-VERSION.zip** everywhere. Keep SKILL.md, references, scripts and assets together. The repository archive is for maintainers. When upgrading, replace the previous variant rather than registering a second skill. [Local extension guide](skills/egyptologist-travel-guide/references/host-extensions.md)

所有平台使用同一份 **egyptologist-travel-guide-版本号.zip**。保持目录结构完整。升级时替换旧版，避免重复注册。源码包供维护使用。[本地扩展指南](skills/egyptologist-travel-guide/references/host-extensions.md)

| Host | Package and steps | 包与操作 |
|---|---|---|
| [Hermes Agent](https://hermesagent.com/docs/user-guide/skills/optional/software-development/software-development-hermes-agent-skill-authoring) | Extract the universal ZIP under the active Hermes home’s skills directory, usually `~/.hermes/skills/`. Run `hermes skills list` and start a fresh session. | 将通用包解压到当前配置的 skills 目录，通常是 `~/.hermes/skills/`，用左侧命令检查。 |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | Extract the universal ZIP into `<workspace>/skills/` for that workspace or `~/.openclaw/skills/` for a shared installation. Check the active profile and enabled skill list. | 把通用包解压到工作区的 skills 目录或个人共享目录，确认当前配置已启用。 |
| [WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) | Use Skills → Add skill → Upload skill. Select the universal ZIP. Check that it appears and is enabled. Import formats can vary by client. | 在技能板块选择「添加技能 → 上传技能」，选择通用 ZIP，确认列表中可见并启用。不同客户端的导入格式可能有差异。 |
| [Codex](https://developers.openai.com/codex/skills/) | Extract the universal package under `~/.agents/skills/` or project `.agents/skills/`. Invoke `$egyptologist-travel-guide`. | 将通用包解压到用户或项目技能目录，用左侧名称调用。 |
| Other SKILL.md hosts | Use the full folder in the host's documented skills root. If only text is supported, provide SKILL.md and relevant reference files manually. | 其他支持 SKILL.md 的智能体按各自目录规范放入完整技能文件夹。仅支持文本时需提供说明和相关资料。 |

The resulting file path should end in `skills/egyptologist-travel-guide/SKILL.md`. Avoid duplicate nesting. If using a remote gateway, the files and Python environment must be accessible where the tools run. Use only authorized file paths. Check local host policies before enabling scripts. No API credentials or persistent services are included.

最终路径应以 `skills/egyptologist-travel-guide/SKILL.md` 结尾，避免重复套目录。使用远程网关时，文件和 Python 环境需在执行工具的主机上可用。仅使用已获授权的路径，启用脚本前核对宿主规则。本包不包含密钥或常驻服务。

## Ask your agent to adapt · 让智能体自行适配

> Use the shared egyptologist-travel-guide skill. Check which tools are enabled here and adapt delivery accordingly. Keep any required host-specific wrapper separate. Tell me which capabilities could not be verified.

> 请使用通用版 egyptologist-travel-guide，检查当前可用工具并据此调整交付方式。如果需要宿主专用的适配文件，请单独保存，并说明哪些能力尚未验证。

## Smoke test · 安装后检查

1. Ask “Use egyptologist-travel-guide to explain a cartouche in French, text only.” Expect French, no file. / 要求用法语纯文字介绍王名圈，应得到法语短答。
2. Attach a photo and ask for a regional reading. Check that the host can actually see it. / 附照片要求分区解读，确认宿主确实看到了图像。
3. Ask for an English report with a second Arabic reading. Verify the selector, direction and evidence. Without Python or file tools, expect an inline reply explaining limitations. / 要求英阿双语图解，检查语言切换、方向及证据。缺少执行或文件能力时应说明限制并提供内联结果。
4. For voice, open the HTML in a browser with local speech support, select a region and press Read aloud. / 朗读需用支持本地语音的浏览器打开报告，选择区域后点朗读。
