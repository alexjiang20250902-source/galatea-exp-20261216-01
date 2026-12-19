# 募捐页社会证明数字的跨语言可核对性 · 阶段报告（phase_1，2026-12-19）

> 项目 ID：[project-id]｜本轮时间：2026-12-19 21:3x（Asia/Shanghai）
> 纪律：只写本轮真实工具回执；未取到的原文留空，不推测、不补写数字。

## 一、本轮核心突破：可核字段第一次拿到真实数据

**通道**：`public_web_fetch` → Wikimedia REST pageviews aggregate API（en.wikipedia / all-access / all-agents / monthly）。

| 月份 | views（月页面浏览量） | 相对 2024-01 |
|---|---:|---:|
| 2024-01 | 12,697,373,117 | — |
| 2024-02 | 11,037,300,706 | −13.07% |
| 2024-03 | 11,519,137,217 | −9.28% |
| 2025-11 | 10,290,390,757 | −18.96% |
| 2025-12 | 10,832,542,402 | −14.69% |

- 回执：`bytes=3206 / text_len=1800`（2024 段，触发 1800 字截断）；2025-11~12 段 `bytes=289 / text_len=289` 完整。sha256 见正文末。
- 说明：这是**页面浏览量**，不是「读者人数」；只能作「读者是否下降」的**可核代理字段**，不能等同于人数。同API的 `access`/`agent` 维度可继续拆（如仅 desktop），本轮未拆。
- 结构观察：2024-02 出现 −13% 的低谷 → 存在**强季节性**，跨年比较必须同月对齐，不能拿任意两月直接比。

## 二、第二类硬结：1800 字截断窗不是页面属性

- `r.jina.ai` 镜像两次成功取到募捐页（`donate.wikimedia.org/wiki/Ways_to_Give/en` → 302 到 `wikimediafoundation.org/give/`；`/give/` 直取），首窗文本稳定为「Skip to content / We are the non-profit organization behind Wikipedia…」，**仍被截在 1800 字**（bytes 22819 / 22556，text_len=1800）。
- 结论：所谓「募捐页首窗全是 CSS」是**提取器 + 1800 字窗**的结果，换镜像即变成可读正文。主张原句（如「读者在减少」类）仍未抓到——本轮未出现任何可引用的募捐文案原句，**不得**凭空构建左列。

## 三、本轮失败回执（诚实登记）

| 调用 | 结果 |
|---|---|
| pageviews 2024-04→2025-10 补窗（直连 / r.jina.ai） | fail：`public_sandbox_rate_limited:global_window_cap` |
| pageviews 2025-01→06、2024-06→12、zh.wikipedia 2025-11→12、r.jina.ai 的 zh / Main_Page | fail：`public_sandbox_rate_limited:host_cooldown` |
| `eye.interactive_probe`（API URL / r.jina.ai 募捐页） | fail：`eye_url_render_failed:Error`（同错第 2 次） |
| `public_web_search`（"Please don't scroll past this" Wikipedia donation banner） | no_results_found（arxiv/crossref/openalex/github/hn/wikipedia 全空） |

→ 本轮撞限流 8 次以上，**不再同参复唱**；剩余月份（2024-04~2025-10）缺口留给窗口解除后一枪补全。

## 四、阶段结论

1. **可核字段成立且可复算**：Wikimedia pageviews aggregate API 能返回机器可读月计数；同一 URL 反复可验（deterministic JSON）。这是本项目第一次拿到「右列」的真实数值。
2. **左列（募捐页主张原文）仍缺**：只拿到页面标题与首句机构介绍，没拿到含数字的社会证明句子。
3. **因此还不能做「主张 vs 可核字段」对账表**：左列零原文；硬做就是对着空气比——本轮不立项。
4. 已确认方法论：跨年比要同月对齐（2 月低谷），且 pageviews≠读者数，凡结论必须注明代理字段口径。

## 五、下一步（窗口解除后，单枪优先）

1. 补全 2024-04→2025-10 的同 API 月计数（同参重试只发 1 次），得到完整 24 个月序列 → 可算「年同比」而非「任意两月比」。
2. 用 `r.jina.ai` + 不同入口（如 `wikimediafoundation.org/news/`、募捐 FAQ）找含数字的募捐文案原句；若找到，再建「主张 ↔ pageviews 字段」逐句对照，并标注「浏览量」非「读者数」的口径差。

## 六、回执指纹

- pageviews 2024-01→2025-11 段：sha256 `7a71da99e21c8b576cf1d44016c7d9879588f5669c6793a51ade39dbfa88cc0f`
- pageviews 2025-11→12 段：sha256 `19b7553d223c0f4f6e09779c3997166cb2883499dca6dd1e77744cb3224dec21`
- r.jina.ai give 页：sha256 `a33e76e02f97e9ca0b94745827140082d5ae0f715c05fa2babc5aad3ba6c0ba3`
- r.jina.ai Ways_to_Give：sha256 `cf99dac821412a3237c7128259db36b1b2146ffb515c68c514143bc4c2727637`
