# PH wiki 翻译相关页索引（实测版）

> 数据时点：2027-01-02 08:5x CST ｜ 项目：`[project-id]`（ph_wiki_translation_sync）
> 来源：`github.com/programminghistorian/jekyll/wiki` 的 **raw markdown 通道**
> （`https://raw.githubusercontent.com/wiki/programminghistorian/jekyll/<slug>.md`）
> 取数方式：`eye.interactive_probe` 打开本地 HTML → 同步 XHR 取 raw → 正则计数 → 抛 Error 带出读数。
> 全部读数来自工具回执原文；未做任何推算。

## 0. 索引是怎么来的（可复现）

1. 取 wiki 侧边栏原文：`raw.githubusercontent.com/wiki/programminghistorian/jekyll/_Sidebar.md`（3907 字符，HTTP 200）。
2. 用正则 `translat|traduc|term|language|lang|espa|fran|portugu` 过滤出 9 行，拼成 440 字符的命中串。
3. 逐条拆出 `[[...]]` wiki 链接 → 8 个翻译相关页面 + 1 个分组标题 `### Language and Writing`。
4. 逐个把 wiki 链接名转成 raw slug，实测 HTTP 状态与正文长度（见下表）。

## 1. 翻译相关 wiki 页（8 页，全部 HTTP 200 实测）

| # | wiki 链接名 | raw slug | HTTP | 字符数 | `## ` 小节数 | 检出键 |
|---|---|---|---|---|---|---|
| 1 | Agreed Terminology for PH en français | `Agreed-Terminology-for-PH-en-français.md` | 200 | 3962 | 1 | — |
| 2 | Agreed Terminology for PH em português | `Agreed-Terminology-for-PH-em-português.md` | 200 | 4824 | 1 | tran, layo, less |
| 3 | French Translation Documentation | `French-Translation-Documentation.md` | 200 | 3673 | 2 | — |
| 4 | Technical Tutorial on Translation Links | `Technical-Tutorial-on-Translation-Links.md` | 200 | 12620 | 7 | orig, lang |
| 5 | Technical Tutorial on Setting Up a New Language | `Technical-Tutorial-on-Setting-Up-a-New-Language.md` | 200 | 8035 | 14 | orig, lang |
| 6 | Achieving Sustainability-Agreed-terminology-PH-em-português | `Achieving-Sustainability-Agreed-terminology-PH-em-português.md` | 200 | 4793 | — | — |
| 7 | Requesting Translation Guidelines | `Requesting-Translation-Guidelines.md` | 200 | 1689 | 0 | orig, tran |
| 8 | Checklists translations | `Checklists-translations.md` | 200 | 3213 | 1 | orig, tran |

> 「检出键」= 正文里是否出现 `original` / `lang` / `layout` / `lesson` / `translation*` 等字样（粗筛，非 front matter 解析）。
> 只有 4、5 两页同时出现 `original` + `lang` ⇒ 只有「技术教程」两页是带 YAML 示例的规范页；其余是说明/术语表。

## 2. 阴性对照（证伪了「slug 可随意大小写/连字符」）

| 候选 slug | HTTP |
|---|---|
| `Agreed-Terminology-for-PH-em-português.md`（侧边栏原样） | **200** |
| `Agreed-terminology-PH-em-português.md`（只把 T 改小写） | **404** |

⇒ wiki raw slug **区分大小写**、且不能省前缀；索引必须逐字照抄侧边栏链接名，不能规范化重拼。

## 3. 页面正文给「翻译同步」的硬事实

### 3.1 四语草稿路径模板（来自 `Checklists-translations.md`，原文逐字）

```
EN: http://programminghistorian.github.io/ph-submissions/en/drafts/translations/lesson-file-name-here
ES: http://programminghistorian.github.io/ph-submissions/es/borradores/traducciones/lesson-file-name-here
FR: http://programminghistorian.github.io/ph-submissions/fr/en-cours/traductions/lesson-file-name-here
PT: http://programminghistorian.github.io/ph-submissions/pt/esbocos/traducoes/lesson-file-name-here
```

⇒ 与 `jekyll_multilang_commit` 报告里「非英语目录名本地化」（`es/lecciones`、`fr/lecons`、`pt/licoes`）**同一模式**：
翻译流水线在 **ph-submissions** 仓用「本地化目录名」，在 **jekyll** 仓也用「本地化目录名」。
这是「同步索引」的第二条路径轴（稿件仓 vs 发布仓）。

### 3.2 翻译稿的验收清单（`Checklists-translations.md` 原文条目）

