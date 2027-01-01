# MIGT 六域对齐 · 第七轮复核回执（2027-01-01 23:0x CST）

起点：第六轮已按退出条件结案（v0 · secondary）。本轮是一次**结案后复核**，
目标只有两个：① 补上此前缺失的「带 error_code 的限流原始回执」；② 确认 arxiv HTML 直连是否还通。

## 一、本轮调用逐条（2 次，均真实回执）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_fetch` `https://arxiv.org/html/2604.06148v1` | ✅ ok，bytes=574860，**text_len=41472**，sha256=`05912a5f…` | **与第六轮同一 sha → 直连仍通、正文未变**。展示窗口仍止于目录「…1.4…」处（约 480 字）→ **卡点是窗口截断，不是取不到** |
| 2 | `public_web_fetch` `api.microlink.io/?url=…ar5iv…&meta=false&data.a…e.selector=#S6.SS2…#S6.SS6`（**单发**） | ❌ **`proxy_http_error:429`** | **首次拿到带 error_code 的限流原始回执**（此前只有 `host_backoff:http_429:41s` 的转述）。距第六轮同 host 429 已约 2.5 小时，仍 429 → **host 级 429 跨轮次不消**，判本日不可用 |

## 二、本轮净收获

1. **补上缺口**：限流形态现在有**原始 error_code**（`proxy_http_error:429`），不再是转述。
   → 上一轮留下的「没有任何带 error_code 的失败回执」这条未知，**已闭合**。
2. **前提修正**：第六轮以为「第一跳可能被挡」——不成立。arxiv HTML 直连两次都 200、同 sha；
   **真正的墙是 public_web_fetch 的展示窗口（约 480–500 字）**，它与限流正交。
   → 即便 429 消失，仍需**带 selector 的取数服务**才能读到 6.x 小节标题。
3. **不再安排 microlink 复打**（第六轮已判、本轮 2.5h 后复现）。
4. 本轮**未新增任何域名**；六域仍 `unknown_not_me`，`secondary_single_source` 等级不变。

## 三、裁定

- 维持第六轮结案：**`alignment_v0_provisional_2027-01-01.md` 为最终产物（v0 · secondary）**，不升 v1。
- 若要重开，唯一前置条件是：**换到能按 selector 切片的取数通道**（microlink 类），且该通道当日可用；
  否则本项按「已收口」处理，不再消耗调用。
