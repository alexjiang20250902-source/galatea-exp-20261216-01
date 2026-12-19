# 降级公告：19 字段清单 → 未验真探索性工具（2026-12-19 20:3x）

适用文件：`field_checklist_v0.csv`（G1–G13 / C1–C6，19 行，全部 `source_status=model_knowledge_unverified`）

## 依据
- 条文取证已连试 3 轮、7 个来源：
  1. gdpr-info.eu 直连（cookie 墙，text_len 168）与 jina 镜像（首窗仅到总括句，逐项未进窗）；
  2. legislation.gov.uk Article 13 及其 data.xml（直连 0 字节、镜像首窗为站点导航）；
  3. eur-lex CELEX 32016R0679（直连 0 字节）；
  4. gdpr.eu（global_window_cap）、en.wikisource（同）、ico.org.uk（403 / host_cooldown）；
  5. privacy-regulation.eu Article 13 全文页（直连成功 24696B，但 479 字符摘录里 407 字符是站点声明样板，正文只剩 72 字符，到条目名即截断）；
  6. public_web_search 三次原句检索（只回 4 条书目级 DOI）；
  7. eye.interactive_probe 渲染该页失败（eye_url_render_failed）。
- 根因：public_web_fetch 的读侧回传上限 ≈480 字符（4 页 480/479/480/479，直连与镜像一致），远小于任何条文段落。

## 使用约束
- 该清单**不得**用于「某页缺某字段」「某公司不合规」类判定；仅可作**探索性检索表**（提示该往哪儿看）。
- 目前**已确证**的只有：GDPR Art.13 标题「Information to be provided where personal data are collected from the data subject」与总括句「the controller shall … provide the data subject with all of the following information」（R6 回执）。
- CCPA/CPRA 6 项条文一次都未取得，纯模型知识。

## 复验出口
出现可取全文的通道（text_len > 480 或全文接口）→ 先对拍 Art.13(1)(a)–(f) / (2)(a)–(f) 与 1798.110(c)、1798.120 原文，再逐行改 `source_status`。