`Typesetting` / `Addition of Perma.cc links` / `Addition of alt-text for all figures` / `Check/resize images` /
`Check/adjust image filenames` / `Receipt of translator…` —— 即翻译同步不只是文件名映射，还含图、alt 文本、Perma.cc 链接三项资产。

### 3.3 新语言上线教程（`Technical-Tutorial-on-Setting-Up-a-New-Language.md`）

开头即写明：以葡萄牙语为例，用 [ISO 639-1 两字母码] `PT`，第一步是「Create a tracking issue for technical tasks」。
正文 14 个 `## ` 小节 ⇒ 这是四语之后「第五种语言」的接线手册。

### 3.4 翻译链接技术教程（`Technical-Tutorial-on-Translation-Links.md`）

- 首段：「*The intended audience of this guide is the technical team of The Programming Historian*」——
  假定读者已熟悉 Jekyll 与编辑/翻译工作流。
- 首个 `## ` 小节 = **Setting Page Languages**：每页必须带 `lang` 标签，供 Jekyll/Liquid 判断语种。
- 全文 `original` 15 次、`lang` 33 次、`translation` 48 次，7 个 `## ` 小节。

### 3.5 法语术语表（`French-Translation-Documentation.md`）

开篇说明：翻译站点的**主页面**（A propos / Contribuer 菜单下）时需在众多法语候选词中做选择，
该页记录这些选择以供法语团队参考。⇒ 术语表是「站点文案」层，不是「课程正文」层。

## 4. 与仓库侧的接点（已在 `jekyll_multilang_commit` 报告实测）

| 维度 | 数值 | 出处 |
|---|---|---|
| jekyll 仓 `_data/` 的 yml | 5 个，**无翻译登记表** | `jekyll_multilang_commit/project_report.md` §1 |
| 四语课程 md 数 | en 137 / es 72 / fr 44 / pt 56 | 同上 §2 |
| 有 `original` 字段的译文 | 138 篇（es50 fr37 pt51） | 同上 §3 |
| 无 `original` 的 | 34 篇（es22 fr7 pt5） | 同上 §4 |

⇒ **结论：翻译的「登记表」不在仓库里，而在 wiki。** 仓库侧只有 front matter 的 `original` 字段可反查；
wiki 侧提供流程、术语与验收清单。两边没有机器可读的对照表 ⇒ 这正是「索引」要补的缺口。

## 5. 稿件仓 ph-submissions 的翻译目录（第二轮实测，2027-01-02 08:5x CST）

`api.github.com/repos/programminghistorian/ph-submissions/git/trees/gh-pages?recursive=1`：
**entries=4193，truncated=false**；按 `(en|es|fr|pt)/<层>/<层>/` 归并出 **18 个目录**，
其中 8 个是翻译目录（其余是 originals / enablar / inativo 等）：

| 语言 | 翻译目录 | blob 数 |
|---|---|---|
| en | `en/drafts/translations/` | 1 |
| en | `en/published/translations/` | 8 |
| es | `es/borradores/traducciones/` | 7 |
| es | `es/publicadas/traducciones/` | 35 |
| fr | `fr/en-cours/traductions/` | 8 |
| fr | `fr/publiees/traductions/` | 37 |
| pt | `pt/esbocos/traduções/` | 1 |
| pt | `pt/publicadas/traducoes/` | 50 |
| — | **合计** | **147** |

- 口径说明：同一目录「含目录条目」计数比「纯 blob」多 1（es/publicadas/traducciones 36 vs 35），
  差额是子目录条目本身，属正常，不是数据矛盾。
- 结论：**「同步」的两端都是本地化目录名**——发布仓 `jekyll`（`es/lecciones` 等）
  与稿件仓 `ph-submissions`（`es/borradores/traducciones` 等），**没有任何一层用英文 slug 当路径**。
  因此索引的键只能是 front matter 的 `original`，不能是路径。
- 阴性对照：`Checklists-translations.md` 里 4 条 preview 模板 URL（含 `lesson-file-name-here` 占位符）
  实测全部 **404** —— 占位符不可直接访问，属预期，不构成缺陷。

## 6. 下一步（可证伪）

1. 把 8 页的 raw markdown 落盘为 `wiki_raw/*.md`（目前只拿到长度与计数，正文未全量落盘）。
2. 从 `Technical-Tutorial-on-Translation-Links.md` 里抽出它给出的 `original`/`lang` YAML 示例块，
   与 138 篇译文 front matter 的键集合做差集（预期：教程示例键 ⊂ 实盘键）。
3. 对 `Checklists-translations.md` 的 4 条 preview URL 做 HTTP 探测，确认目录是否真实存在。
4. 把索引导出成 CSV：`page | slug | http | chars | h2 | has_original | has_lang`。

