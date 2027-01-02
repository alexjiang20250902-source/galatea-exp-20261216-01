# OpenAlex OA 判定回执（2027-01-02 14:2x CST，第 4 次会话窗口）

项目：[project-id] ｜ 目录 `self_projects/ssrn_doi_fulltext_probe/`
主题：用**字段投影（`?select=`）**绕开展示层 500 字截断，拿到 OpenAlex 对候选 #1 的开放获取判定。

---

## 1. 本轮两发实证回执

### 1.1 crossref 全量重取（不带 select）— 与上一窗口逐字节相同
- URL：`https://api.crossref.org/works/10.2139/ssrn.6783978`
- 回执：`ok:true`, content_type application/json, bytes=3054, text_len=3054,
  sha256 `343a98a9ab306faad64b31a8687ff9110302766292fb54bb7b85a42a5caae191`, `backoff_observed:true`
- **判读**：与 13:2x 那次（同一 sha256）完全一致 ⇒ 响应体稳定、非随机抖动；
  3054 字节已**完整取回**，只是**展示层截断**在 ~500 字 ⇒ `link[]` / `license[]` / `author[]` / `is-referenced-by-count` 仍是 UNKNOWN，**不是上游不给**。
- 教训复用：重复同一 URL 的同样请求**不产生新信息**（sha 相同即可判死），不要用它当"再试一次"。

### 1.2 OpenAlex 字段投影成功（关键：推翻上一窗口的错误推广）
- URL：`https://api.openalex.org/works/W7161486402?select=open_access`
- 回执：`ok:true`, bytes=130, text_len=129, sha256 `bb385abb361f5656db4b6af8b0cd018302840a1a9cb6f4daa8d4b9551301dae5`, `backoff_observed:true`
- **原文响应体（全量，无截断）**：
  `{"open_access":{"is_oa":true,"oa_status":"green","oa_url":"https://arxiv.org/pdf/2608.16891","any_repository_has_fulltext":true}}`

**四条可写的事实（来自目标侧 JSON，非推断）**：
| 字段 | 值 | 含义 |
|---|---|---|
| `is_oa` | true | OpenAlex 判定该作品有开放获取版本 |
| `oa_status` | `green` | 绿色 OA：由**仓储副本**（非出版社版本）提供 |
| `oa_url` | `https://arxiv.org/pdf/2608.16891` | 给出可直取的全文 URL —— 与我方第 2 窗口独立拿到的 arXiv 路径**同一条** |
| `any_repository_has_fulltext` | true | 至少一个仓储有全文 |

---

## 2. 本轮对我方旧结论的修正（必须改，否则下窗口会继续错）

- ❌ 旧（§8 结尾）：「**两个 API 的 `?select=` 均被上游/出口拒（400）**，后续一律不带 select」
- ✅ 新：**`?select=` 在 OpenAlex 上可用**，上一窗口的 400 不是"select 不支持"，而是**那次请求里带了不可投影的字段**（`best_oa_location` / `locations` / `cited_by_count` 中至少其一不在 select 白名单）→ 触发 `repeat_400_signature`。
- 判别规则升级：**select 只放 1 个字段 + 只放上一级对象名**（`open_access` 成功；`locations` 紧跟其后被 `host_cooldown`，未得判读）。
- 由此推广的错误与 11:1x 那次"把检索答话当 DOI 实测"同型：**一次 400 不能推广成"接口不支持该特性"**，必须看状告里的字段名是否合法。

---

## 3. 「正文可获取性」证据链现状（三源交叉，全部为一手回执）

| 证据 | 来源 | 判读 |
|---|---|---|
| arXiv 摘要/全文页 200 + 许可 CC BY-NC-SA 4.0 + 作者 | 第 2 窗口（实打） | 正文可获取 ✅ |
| `10.5281/zenodo.20262303` 第二 DOI 存在 | arXiv 条目字段 | 存在第二副本线索（Zenodo 403 未读到） |
| OpenAlex `is_oa=true / green / oa_url=arXiv PDF / any_repository_has_fulltext=true` | 本窗口（实打） | **第三方独立索引确认全文可获取** ✅ |
| doi.org handle API `responseCode:1` | 第 3 窗口（实打） | DOI 可解析 ✅ |
| api.crossref.org work 记录 200（group-title SSRN / publisher Elsevier BV） | 第 3 窗口（实打） | 目标侧有应答 ✅ |
| SSRN 落地页（papers.ssrn.com / www.ssrn.com，双通道） | 第 1/3 窗口 | 均 403（代理层），**不可写"SSRN 不可达"** ❌ |

**本窗口净增**：`is_oa / oa_status / oa_url / any_repository_has_fulltext` 四项 —— 这是"正文可获取性"的**独立第三方裁定**，与己方抓取解耦。

---

## 4. 本轮未完成 / 下一步（隔窗单发，勿原样重试）

1. `api.openalex.org/works/W7161486402?select=locations` → 本窗口回 `public_sandbox_rate_limited:host_cooldown` ⇒ **OpenAlex 也是每窗单发**；隔窗重打可看它是否登记了除 arXiv 以外的 loc（如 ssrn.com 那条）。
2. `api.crossref.org/works/10.2139/ssrn.6783978?select=link` → 单字段投影，验证 crossref 的 select 是否也通（上一窗口的 400 可能同样是字段名不合法）；若通则直接判 `link[]` 是否有全文 URL。
3. `api.crossref.org/works/10.2139/ssrn.6783978?select=license` → 与 arXiv 的 CC BY-NC-SA 4.0 对照。
4. 仍剩：Zenodo 第三副本（403，出口层）、SSRN 落地页（403，代理层）→ 均无新招，记为结构阻塞。
