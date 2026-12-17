# Four-object pilot · 四件实物盲测

The photographs in photos/ are public-domain Open Access images from The Metropolitan Museum of Art. The [source key](key.json) records exact links, accession numbers, credits and checksums. The images retain their public-domain status. The MIT license applies to original project material. See [The Met Open Access](https://www.metmuseum.org/about-the-met/policies-and-documents/open-access). No personal photographs are used.

照片来自大都会艺术博物馆公有领域开放资源。出处、馆藏号、署名与校验值见 key.json。公有领域图像保持原有权利状态，MIT 适用于项目原创内容。未使用私人照片。

Run from the repository root · 从仓库根目录运行

```sh
python tools/benchmark.py prepare dist/run1 --seed 42
python tools/benchmark.py score dist/run1
```

Between commands, give each new session only one PNG and prompt.txt from inputs, with no access to this repository or the review directory. Use the same seed, model settings, language and tool policy across versions. Freeze the answer before review. A reviewer fills review/scores.csv manually. For each of three visible observations per photo award one correct, incorrect or omitted. Count extra, unsupported false claims separately. Accept semantic equivalents and justified uncertainty. Record the upper bound of the first substantive reply and final time in seconds. Use final time for both if only one response was possible. The catalogue identity is context for the reviewer, not a required guess. Scores cover twelve visual observations, not translation accuracy or a representative accuracy estimate.

两条命令之间，每次开新会话，只提供 inputs 中的一张 PNG 和题目，隔离仓库与 review 目录。跨版本保持相同种子、模型设置、语言及工具权限。定稿后人工填写 review/scores.csv。每图三项可见特征分别判为正确、错误或遗漏，另计额外错误断言。允许同义表达和有依据的不确定性。以秒记录首答上界和最终时间，只有一次回答时两项填同一值。藏品身份只作核对背景，不要求猜中。结果仅评价十二项画面特征，不能推算总体准确率或全文翻译准确率。