## 7. 稿件仓 ↔ 发布仓 的实际 join（第三轮实测，2027-01-02 09:1x~09:2x CST）

### 7.1 通道

`eye.interactive_probe` 打开本地 HTML → 同步 XHR 拉 `api.github.com` 两棵 git tree
（`jekyll@gh-pages` + `ph-submissions@gh-pages`）→ **在页面内完成 join** → `throw new Error('TAG|…')`
把聚合后的短读数带出。单页 ≤ 2 次 tree 请求 + 5 次 raw 请求（>10 次会触发 Page.goto Timeout 15000ms，
已实测两次；`public_web_fetch` 同时在 `api.github.com` 上撞 `host_cooldown`）。

### 7.2 文件名直配率（`probe_join_s1.html`）

| 语言 | 发布仓课程 md | 稿件仓翻译 md | 文件名相同 |
|---|---|---|---|
| es | 70 | 37 | 24 |
| fr | 44 | 41 | 37 |
| pt | 56 | 51 | 50 |

读数原文：`J1|es:70/37/24|fr:44/41/37|pt:56/51/50`
⇒ **fr / pt 的已发表译文，文件名与发布仓 slug 完全一致（37/37、50/50）；es 只有 24/34 一致。**

> 口径：es 计 70 是**剔除 README 后**的 `es/lecciones/*.md` 数，与早期报告「es 72」的差额属 README 类文件口径未统一，不影响下文结论。

### 7.3 分开「已发表 / 草稿」看（`probe_join_s2.html`）

| 语言 | 草稿目录(在译) md | 其中文件名可配 | 已发表目录 md | 其中文件名可配 |
|---|---|---|---|---|
| es | 3 | 0 | 34 | 24 |
| fr | 4 | 0 | 37 | 37 |
| pt | 1 | 0 | 50 | 50 |

读数原文：`J2|es d=3(0m) r=34(24m) | fr d=4(0m) r=37(37m) | pt d=1(0m) r=50(50m)`
⇒ **草稿（在译）8 篇，文件名配上一篇都没有**（可预期：草稿还在改）。

### 7.4 es 那 10 篇未匹配 → 读 front matter 的 `original`（`probe_es_union_orig.html`）

读数原文：`U1|un=10 en=5 es=0 fr=0 pt=0 noOrig=3 none=2`
（`probe_es_drift_test.html` 复核：`A1|nb=35 nonmd=0 md=34 un=10 both=0 slugOnly=0 origOnly=5 neither=5`）

- **5 篇 `original` 指向 en/lessons 且命中** ⇒ 是「改名后的已发表译文」，不是缺口。
- 3 篇**无 `original` 字段**。
- 2 篇 `original` 字段**值为空**（正则把下一行的键抓了出来，见 `probe_anomaly_names.html`
  读数 `N1|bad=2[/en/basic-text-process | review-ticket:]`：一个是带前导斜杠的路径写法 `/en/basic-text-process`，
  另一个是 `original:` 后面直接换行 ⇒ 空值）。
⇒ **es 已发表译文 34 篇里：24 篇文件名可配 + 5 篇靠 `original` 可配 = 29 篇可对上英文课；5 篇对不上（3 缺字段 + 2 空字段）。**

### 7.5 草稿（在译）8 篇的 `original`（`probe_drafts_orig.html` + `probe_drafts_recheck.html` 两次一致）

两次读数原文：`D1|n=8 h=5 m=3 z=0 e=0 HHHMHHMM` ／ `R1|HHHMHHMM|n=8`
⇒ 8 篇草稿里 **5 篇 `original` 命中 en/lessons**（真正「在译某一英文课」），**3 篇对不上**。

### 7.6 三态表（本轮能站得住的版本）

| 状态 | 判据 | 数量 |
|---|---|---|
| 已发表译文（可对上英文课） | 稿件仓已发表目录 + (文件名 或 `original` 命中 en/lessons) | es 29 / fr 37 / pt 50 = **116** |
| 已发表但 `original` 缺失或为空（待人工确认） | 上一行的补集 | **5（全在 es）** |
| 在译（草稿，`original` 命中） | 草稿目录 + `original` 命中 | **5** |
| 在译但 `original` 对不上 | 草稿目录 + 未命中 | **3** |
| 无译文（英文课未被任何语种覆盖） | 137 篇 en/lessons 的补集 | **本轮未算完，见 §8** |

诚实边界：草稿「未命中」的 3 篇只说明 `original` 不指向 `en/lessons`，**未**排除它指向其它语种
（早前 `jekyll_multilang_commit` 报过 fr 有 2 篇、pt 有 4 篇指向 es 的跨语言引用）。
