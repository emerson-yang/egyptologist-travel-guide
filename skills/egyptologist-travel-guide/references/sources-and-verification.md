# 数据源与核验策略

最后核查：2026-09-26。

本文件规定“什么问题优先查什么源”。不要把社区 OCR 或普通旅游网站当作精确埃及学结论的唯一依据。

## 一级：符号、文字、铭文

### 1. Unicode Unikemet / UAX #57

- 用途：确认 Egyptian Hieroglyphs 与 Extended-A 字符的 Unicode 身份、描述、功能、目录映射、来源、镜像/旋转属性。
- 入口：https://www.unicode.org/reports/tr57/
- Unicode 18.0 数据文件：https://www.unicode.org/Public/18.0.0/ucd/Unikemet.txt
- 关键字段包括 `kEH_Cat`、`kEH_Desc`、`kEH_Func`、`kEH_FVal`、`kEH_UniK`、`kEH_JSesh`、`kEH_HG`、`kEH_IFAO`。
- 原则：Extended-A 字符的 Unicode 名称多为算法式码位名，因此需要 Unikemet 的描述/映射，不要仅凭 Unicode 名称猜 Gardiner 编号。

### 2. Thesaurus Linguae Aegyptiae (TLA)

- 用途：词元、转写、词类、译义、拼写、真实语料、句子上下文、年代、对象/文本元数据。
- 入口：https://tla.digital/
- 帮助：https://tla.digital/help/search-page
- 2026-08-20 状态：Corpus edition 20；Web app 2.5.2。
- 可按 Unicode 转写、圣书体拼写、译文、年代、词类搜索；TLA 还提供持久 lemma / sentence / text / object ID。
- 原则：精确词义优先看具体语境，不把词典所有释义一次性塞进翻译。

### 3. Oxford Digital Topographical Bibliography (TopBib)

- 用途：把“遗址/墓室/神庙/器物/铭文”连接到出版物、档案、位置、年代和图像学资料。
- 入口：https://topbib.griffith.ox.ac.uk/
- 项目说明：https://www.orinst.ox.ac.uk/topographical-bibliography-ancient-egyptian-hieroglyphic-texts-statues-reliefs-and-paintings
- Digital TopBib 于 2026 年 1 月重新上线；传统卷册覆盖 Theban Necropolis、Theban Temples、Memphis、Upper/Lower Egypt、Nubia 等。
- 原则：用户问“这面墙/这个墓/这块碑有没有正式出版”时优先查 TopBib。

## 二级：历史、宗教、图像学综合

### 4. UCLA Encyclopedia of Egyptology (UEE)

- 用途：王权、宗教、神话、社会、艺术、考古等同行评审综合文章。
- 入口：https://escholarship.org/uc/nelc_uee
- 原则：用于解释背景和学术共识/分歧，不替代具体铭文的一手释读。

## 三级：遗址专项项目

### 吉萨：Digital Giza

- 入口：https://giza.fas.harvard.edu/
- 用途：金字塔、墓葬、墓地主人、地图、档案照片、考古记录、出版物、3D 资料。
- 项目由 Harvard Giza Project 维护，适合现场定位墓葬与历史背景。

### 底比斯/帝王谷：Theban Mapping Project (TMP)

- 项目说明：https://huss.aucegypt.edu/about/centers/theban-mapping-project
- 用途：帝王谷墓室编号、平面、照片、墓葬基本信息和书目。
- 原则：用户说 KVxx、帝王谷、墓道/墓室位置时优先。

### 卡纳克：CFEETK Projet Karnak

- 入口：https://www.cfeetk.cnrs.fr/accueil/programmes-scientifiques/projet-karnak/
- 用途：卡纳克神庙群文本与图像资料，王名、神祇称号、地名等索引。
- 原则：卡纳克现场铭文优先于泛搜索。

### 卢克索、Medinet Habu、Khonsu Temple：Chicago House / Epigraphic Survey

- 入口：https://isac.uchicago.edu/research-projects/epigraphic-survey
- 用途：高精度铭文、浮雕记录、线描、摄影和出版物。
- 原则：需要精确场景出版、墙面细节和修订释读时优先。

### 丹德拉：IFAO Temples de Dendara

- 入口：https://www.ifao.egnet.net/publications/catalogue/Temples-Dendara/
- 用途：丹德拉神庙铭文、图版、摄影、文本出版。
- 原则：托勒密/罗马时期丹德拉复杂神学铭文，不要仅凭常见中王国语法硬解。

