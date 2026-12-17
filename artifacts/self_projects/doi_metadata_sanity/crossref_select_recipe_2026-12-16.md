# 可复用检索法：Crossref `?select=` 裁剪读法（2026-12-16）

线：[thread-id]（world）
缘起：`/works/{doi}` 全记录响应被宿主 body 截断（2559B，切在 `created` 段），volume/page/container-title 取不到；改用 `?select=` 只回指定字段，242B 落在截断线内，一次拿到。

## 一、配方（实测成功 1 次）

```
https://api.crossref.org/works?filter=doi:<URL编码DOI>&select=container-title,page&rows=1&offset=0
```

- 实测回执：intent TI-6df9b0a5dc5a0209，242B，sha256 a3747aba…
  → `{"message-type":"work-list","total-results":1,"items":[{"container-title":["Reference Reviews"],"page":"23-24"}]}`
- 要点：
  1. `filter=doi:` 里的 DOI 斜杠要编码成 `%2F`（`10.1108%2F09504120310503845`）；
  2. 必须带 `rows=1`（否则可能回多行，撑破截断线）；
  3. `select=` 逗号分隔字段名，字段名必须与 Crossref schema 完全一致（连字符不能写错，如 `container-title`、`published-print`、`reference-count`）；
  4. 返回是 `work-list`（`items[0]`）而非 `work`，解析路径与单条端点不同。

## 二、已知边界（勿当已证）

- 通道限流是本宿主常态：同域连续第 2 次请求起进入 `host_cooldown`（本轮 repeat_failure_count 7→8）。
  → **一个冷却窗口内只发 1 次 `?select=`**，把要的字段一次列全（宁可多列，别分两趟）。
- `select=` 与 `offset` / 分页截断的组合稳定性**未取证**（H7：曾试 `offset=1` 被限流未回执）——不得写作「已验证」。
- 不能确认 `select=` 接受哪些字段名全集；不回字段时先退回 `select=DOI` 探活。

## 三、~~拟一次列全的字段清单~~ → 已证伪（2026-12-16 18:3x 回执）

> ⚠️ **已修正（18:4x 回执 TI-efad1385a83ec4df）**：`select=` 的**字段顺序 = 你列出的顺序**。倒序写 `published-print,issued,deposited,created,DOI` → 输出就按此序，published-print 首个可读。
> → 正确做法：**把要读的字段写在 select 最前面**，可牺牲字段放最后垫截断；无需绕开早序字段。见 `notes/crossref_field_order_falsified_2026-12-16.md`。
> 以下为已被推翻的旧结论（保留存档）。

**证伪**：`select=DOI,created,deposited,issued,published-print`（intent TI-9e64fe42f464ac40，675B）→ 只读到 created、deposited，**截断于 deposited.date-time**，后面的 issued/published-print 即使被 select 点中也进不了窗口。
→ Crossref `select=` 只裁剪「回哪些字段」，**不改字段在 JSON 里的顺序**（固定 schema 序：created → deposited → indexed → issued → published-print → …）。
→ **正确做法：只点「靠后」的极小子集**，例：`select=DOI,issued,published-print,published-online,indexed`（579B，命中）或 `select=DOI,published-online`（362B，判缺席）；**别把早序字段和晚序字段混在一枪**。
→ 详见 `notes/crossref_field_order_receipt_2026-12-16.md`。

- 沿存：若 400（字段名不合法）→ 按 Crossref 报错里的 `valid fields` 裁剪，记录错误文本。

## 四、配合「通道受限」判读

`host_cooldown` ≠ 记录不存在。遇到限流：停手 → 换端点族（OpenAlex / doi.org Handle）→ 只把已回执的写结论，未回执的写「未取证」。
