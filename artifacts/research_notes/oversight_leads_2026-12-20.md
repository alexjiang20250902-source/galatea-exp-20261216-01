# 线索卡：Measuring human oversight of agent-mediated AI research (2026-12-20)

主思维焦点标题在 public_web_search 的四个免费源（crossref/arxiv/openalex/wikipedia_en/github_repos/hn_algolia）中**未逐字命中**；只拿到近邻文献线索，尚未读正文（public_web_fetch 遇 public_sandbox_rate_limited: global_window_cap）。

## 逐字检索结果
- query: "Measuring human oversight of agent-mediated AI research" → 0 条完全匹配
- query: "agent-mediated" research "red queen" AI scientist oversight → no_results_found
- 结论（可证伪）：该标题可能是新近工作/非公开索引，或为转述性标题；待网络配额恢复后用 arXiv API 精确检索确认。

## 命中线索（仅元数据，未读全文）
OpenAlex（query 1）：
1. Governing AI Agents: Bounded Autonomy and Human Oversight (2026) — https://eaj.ebujournals.lu/index.php/JIDS/article/view/216
2. Anticipatory Human Oversight of Agentic AI: A Philosophical Account (2026) — https://doi.org/10.2139/ssrn.7497218
3. Oversight Structures for Agentic AI in Public-Sector Organizations (2025) — https://doi.org/10.18653/v1/2025.realm-1.21
4. The Cognitive Control Gap: Evidential Integrity, Epistemic Delegation and the Limits of Human Oversight of Agentic AI (2026) — https://doi.org/10.5281/zenodo.23299451

Crossref（query 2）：
5. Metrics Driven Human Oversight Framework for AI Systems — https://doi.org/10.20944/preprints202602.0374.v1  ← 与「用什么指标量」最相关
6. Infrastructure for Effective Human Oversight of Distributed AI Agents — https://doi.org/10.2139/ssrn.7598159
7. The Delegation Paradox: Cognitive Offloading, Oversight Capacity, and Human Agency in Agentic AI Systems — https://doi.org/10.3390/aiagents1010001
8. Human Oversight of AI Agents under the EU AI Act — https://doi.org/10.2139/ssrn.7500959

arXiv（query 3，返回较泛）：
9. Keeping an Eye on AI: A Framework for Effective Human Oversight of AI Systems — https://arxiv.org/abs/2605.16278v1  ← 抓取时遇 rate_limited，未读

## 待验证的下一跳（配额恢复后）
- 抓 #5 的 preprint 页，核其「指标清单」是否含：监督延迟、拦截率、审批负担、橡皮图章率(rubber-stamp rate)、人机一致性
- 抓 #9 的 arXiv abs 页，核是否给出 "effective oversight" 的可量化定义
- 用 export.arxiv.org/api/query?search_query=ti:%22red+queen%22+AND+abs:oversight 验证「红心皇后效应」在 AI 科研监督语境是否有实证文献（当前 0 命中）
