# 通道头噪声扣除：jina 镜像首窗的「伪命中」实证（2026-12-19 16:2x）

项目ID：`[project-id]`｜阶段：phase_1_exploration → 阶段二补测

## 一、新拿到的真实回执

| ID | 通道 | URL | 实测 |
|---|---|---|---|
| R5 | public_web_fetch 直连 | gdpr-info.eu/art-13-gdpr/ | 91512B，text_len 仅 168，内容 `Search for: Please wait...` → 直连被 cookie 墙挡 |
| R6 | public_web_fetch → r.jina.ai | r.jina.ai/https://gdpr-info.eu/art-13-gdpr/ | 3774B，text_len=1800（截断），可见摘录 479 字符，sha 0aca3edd… |
| R7 | public_web_fetch 直连 | arxiv.org/abs/2105.10117 | 40996B，首窗只到标题/作者（《Towards Automatic Comparison of Data Privacy Documents》） |
| F5/F6 | web_search ×3、privacy-regulation.eu 与 wikisource 镜像 | — | no_results_found ×3、host_cooldown、global_window_cap |

## 二、沙箱复算（`_sandbox_runs/03_window_budget.py`，returncode 0）

| 页面 | bytes | text_len | 可见摘录 | 可见率 | 头部字符 | 头占摘录比 | 含头命中 | 去头命中 | 伪阳性 |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| gdpr-info Art.13 (jina) | 3774 | 1800 | 479 | 26.6% | 258 | 53.9% | C2, G1 | G1 | **C2** |
| google privacy (jina) | 59130 | 1800 | 480 | 26.7% | 120 | 25.0% | C1, C2, G3 | C1, G3 | **C2** |

- **伪阳性来源**：jina 镜像正文前固定带 `Title: … URL Source: https://…` 元数据头。探针词 `source`（C2「信息来源」）在两头里都命中 `URL Source:` 的 `Source`，两页双双伪命中。
- gdpr-info 的头更长（258 字符，因为标题里含 "data subject / Regulation / General Data Protection" 等通用词），头部已吃掉可见摘录的 **53.9%**；实测该头含 `data subject`、`regulation`、`general`、`protect` 等噪声词。
- 去头后：Art.13 首窗只命中 **G1（controller）**，因为窗口仅到"controller shall … provide the data subject with all of the following information: 1."，逐项清单 (a)–(f) 没进窗 → **G1–G13 逐项措辞仍未外部验真**，但条文标题与"controller 须提供全部下列信息"的总括句已被真实回执确认（Art.13 ⇒ 披露义务结构属实）。

## 三、两条硬结论（已落盘）

1. **探针法必须先去头**：任何以 jina 镜像为通道的字段命中统计，须先按 `Markdown Content:` 切掉元数据头，否则 C2 类探针词（source/url/date）会稳定产生伪命中。修正后 Google 种子页的 hit 由 2 变 1（C1 hit、G3 partial 不变），Art.13 的 raw 命中 C2 为纯噪声。
2. **窗口天花板是 1800 且摘录 ≈ 480 字符（26.6~26.7%）**：两个不同域名的页面可见率几乎一致（26.6% vs 26.7%），说明这是抓取器常量，不是页面属性 → 「19 字段全页矩阵」在 public_web_fetch 上不可行，本项目的可交付形态应定为**首窗可读性对照**+**去头探针法**。

## 四、仍未拿到的东西（诚实边界）

- GDPR Art.13(1)(a)–(f) / (2)(a)–(f) 的逐项文句：未取得。所有 13 项仍标 `model_knowledge_unverified`，只能作探索性清单，不能直接下逐字比对结论。
- CCPA/CPRA 6 项：同样未验真（未取得条文回执）。
- 第二、第三家公司的隐私页：未取得任何回执（microsoft/apple 的 jina 请求 host_cooldown）。

## 五、下一步（可证伪）

- A. host 冷却后，单发 1 枪：先把 jina 镜像拿到 gdpr-info Art.13 的**下一窗**（若能指定起点/换全文通道），否则转 eur-lex 的 HTML 版 Art.13（更短、无 cookie 墙）。
- B. 用去头探针法重标 Google 种子页（v1 标注），并在第二家公司隐私页上复测「首窗=信息收集类别」是否普遍。
- C. 若 3 轮内仍无法取得条文逐项文本 → 把清单正式降级为「未验真探索性工具」，报告定稿为首窗可读性对照。
