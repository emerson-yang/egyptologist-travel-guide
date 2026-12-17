# Optional language packs · 可选语言包

The full install includes all labels. Lite includes English and Chinese (Simplified and Traditional). Chat and report content are written by the assistant. UI packs contain only display strings. No files are needed for multilingual chat.
完整版内含全部界面文字，精简版内置英语和简繁中文。多语言对话及报告正文由助手撰写，不依赖界面语言包。

For fr, es, pt or ar, check assets/locales first. When absent, use a matching local file if supplied. If downloads are allowed and EGYPTOLOGY_REPO is configured or the user provides the repository, run the installer once before rendering. Use the selected language only. Do not guess the owner, upload images, or block the first reply. A failed download must not cause a retry loop. Use translated ui overrides or disclose English controls. For upgrades reinstall the corresponding pack for the new version.
对于法语、西语、葡语或阿拉伯语，先检查 assets/locales，缺失时优先使用用户给出的本地文件。在允许下载且已配置 EGYPTOLOGY_REPO 或明确提供仓库时，渲染前只安装所选语言。不要猜测仓库地址、上传照片或推迟首答。失败时使用译好的 ui 字段，或说明控件回退为英文。升级时使用对应版本的语言包。

Run from the installed skill directory. Replace OWNER/REPO with the actual public repository. The release tag must match assets/locale-manifest.json. The script checks SHA-256 before replacing a local JSON file. No remote code runs.
在可写的技能目录运行，OWNER/REPO 替换成实际公开仓库。发布标签必须与清单版本对应。写入前验证 SHA-256，仅安装 JSON，不执行远程代码。

```sh
python scripts/language_pack.py fr --repo OWNER/REPO
python scripts/language_pack.py ar --file /path/to/ar.json
```
