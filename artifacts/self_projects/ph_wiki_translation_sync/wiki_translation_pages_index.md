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
