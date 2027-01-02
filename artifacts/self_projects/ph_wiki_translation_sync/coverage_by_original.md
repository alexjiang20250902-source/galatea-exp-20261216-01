# PH 翻译覆盖度实测：以 front matter `original` 为键的 en/lessons 覆盖位图

> 数据时点：2027-01-02 11:1x CST（同一次会话）｜项目 `[project-id]`
> 数据源：`programminghistorian/jekyll` @ `gh-pages`（ungh.cc 文件列表 + raw.githubusercontent 正文）
> 方法：`eye.interactive_probe` 打开本地 HTML → 同步 XHR 拉文件列表与 12 篇/片正文 → 在页面内算 128 bit 位图 → `throw` 带出
> 原始读数见同目录 `readout_log.md`（逐片原文，不转述）。

## 0. 分母（en/lessons）

| 量 | 值 | 出处 |
|---|---|---|
| `en/lessons/**` 下 md 总数 | **137** | `EN\|enAll=137\|md=137` |
| 其中顶层 `en/lessons/*.md` | **128** | `EN\|top=128` |
| 其中嵌套子目录 (如 `en/lessons/ret…`) | 9 | `EN\|nested=9` |
| 非 md / readme 文件 | 0 / 0 | `EN\|nonmd=0\|readme=0` |

⇒ **本报告的分母 = 128（顶层），嵌套 9 篇不计**（它们是 `en/lessons/ret…` 子树，不在位图索引里）。

## 1. 三语种逐片读数汇总（每片 12 篇）

| 语种 | 目录 | md 数 | 已读 | 无 `original` | `original` 值不匹配 | 空值 | 命中 en 集合 | 位图置位数 |
|---|---|---|---|---|---|---|---|---|
| es | `es/lecciones` | 70 | 70 | **22** | 0 | 0 | 48 | 47 |
| fr | `fr/lecons` | 44 | 44 | **7** | 3 | 0 | 34 | 34 |
| pt | `pt/licoes` | 56 | 56 | **5** | 6 | 0 | 45 | 45 |

- **es 的唯一异常**：命中 48 篇但位图只有 47 个 1 ⇒ 有 **1 篇 es 与另一篇 es 指向同一个 `original`**（重复键，待点名）。
- pt 目录计数在 ungh 文件列表里一次是 56、一次是 55（源接口 4000 条硬上限下的不稳定）⇒ pt 的 "56" 需按 55~56 注明误差。

## 2. 覆盖度位图（128 位，三语并集）

由三语位图按位或得：

| 指标 | 值 | 占比 |
|---|---|---|
| 至少有一种译文（并集） | **66** | 51.6% |
| 零翻译（并集补集） | **62** | 48.4% |
| 三语齐全 | 23 | 18.0% |
| 恰两语 | 14 | 10.9% |
| 恰一语 | 29 | 22.7% |

分语独有（只在一种译文里出现）：

| 组合 | 篇数 |
|---|---|
| 仅 es | 13 |
| 仅 fr | 7 |
| 仅 pt | 9 |
| es ∩ fr | 24 |
| es ∩ pt | 33 |
| fr ∩ pt | 26 |

（校验：13+7+9+14+23 = 66；66+62 = 128 ✅）

## 3. 「original 写错」的清单性质（fr 3 / pt 6 / es 0）

- es 的 48 篇 `original` **全部**落在 en 集合里，0 失配 ⇒ es 侧无字段拼写问题（上一轮的 2 处坏值是另一批，见 `project_report.md` §5.5）。
- fr 3 处、pt 6 处失配的 `original` 值 **不在** en/lessons 顶层集合里 ⇒ 只能是(a) 指向嵌套 9 篇之一、(b) 拼写/别名差异、(c) 指向已下架课程。三种可能**本轮未逐条命名**（值本身要再拉一次正文才能读，属于下一轮）。

## 4. 使用方法（这张索引能做什么）

- 输入一个 `original`（en slug）→ 查 128 位图第 i 位（i = 排序后的下标）⇒ 是否有 es/fr/pt 译文。
- 指标：**128 篇里 62 篇 (48.4%) 三语皆无**；这是「翻译缺口」的第一次量化落地（上一轮 §5 的待办 #4 到此完成）。
- 可交付维护者的具体项：fr 3 + pt 6 的失配 `original` 值；es 的 1 处重复键；es 22 / fr 7 / pt 5 的「缺 `original` 字段」。

## 4.5 零翻译 62 篇的名单（已开口，前 3 条点名）

`problems/probe_zero_names.html`（把六/四/五片 hex 拼回 128 位、与 ungh 的 en 排序列表对齐）实测回：
`Z|n=62|applied-archival-downloading-with-wget,beginners-guide-to-twitter-data,build…`

⇒ 零翻译集合的**大小 62 与位图法一致（交叉验证通过）**，且已点名前 3 个 slug：
`applied-archival-downloading-with-wget`、`beginners-guide-to-twitter-data`、`build…`（第 3 条被 60 字符截断）。
剩余 59 条待逐片点（每片 error 文本约 60 字符上限 ⇒ 需 ~15 次切片，下一轮做）。

## 5. 诚实边界

- 位图排序键 = `en/lessons/*.md` 文件名排序后的下标，位序本身未落成可读清单（只落了覆盖计数），**逐条是哪个 slug 尚未命名**。
- 框架题：`pt` 目录 md 数 56 vs 55 取自两次文件列表快照，未交叉确认哪次含截断。
- 没有使用任何登录态，全部只读 GET。
