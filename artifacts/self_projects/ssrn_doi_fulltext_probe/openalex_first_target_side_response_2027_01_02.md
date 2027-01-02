# 首次目标侧响应：OpenAlex 认得 10.2139/ssrn.6783978（2027-01-02 12:2x CST）

- 项目：[project-id] ｜ 目录 `self_projects/ssrn_doi_fulltext_probe/`
- 前置：`project_report.md` §4 第 2 条「换 api.crossref.org 主路」——本次 crossref 仍 `host_cooldown`，改走 openalex 成功。

## 1. 真回执（public_web_fetch，ok:true）

- url：`https://api.openalex.org/works/doi:10.2139/ssrn.6783978`
- content_type：application/json ｜ bytes=15944 ｜ text_len=15943 ｜ sha256=`16b22dad54b01a5f8dbfcc54964d53a96f286aab6b6505e57f63e83f07879dd4`
- 字段（仅首屏可见部分，原文被我方显示层截断）：
  - `id` = `https://openalex.org/W7161486402`
  - `doi` = `https://doi.org/10.2139/ssrn.6783978`
  - `title` = `Runtime Governance for Agentic AI: Action-Boundary Control with Trusted Provenance and Fail-Closed Execution`
  - `publication_year` = 2026 ｜ `publication_date` = `2026-05-17` ｜ precision=day
  - `alternate_titles` = []

## 2. 这条回执买到了什么

- 候选表第 1 条 DOI **在 OpenAlex 的 DOI 解析里存在**，且带**精确到日的出版日期 2026-05-17**（crossref 检索层的 `published` 字段全空 → 此处补齐）。
- 这是本项目**第一条目标侧 200 应答**：此前 12 次全是出口层 `host_cooldown / host_backoff`。
- 也**推翻**了 2027-01-01 那份笔记里「api.openalex.org 被 429 持久锁」的悲观读法：同主机在约 1 小时后即正常回 200（`backoff_observed:true`）。

## 3. 不可写

- ❌ 「有开放全文」——`is_oa` / `best_oa_location` / `locations` 三个字段被截断，**尚未读到**。
- ❌ 「被引次数」——`cited_by_count` 未读到。
- ❌ 「6 个 DOI 都可达」——只测了第 1 条；第 2–6 条未测。
- ❌ 「crossref 主路失败」——crossref 仍是 `host_cooldown`，属出口层，不是目标答复。

## 4. 下一步（可证伪）

1. 同主机单发 `?select=is_oa,open_access,best_oa_location,locations,cited_by_count,type`（小载荷），拿 OA 判定 → 这是「正文可获取性」的第一手证据。
2. 若仍 `host_cooldown`：等一个窗口后单发；不要连续重试（会复现 `global_window_cap`）。
3. 用同一手法扫第 2–6 条 DOI（每条单发、间隔开），得到 `is_oa` 分布。
