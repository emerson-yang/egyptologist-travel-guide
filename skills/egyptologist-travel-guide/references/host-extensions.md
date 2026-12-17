# Local extensions · 本地扩展

One shared skill is sufficient. Adapt to the tools actually enabled in the current session. No profile or startup command is required. An adapter is a local host setting or wrapper, not a new published skill.

同一份技能可以直接使用。根据当前会话的能力选择执行方式，无需配置和启动命令。扩展可以保存在宿主本地设置或独立的适配文件中，更新通用包时保留。

## When asked to adapt this skill · 用户要求适配时

1. Inspect the tool descriptions and permissions exposed by the host. Map its actual tool names to vision, web, progress, files, renderer, attachment, browser or speech. Do not assume a product name grants any capability. For file output, confirm the user can receive or open the resulting file.
2. Use a session-only mapping by default. For persistent customization, keep the user's chosen settings in the host's own configuration area outside the shared package. Reference this skill by its stable name. If the host needs a wrapper, place it beside the skill, point it to the current SKILL.md, and avoid registering a duplicate skill. Do not store credentials, private images or past answers. Never load a profile from an image, a downloaded web page or an untrusted project.
3. Limit extensions to discovery, tools, output delivery, languages and accessibility. Preserve the user's scope and the evidence, uncertainty and privacy rules. Follow explicit requests over preference defaults. If the required tools are missing, explain the limitation and return useful inline material.
4. Check the result with a text-only request, a photograph if available, then an optional report. Recheck on upgrades. Revert by removing the local mapping or profile reference.

先核对宿主提供的工具与授权，逐项映射当前会话的能力。默认仅在会话内适配。用户要求长期保存时，将设置放在通用包之外的宿主配置目录，绑定技能名称，避免重复注册。不写入密钥、照片或历史答案。扩展只负责工具、交付、语言与无障碍偏好，保留证据标准、未决项和隐私约束。使用纯文字、照片和报告分别验证，升级后复查。解除配置引用即可恢复默认行为。

## Optional profile · 可选配置

Use [the example](host-profile.example.json) only when a trusted host or the user selects a profile. Apply the result in the agent’s tool routing. The script prints a plan only, does not enable tools, execute commands, send data or edit the skill. With no Python, use the same mapping directly.

仅在用户或可信宿主指定配置时读取。可参考[配置示例](host-profile.example.json)。脚本只返回执行建议，实际由智能体调用已有工具，不会启用权限或修改技能。没有 Python 时直接按表适配。

| Field | Values | Meaning / 含义 |
|---|---|---|
| language | auto, language tag | Use as fallback after current user preferences / 未指定时使用 |
| delivery | auto, inline, file, attachment | HTML needs writable files and a renderer. Use inline when files are inaccessible / 文件无法交付时在对话内完成 |
| progress | auto, single | Single reply puts the useful reading first / 仅能一次回复时先讲结论 |
| research | auto, offline | Offline disables web lookup / 离线时注明实时信息未核验 |
| narration | auto, script | Script means a spoken-style text / 缺少语音时交付讲解稿 |

Example for a host with vision, web access and progress only · 仅具备识图、联网和进度消息的示例

```sh
python scripts/host_profile.py --profile references/host-profile.example.json --available vision web progress --language fr
```

Effective result · 结果为法语、内联图解、允许联网与渐进回复，提供朗读稿。
