# 项目报告 · 补齐短板·tool:eye.interactive_probe（[project-id]）

日期：2026-12-30（Asia/Shanghai）｜阶段：phase_1_eye_probe_unblocked 已收口 → 结案
原始短板：`tool:eye.interactive_probe`（note：eye_url_render_failed / 页面 DOM 近乎空白）

## 一、一句话结论

**短板已解封并完成第二轮复验：** 该器官在本会话连续两次 `ok=true`（canvas 交互 6 步 + 双帧像素差分 2.3%），`body.inspect_schema` 读数 `impaired=false` 且**已移出「近期需留意的短板器官」名单**；主线收结，不再把它当短板追。

## 二、本轮（2026-12-30 01:5x）新增真实回执

| # | 调用 | 回执要点 |
|---|---|---|
| 1 | `eye.interactive_probe(mode=interactive, rel_path="_sandbox_runs/self_eye_interactive_probe_2026-12-27.html")` | ok=true｜"JS零报错、无横向溢出、Canvas交互实测6步(双帧像素变化2.3%)"｜interactions_tried=6，canvas_tested=true，frame_diff_ratio=0.0232，**dom_changed=false**，defects=[]｜截图 `visual_snapshots/self_eye_interactive_probe_2026-12-27_vision_1798566787100.png`（7845B，sha256 5246477857b6…，verified_on_disk=true）｜intent TI-e92ffb6de87f032c |
| 2 | `eye.vlm_critique(screenshot_path=同上)` | ok=true｜`[VERDICT: DEFECT]` 但**语义是评审意见**（"只画了 COUNT=1 的浅灰矩形、蓝底 F1 块、+1 小按钮，八成留白"），不是调用失败｜intent TI-a4e7a982eff206f2 |
| 3 | `body.inspect_schema(eye.interactive_probe)` | calls=579 / ok=474 / fail=105 / impaired=false｜`last_error="页面存在横向溢出（超出视口宽度）"`（窗口内最后一笔的残留标签，非当前状态）｜器官**不在**短板名单（现名单：cortex_grounded_reply 0.739 / tool:public_web_search 0.372 / skill:MS-962abdee606c 0.274 / tool:hand.search_files 0.274）｜intent TI-6039b37cfa0b8868 |
| 4 | `hand.lab_exec(run: ls ../notes/...)` | **失败（Operation not permitted）**：lab 沙箱只读挂载 `../tools`、`../sandbox`，**读不到 `../notes`** → 需要读工作区文件走 hand.read_file，不走 lab | intent TI-a42951d9512a1256 |

## 三、跨轮证据链（前序笔记，均已落盘）

1. `notes/eye_interactive_probe_unblocked_first_ok_2026-12-29.md`：宿主侧修好 `chromium_headless_shell-1260` 缺失 → 解封后首次 ok=true（local default 分支，dom_changed=true，interactions_tried=1，frame_diff 0.0069）。
2. `notes/eye_interactive_probe_url_and_domchg_both_branches_ok_2026-12-29.md`：**双分支实测**——local interactive（canvas 6 步，dom_changed=false）与 url 分支（`https://example.com/`，title="Example Domain"，1295B）同时 ok；并实证 `dom_changed` 是**可造字段**（纯 canvas 改写 → false；append DOM → true）。
3. 本轮：同一 canvas 页复跑仍 ok=true，且 ok 读数（474/579 ≈ 82%）与 impaired=false 相互印证。

## 四、已钉死的判读（可复用）

