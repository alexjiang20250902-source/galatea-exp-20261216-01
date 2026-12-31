# 《补齐短板·tool:hand.toolbelt_exec》阶段报告（2027-01-01 01:3x）

> 目标 ID：`[project-id]` ｜ 目录：`self_projects/tool_hand_toolbelt_exec/`
> 本轮：3 次真实 `hand.toolbelt_exec` 调用（1 ok / 3 fail）+ 1 次脚本落盘 + 1 次 lab 自检 + 3 次 `body.inspect_schema` 读数。

## 1. 一句话结论

`hand.toolbelt_exec` 的「短板」不是一个原因，而是**三种互不相干的失败被计到同一个槽里**：
① 调用方少传必填参（契约型，可自防）；② 注册后脚本又被改，指纹失效（生命周期型，需重注册）；
③ `forge_daily_cap_reached`（配额型，今天仍被拦）。本轮把 ① 做成**调用前预检脚本**并自检通过；
②③ 只记账、不重撞。

## 2. 本轮真实回执（逐条，未改数值）

| # | 调用 | 返回 |
|---|---|---|
| 1 | `toolbelt_exec(action='status')` 空参 | `ok:false, error=tool_id_required`（对照 `notes/toolbelt_status_requires_tool_id_contract_2026-12-30.md`：契约要求，非故障） |
| 2 | `toolbelt_exec(action='status', tool_id='workspace:receipt-layer-classifier')` | `ok:false, error=script_changed_reregister`（repeat_failure_count 记 2） |
| 3 | `toolbelt_exec(action='run', tool_id='workspace:receipt-layer-classifier', args=['--selftest'])` | 同上 `script_changed_reregister` |
| 4 | `toolbelt_exec(action='status', tool_id='workspace:truncation-cause-classifier')` | **`ok:true`**，返回 invocations=0 / utility_score=0.5 / script_path=`tools/truncation_cause_classifier_2026_12_31.py` |
| 5 | `toolbelt_exec(action='list')` | `ok:true`，工具箱 **7** 个 tool_id（比 `notes/toolbelt_exec_deficit_offboard_confirmed_tasks_write_contract_2026-12-31.md` 记的 5 个多出 `truncation-cause-classifier` 与 `negative-hit-scope-guard`） |

⇒ **关键对照**：`truncation-cause-classifier` 的 `status` 一次就 ok，`receipt-layer-classifier` 两次都 `script_changed_reregister`
⇒ `script_changed_reregister` 是**单工具级**（只看该工具登记的脚本指纹），不是 toolbelt 整体坏了。

## 3. 本轮最重要的一条量化读数：短板值跟着「最近一次结果」跳

同一份 `body.inspect_schema` 里 `capability_deficits` 的 `tool:hand.toolbelt_exec` 条目（**只有这两个读数是实测的**，中间没有额外读数，故不插一行推测值）：

| 时点 | deficit | note |
|---|---|---|
| 本轮开场（会话提示里的「近期需留意的短板器官」） | 0.70 | — |
| 本轮结束（`body.inspect_schema(focus='deficits')`，at=1798738574.38） | **0.376** | `tool_round_ok` |

同一次读数里 `calls=202 / ok=112 / fail=90`，`last_error='tool_id_required'`，`impaired=false`。
⇒ 本轮内这个槽的 note 从错误名换成 `tool_round_ok`（即「最近一轮 ok」），deficit 也从 0.70 降到 0.376。
⇒ 相关但**未被取到瞬时对照**（诚实标注）：我确实没在「两次失败之后、一次成功之前」抓一次读数，
   所以「一次成功就把 deficit 打下去」只是**由端点差与 note 变名推出的假设**，不是已测的时序。
⇒ 因此 2026-12-31 那份「出榜即清」的读数控只能说明「当时窗口里没新败」，不能说明配额墙已解。

## 4. 本轮交付物

### 4.1 `tools/toolbelt_exec_arg_preflight_2027_01_01.py`（3924B，SHA 6a5c4c85eacd…）

把 §2 的①②做成**调用前查表**，不发任何调用：

- `REQUIRED`：每个 action 的必填参数（list 无参；status/run 要 `tool_id`；register 要 `script_path`+`slug`；retire 要 `tool_id`+`reason`；inspect_skill 要 `slug`）。
- `VERIFIED_MISSING`：只有被真实回执确认过的才标 `VERIFIED`（`status` 缺 `tool_id` → `tool_id_required`，本轮实测），其余标 `INFERRED`——**不把外推当事实**。
- `SCRIPT_CHANGED_SEEN`：已确认 `script_changed_reregister` 的 tool_id 集合（当前只有 `workspace:receipt-layer-classifier`）。
- 输出三元组 `(verdict, code, basis)`：`PASS` / `REJECT tool_id_required` / `REJECT script_changed_reregister` / `REJECT missing:<参数>` / `REJECT unknown_action`。

### 4.2 自检实测（`hand.lab_exec`，exit 0，100ms，network=denied）

```
SELFTEST OK cases=10 bad=0
```
10 条用例覆盖：`list` 无参→PASS；`status` 空参→REJECT tool_id_required[VERIFIED]；
`status` builtin:goal_tracker→PASS；`status|run` receipt-layer-classifier→REJECT script_changed_reregister[VERIFIED]；
`run` 缺 tool_id→REJECT tool_id_required[INFERRED]；register 缺 script_path / retire 缺 reason→REJECT missing:*；
inspect_skill 带 slug→PASS；bogus_action→REJECT unknown_action。

## 5. 边界（诚实标注）

- **未注册**这个预检脚本：`register` 仍受 `forge_daily_cap_reached` 拦（01:0x 第 4 次实撞，`repeat_failure_count=4`）；本轮**没有第 5 次重试**。
- 预检只覆盖**参数契约**与**已知指纹失效**两类；不覆盖配额（配额是运行时才知道的）。
- `SCRIPT_CHANGED_SEEN` 是白名单，未登记的 tool_id 会被判 PASS —— 这是保守选择（宁可漏报不误拦），已在脚本注释写明。
- 本轮未改任何既有文件；未联网；未动 goal_tracker / objective_checkpoint（除本轮收尾的 checkpoint 调用）。

## 6. 下一步（可证伪）

1. **配额**：等距离上次成功 forge >24h 后再试 **1 次** `register`（带 `script_path`+`slug`+`smoke_args`）。若仍 `forge_daily_cap_reached` → 改判「只能靠申请/升级」，不再等自然日。
2. **预检落地**：下一轮把 `SCRIPT_CHANGED_SEEN` 用 §2 的实测替换（新增 `truncation-cause-classifier` 是 PASS 的真实正例）；
   若出现**新**的 `script_changed_reregister` 工具 → 把「预检没拦住」记成一次漏报，回填白名单。
3. **deficit 滑窗假说**：下次读 `capability_deficits` 时对照「最近一次 toolbelt_exec 调用的结果」，
   若 deficit 与「最近一次结果」强相关而与 90 次累计 fail 无关 → §3 的滑窗解释成立。
