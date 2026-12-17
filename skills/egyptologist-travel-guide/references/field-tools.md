# 现场工具

下方命令以技能目录为起点，替换 TASK 为独立任务目录的绝对路径。复用当前解释器或已装依赖的虚拟环境，不自动下载依赖。命令只是示例，按需调用，无需等待工具准备就绪再回答已经看清的问题。

## 图片

直接能看的先看全图。HEIC 优先用 pillow-heif，缺失时可使用系统 heif-convert 解码单张静态图片。失败可要求 JPEG/PNG，不能把转换成功提示当成已看到图片。保持原件，导出的 JPEG 只用于浏览和报告，极细刻痕回查原件。用正向大图像素标注，预览图坐标按两个方向各自缩放。输出目录用新目录，防止误覆盖。

```sh
python scripts/field.py --log TASK/run.jsonl prepare TASK/input.heic TASK/view
python scripts/field.py prepare TASK/view/upright.jpg TASK/detail --crop-only --crop 0 0 300 400 --crop 300 0 600 400
```

## 计时与检索

复盘时首次操作即 mark start。每次实际发送有用消息后立即记上界，不声称精确看见送达。准备和报告步骤可复用同一 --log 自动记录，未启用时不留计时文件。每次任务新建日志，勿记人名、照片路径、定位或密钥。按问题记录新增证据和修正次数，必要时记录工具失败。CSV 同名覆盖，累计时间从首条记录算起，重叠区间不相加，不用阶段差值推断网络耗时。

```sh
python scripts/field.py --log TASK/run.jsonl mark start
python scripts/field.py --log TASK/run.jsonl mark first-useful-sent-upper-bound
python scripts/field.py --log TASK/run.jsonl mark identity-round1-no-evidence
python scripts/field.py --log TASK/run.jsonl mark identity-round2-closed
python scripts/render_photo_report.py TASK/data.json TASK/view/upright.jpg TASK/report.html --check --log TASK/run.jsonl
python scripts/field.py --log TASK/run.jsonl mark first-link-sent-upper-bound
python scripts/field.py --log TASK/run.jsonl summary
```

## 检查和更新

--check 依赖 Node.js 与 Playwright Chromium，使用本地可信模板，在 390 和 1440 像素离线验证图片解码、链接、溢出、导航、缩放和详情。测试通过才替换旧 HTML。没有该环境时省略 --check，先生成独立预览文件，使用可用浏览器抽查后再更新，说明未测项目。自动检查不能判断照片内容与解释是否匹配，需另核对裁切和证据。参见[数据格式](html-template.md)。

CSV 的 interval_s 从上一条事件算起，首条为零。elapsed_s 从第一条事件算起。各值独立四舍五入到毫秒，阶段相加可能有毫秒级舍入差，以末行累计值为准。tool_s 只表示实测工具耗时。时钟倒退、日志损坏或空日志会停止导出并保留已有 CSV。先核对原始事件顺序，勿重排或删除原始记录。旧版阶段全为零时，可用新版 summary 从原始 JSONL 重新导出。需要留存旧 CSV 时先复制日志到新目录。