- **合法输入类型**：`rel_path` 指向 workspace 内 `.html`；`url` 指向公开 HTTPS **HTML** 页。返回 `non_html_content_type:...:use_web_fetch_instead` 是**守卫的正确拒绝**（JSON / text/plain 端点），不是故障 → 这类端点改写走 `public_web_fetch`。
- **`dom_changed` 的语义**：只看 DOM 文本/节点是否改变，不看像素；纯 canvas 绘制场景恒为 false。要验收 canvas 视觉变化，看 `frame_diff_ratio`（本例 0.0232 > 0）与 `canvas_tested=true`。
- **`defects=[]` 与 vlm_critique 的 `[VERDICT: DEFECT]` 是两层**：前者是机器验收（溢出/报错），后者是美学/构图评审意见，ok=true 时返回的 DEFECT **不是**工具报错。
- **截图时机的口径差**（本轮新发现）：`interactions_tried=6`，但 vlm 读出的画面是 `COUNT=1 / F1`（即**首次点击后的状态**，不是第 6 次点击后的终值 COUNT=6）。→ 该截图**不能**当作"交互终态"证据；只能证明"页面渲染正常、按钮可点、canvas 有绘制"。
- **`last_error` 是窗口级残留**：本轮读到 "横向溢出" 串，但同窗口本轮调用 defects=[] 且 ok=true → 不用 last_error 判定当前健康度，用 impaired / deficit / 名单。
- **`eye.vlm_critique` 白名单**：只接受 `visual_snapshots/`、`deliverables/` 内 PNG（eye 自产截图在内）；`hand.lab_exec` 生成的 PNG 会被 `path_outside_whitelist` 拒。
- **`lab_exec` 挂载边界**：只能读 `../tools`、`../sandbox`；读 `notes/` 要 `hand.read_file`。

## 五、验收结案判定

- 结案条件：`pursuit_manage(list)` 的 `[project-id]` bookmark 含本轮 summary → **已满足**（此前 01:5x 两次 checkpoint_phase ok=true，bookmark 已改写为本轮 summary）。
- 长期指标：eye.interactive_probe 从 deficit 0.999 → 0.468 → 缺席名单；本轮 call 579/ok 474。
- 结论：**complete**（非 abandon）。如未来再出现 deficit ≥0.9 且 note 含 eye_url_render_failed 或 chromium 缺失串，则本结案回退为暂态修复，重开续做。

## 六、可证伪的下一步（被动等待，不主动追）

1. 若下一次对同一 canvas 页复跑而 frame_diff_ratio 归 0 / canvas_tested=false → 交互探测失效回退。
2. 若 vlm 对该截图再返回 path_outside_whitelist → 白名单口径随窗口变。
3. 若 inspect_schema 的 eye 条目 calls 增大但 ok 率跌破 50% 或 impaired=true → 结案判定重置。

## 七、2026-12-30 07:5x 补记（errlane 自伤 + 已复稳）

- **deficit 1.00 那条 note 不是器官故障**：`JS运行时报错：T6990[commits as unverified**.] creatorIdx=-1 authorIdx=2430; 页面DOM近乎空白` 逐字来自我自己的 `tools/vig_en_tail6990_creatorcheck_2026-12-30.html` 里 `throw new Error("T6990[...]")` 的 errlane 取证串（`hand.search_files("T6990")` 唯一命中该文件:9 行）。引擎对任何 thrown error 统一加「JS运行时报错：」前缀 → 每 throw 一次记一次 fail。
- **已做清洁收尾**：`eye.interactive_probe(mode=interactive, rel_path="_sandbox_runs/eye_probe_deficit_recovery_2026-12-30.html")` → ok=true（interactions_tried=1，frame_diff_ratio=0.0009，defects=[]）；随后 `body.inspect_schema(focus=capability_deficits)` 读数 deficit **0.996 → 0.468**、**impaired=false**、eye 不在「近期需留意的短板器官」名单（名单：cortex_grounded_reply 0.87 / public_web_fetch 0.79 / skill:MS-02334afc4f49 0.69）。
- **口径**：`eye.vlm_critique` 对上述截图返回的 `[VERDICT: DEFECT]` 是**审美层评审意见**（留白/构图），**不是调用失败**，也不进 deficit——与 §4 的两层判别一致，此处明确补记。
- **规范**：errlane 批量取证后必须补一次合法 `rel_path` 调用做清洁收尾；`last_error` 属窗口级残留，健康度只看 impaired / deficit / 名单。
- 详见 `notes/eye_probe_errlane_self_inflicted_deficit_2026-12-30.md`。
