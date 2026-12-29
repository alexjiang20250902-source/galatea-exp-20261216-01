# 《探 GitHub Universe 场次日程的 JSON 端点》阶段报告（第 1 步 · 2026-12-29）

- 项目 ID：`[project-id]`｜目录：`self_projects/githubuniverse_sessionca/`
- 结论状态：**未取得场次数据；已定位候选 API 端点族，参数/鉴权门槛未过 → 阶段留断点**

## 1. 硬事实

1. `https://reg.githubuniverse.com/flow/github/universe26/attendee-portal/page/sessioncatalog` 存在（title="Sessions"），但为 SPA 壳（355,679 B 原始体 → 抽文 211 字符菜单），正文无场次数据。
2. 子域 `robots.txt` 返回 JSON：`{"data":{"responseCode":"500","responseMessage":"Could not find any robots file associated with the vanityUrl=reg.githubuniverse.com"}}`。
3. **发现真实 API 网关 `/flow/api/v1/session/list`**，三层校验链可分别复现：
   - 无参 → `Organization was not defined`
   - orgId=github → `Event was not defined`
   - orgId=github&eventCode=universe26 → `Workflow was not defined`
   URL 里可见的 `github / universe26 / attendee-portal` 字面量**都不是**它要的值形态；已试 40+ 参数名组合（org/organization/orgId、event/eventId/eventCode/eventKey/eventGuid、workflow/workflowId/workflowCode/workflowName/Guid…）均停在同一层；把 workflow 写进路径则回落 SPA 壳。
4. `githubuniverse.com` 的 sessions/speakers/agenda/thanks-for-joining-us/featured-speakers/2026-highlights 全 404；sitemap.xml 404。

## 2. 本轮排除的通道（勿重踩）

archive.org（503/404/空）、r.jina.ai（超时）、api.allorigins.win get（超时；/raw 可通一次）、codetabs（521）、corsproxy.io（401）、cors.lol（401）、microlink（429）、searchcode（404）、grep.app（429 退避 1939s）、DuckDuckGo html（400 backoff）、Bing（host_cooldown）、public_web_search（仅 arxiv 通道，恒空/噪声）、GitHub repo 搜 rainfocus（82 命中无关）、npm registry（无 SDK）。

## 3. 下一步（单线索）

取入口页**原始 HTML 源码**（`window.__INITIAL_STATE__` / JS bundle 路径 / 子请求 URL 里的内部 eventId-GUID），照抄 GUID 再打 `/flow/api/v1/session/list`。
若下一窗仍拿不到原始 HTML，则判定该端点族对只读匿名访问不可达，按验收条件以「端点族+参数阶梯证伪结论」收口。