## 四级：后期、多语种与纸草文献

### Trismegistos

- 入口：https://www.trismegistos.org/
- 用途：尤其适合约公元前 800 年至公元 800 年的埃及及尼罗河谷文本元数据、地点、人名、收藏、文本稳定 ID；包含多种语言和文字系统。
- 原则：用来确认出处、年代、收藏与跨数据库 ID；精确文本仍回到对应编辑/语料库。

### Papyri.info

- 入口：https://papyri.info/
- 用途：纸草文本、元数据、版本控制和学术编辑；与 Trismegistos 等数据库互联。
- 原则：旅行中遇到博物馆纸草、希腊语/科普特语/后期文书时更有价值。

## 便利聚合源

### Egyptian Inscriptions Database

- 入口：https://egyptianinscriptions.org/
- 用途：跨馆藏和数据库聚合对象、铭文、照片、翻译与 Trismegistos 关联。
- 注意：站点明确标记 AI-assisted readings。把它当“导航与交叉链接”，AI 读文不能替代 TLA、正式编辑或博物馆/项目记录。

## 社区工具：吸收方法，不视为权威

### Ancient-Egyptian-Hieroglyph-Reader

- GitHub：https://github.com/moaaz-khaled/Ancient-Egyptian-Hieroglyph-Reader
- 可借鉴流程：图像分割 → 单符号分类 → 符号顺序重建 → transliteration。
- 不把其模型输出作为最终释读。

### hOCR

- GitHub：https://github.com/nederhof/hocr
- 目标：hieroglyph image → Unicode；作者明确称为早期实验代码，并包含人工校正流程。
- 可借鉴：自动候选后必须允许人工/语境纠错。

### hieropy

- GitHub：https://github.com/nederhof/hieropy
- 用途：Unicode 圣书体编码、MdC 转换、排版；OCR/HTR 仍为早期阶段。
- 可借鉴：保留二维结构与 Unicode 格式控制，不把文字机械线性化。

### JSesh

- GitHub：https://github.com/rosmord/jsesh
- 用途：成熟的 Manuel de Codage / 圣书体编辑器生态和 sign information。
- 许可：JSesh 源码主要为 CECILL-C；具体字体和数据许可不完全相同。
- 原则：不要把 JSesh 字体/数据整包复制进本 Skill；使用其编码思路、公开文档与允许的映射概念。

### gardiner2unicode

- GitHub：https://github.com/alexeyev/gardiner2unicode
- 用途：Gardiner code 与 Unicode 的便捷映射。
- 注意：其映射数据来源包含 Wikipedia；Unicode 18.0 之后优先用 Unikemet 作最终核验。

## 核验规则

1. **精确码位/符号名**：至少用 Unikemet 或 Unicode code chart 核一次。
2. **词义/语法**：至少用 TLA 的 lemma 或真实句子语境核一次；若无 TLA 条目，明确说明替代来源。
3. **遗址位置/铭文出处**：TopBib 或专项项目至少一项。
4. **神话/宗教背景**：UEE 或学术项目；若存在时代/地域差异，明确列出。
5. **当前旅游信息**：只用当前官方政府、遗址、博物馆或票务页面作为主要依据，并标日期。
6. **社区工具结果**：只能标“候选”或“辅助”，不可写成“已确认”。

## 引用所支持的范围

新增核对：2026-11-15。其他旧条目的日期不据此整体更新。

- 符号编码身份、词义、王名对应、同一文物识别、具体墙面译文是不同结论；引用逐项对应，不以泛背景资料支持精确位置。
- 明确区分照片可见、同物出版复原、其他对象的类例和暂定推测。需要同物证据时见 [照片规则](photo-reading-and-evidence.md)。
- 菲莱优先查 [Philae TempelText-Projekt](https://www.oeaw.ac.at/oeai/forschung/praehistorie-wana-archaeologie/assoziierte-projekte/edition-der-tempelinschriften-von-philae)；项目网页支持资料路由，不代表已读过每卷出版物。
- 来源的不同语言网页、旧目录与新研究可能不同步；核对实际版本、图版及铭文，不按域名权威性强行选一个答案。
- Unicode 目录字段按体系独立标注：kEH_JSesh 是 JSesh 来源，kEH_HG 是 Hieroglyphica，kEH_IFAO 是 IFAO；均不能无条件称为 Gardiner。依据 [UAX #57 修订7](https://www.unicode.org/reports/tr57/tr57-7.html)。本地脚本只检查编码和映射，不做照片 OCR、翻译或完整二维排版。
