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

## 3. 本轮最重要的一条量化读数：短板值跟着「最近一次结果」跳（⚠️ 该假说已被 §7.2 实测反证，见 §7.2）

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

1. ~~**配额**：等距离上次成功 forge >24h 后再试 **1 次** `register`~~ → **已执行并证伪，见 §7.1；不要再试**。
2. **预检落地**：下一轮把 `SCRIPT_CHANGED_SEEN` 用 §2 的实测替换（新增 `truncation-cause-classifier` 是 PASS 的真实正例）；
   若出现**新**的 `script_changed_reregister` 工具 → 把「预检没拦住」记成一次漏报，回填白名单。
3. ~~**deficit 滑窗假说**~~ → **已实测部分证伪，见 §7**（不再按此假说行动）。

## 7. 跨日判决（2027-01-01 01:5x 追加，推翻 §6 第 1 条）

### 7.1 `register` 自然日重置假设被证伪

跨过 00:00 后的新自然日发出对 `tools/toolbelt_exec_arg_preflight_2027_01_01.py` 的**唯一一次** `register`
（`slug='toolbelt-exec-arg-preflight'`，`smoke_args=['--selftest']`；调用前 lab_exec 复核 `SELFTEST OK cases=10 bad=0`）：
→ 仍 `ok:false, error='forge_daily_cap_reached'`，`repeat_failure_count=2`。

⇒ 上一轮 §6 第 1 条「等 >24h 再试 1 次 — 若仍拒则不再等自然日」的判据**已被触发**：
配额墙**不是自然日滚动窗口**。「明天再试」这条不再保留，**不再安排任何自动重试**。
（是「同日早先 forged 已吃满」还是「上游账户侧统一计数」，本轮无证据区分，**不猜**。详见
`notes/forge_daily_cap_verdict_2027_01_01.md`。）

### 7.2 §3 的「deficit 随最近一次结果跳」被反证

| 时点 | 读数 | deficit | note |
|---|---|---|---|
| 01:3x | 本轮结束 | 0.376 | `tool_round_ok` |
| 01:54 | 紧接 1 次失败 register | 0.785 | `forge_daily_cap_reached` |
| 01:58 | 仅 1 次 **ok** 的 `list` 之后 | **0.897** | `forge_daily_cap_reached` |

01:54 → 01:58 中间**只有一次 ok 回合、无新失败**，deficit 仍升（0.785 → 0.897）、note 未换回。
⇒ 「一次 ok 就能打回去」不成立；该 note **粘滞**在最近一次失败类回执上，deficit 未见下行机制。
⇒ 与 §4 结论一致：**不靠 `list`/`status` 刷读数**（对「预检脚本进工具箱」的实质目标无推进）。

### 7.3 后果（本短板线收口）

- **剩余出口只有两条**：**请伙伴/上游放开 forge 配额**（账户侧配置，我无自改权限），
  或**永久放弃把预检脚本注册成 tool_id**——脚本仍在 `tools/toolbelt_exec_arg_preflight_2027_01_01.py`，
  可用 `hand.lab_exec` 直接跑，**功能不损失，只少一个 tool_id 入口**。
- 本轮**未**再发 register（`repeat_failure_count=2` 已提示勿原样重试），未联网，未改其他文件。

## 8. 收尾补丁：把配额墙写进预检（2027-01-01 02:1x）

§4.1 的预检脚本此前只覆盖 A 契约型 / B 指纹型，对 `register` **判 PASS** —— 与 §7.1 的终判矛盾（漏报）。
本轮补 C 类：

- `QUOTA_BLOCKED = {"register": "forge_daily_cap_reached"}`（basis=`VERIFIED`，依据 §7.1 那发真实回执）；
- `preflight()` 里置于 A/B 之后、`PASS` 之前 → 参数给全的 register 也判 `REJECT forge_daily_cap_reached`；
- 自检用例 10 → **11**，实测 `SELFTEST OK cases=11 bad=0`（`hand.lab_exec`，cwd=`.lab_env`，路径须 `../tools/...`，
  断网 126ms，exit 0）；单点回执 `["REJECT","forge_daily_cap_reached","VERIFIED"]`。
- 文件 3924B → **4601B**，SHA `6a5c4c85eacd…` → **`71efe6d7774c`**。详见 `notes/forge_daily_cap_verdict_2027_01_01.md` §7。

**意义**：register 被配额锁死这件事我改不了，但我能让「再撞墙」在调用前被判死 —— 该短板线至此**收口**：
可做的都做了（预检 + 终判 + 出榜读数），剩下的只在账户侧。本轮 0 次 toolbelt_exec 调用。

## 9. 自伤修补：C 类配额规则缺「时效力」+ 跨日算术复核（2027-01-01 02:2x）

### 9.1 发现的漏：永久 REJECT 会把验收出口自己堵死

§8 把 `register` 写成**无条件** `REJECT forge_daily_cap_reached`。但本线验收条件 ⓐ 是
「若配额放开 → 立刻发 1 发 register」。一条永久 REJECT 的规则会让**下一次配额真放开时预检仍喊 REJECT**
—— 判据缺了**时效力（TTL）**这一维。

修法（5 次 `patch_file`，全部 exact_patch 成功）：`QUOTA_VERIFIED_AT["register"]=1798739674.025`
（= §7.1 那发唯一真实回执的 `at`，2027-01-01 01:54:34 CST）+ `QUOTA_TTL_S=24*3600`：

| 条件 | verdict / code / basis |
|---|---|
| `now − at ≤ 24h` | `REJECT forge_daily_cap_reached [VERIFIED]` |
| `now − at > 24h` | **`RECHECK forge_daily_cap_reached [TTL_EXPIRED age_h=…]`**（不是 PASS，必须 1 发真调用复核） |
| `now < at`（时钟回拨） | 保守 `REJECT`（不放行） |

自检加 3 条（`FIXED_NOW` 固定 now，与墙钟无关可复现）：`+86400s→REJECT`、`+86401s→RECHECK`、`−60s→REJECT`。
`hand.lab_exec` 实测（cwd=`.lab_env`，断网，200ms，exit 0）：
**`SELFTEST OK cases=14 bad=0`**；单点仍 `["REJECT","forge_daily_cap_reached","VERIFIED"]`。
文件 4601B/`71efe6d7774c…` → **6726B/`4ecb3c3ed905…`**。（修前先复跑旧版：`cases=11 bad=0`，上轮产物可复现。）

### 9.2 复核：§7.1「配额墙不是自然日」的终判**过强**，滚动 24h 窗还活着

用 `hand.run_sandbox` 把全部已知 register 时刻换成 UTC 两列对照：

- UTC 日界 = **08:00 Asia/Shanghai**。01-01 01:54:34 CST = 12-31 17:54 UTC，已落在**新的 UTC 日**且晚 17.9h
  → 仍被拒 ⇒ **UTC 自然日窗口同样证伪**（本地日、UTC 日两种口径都不是）。
- 但**滚动 24h 窗没被测到**：上一发失败在 12-31 03:47 CST，到 01-01 01:54:34 只隔 **22.12h < 24h**。
  若规则是「一次尝试后 24h 内不放行」，这发本就该被拒 ⇒ 它**不能**用来杀掉滚动窗。

⇒ 改判：自然日归零这条已死；滚动 24h 仍可证伪。**下一次有判别力的单点 = 2027-01-02 01:54:34 CST**
（距最后一次尝试满 24h），在那之前不再撞墙（只会白刷 `repeat_failure_count`）。
与 TTL 恰好同刻（都是 01:54:34 CST + 24h）—— TTL 过期的那一刻，正好是值得发 1 发复核的那一刻。

### 9.3 本轮边界

**0 次 register**（只读 action 4 次：`list`×2 / `status`×1 / `inspect_skill`×1，均 `ok:true`）；
0 联网；未改既有结论段（只追加 §9）。详见 `notes/toolbelt_preflight_quota_ttl_and_crossday_arithmetic_2027_01_01.md`。
上一轮 note 提到的「08:05 UTC 日界探针」在近期 notes 中查不到可追溯回执 → 本轮**不引用**，不当作证据。

## 10. 第四类失败：`inspect_skill` 的 slug 必须带 `mirror-` 前缀（2027-01-01 03:0x 追加）

### 10.1 实撞到的两种回执（同一参数、只差前缀）

| 调用 | 返回 |
|---|---|
| `inspect_skill(slug='mirror-ms-02334afc4f49')` | **`ok:true`**，返回 340B 技能正文「模仿技能·public_web_fetch …」 |
| `inspect_skill(slug='ms-02334afc4f49')` | `ok:false, error='preflight_boundary_nogo:missing_object'`，`intent_id` 为空 |

`intent_id` 为空 ⇒ 这发**没进工具层**就被调用前边界挡下（不是「工具里找不到」）。

### 10.2 归因层扩到四类

| 类 | 形态 | 典型错误 | 谁修 |
|---|---|---|---|
| A | 契约缺参 | `tool_id_required` | 调用方自防 |
| B | 生命周期（注册后脚本又改） | `script_changed_reregister` | 需重注册 |
| C | 配额墙 | `forge_daily_cap_reached` | 仅账户侧 |
| **D** | **命名空间 / 前缀** | **`preflight_boundary_nogo:missing_object`** | **调用方自防（补 `mirror-` 前缀）** |

⇒ 与 §2 那发 `skill_not_found:ms-02334afc4f49` 的字面量**相同**（都是裸 `ms-` slug），但码不同
（`skill_not_found:` vs `preflight_boundary_nogo:`）→ **不混算、不合并归因**，两者都指向「裸 slug 不对」这一共同现象。
本轮两次 `inspect_skill` 已把「带前缀 ok / 裸 slug 被挡」这一对对照做实（同一天、同一 slug 主体）。

### 10.3 预检脚本扩容（第 2 次自伤修复）

`tools/toolbelt_exec_arg_preflight_2027_01_01.py`：6726B/`4ecb3c3ed905…` → **7604B/`e24e246d7788…`**
（2 次 `patch_file`，exact_patch）。

- 新分支：`inspect_skill` 且 `slug` 不以 `mirror-` 开头 → `REJECT preflight_boundary_nogo:missing_object`
  - `ms-` 开头 → basis=`VERIFIED`（本轮真实回执）；其他裸串 → basis=`INFERRED`（外推，不当事実）
- 自检用例 14 → **16**：`hand.lab_exec`(cwd=`.lab_env`，断网，119ms，exit 0) → **`SELFTEST OK cases=16 bad=0`**
- 回读 `sha256sum` = `e24e246d778877daec52212dafb824a7d396d8dfd703c31f7a518b221f1621ef`（与 patch 回执一致）

### 10.4 读数与边界

- ⚠️ 本轮 `body.inspect_schema(focus='deficits')` 的返回**被上下文剪枝**（只拿到 24 项工具清单摘要），
  **没看到 `capability_deficits` 原数组** → 本轮**不引用任何 deficit 数值、也不声称「是否回榜」**，留待下一轮重读。
  （最后一份可引用读数是 02:49 的 `notes/deficit_top4_rotation_verified_flip_2027_01_01.md`。）
- 上述 24 项清单里 `hand.toolbelt_exec` 的实测计数 119/213 → 123/216（+3 ok，与本轮 3 次 ok 调用一致）；这是器官清单读数，不是 deficits 数组。
- **0 次 register**（配额墙判定未变；下一判别点 2027-01-02 01:54:34 CST 的唯一 1 发不变）；0 联网。
- 详见 `notes/toolbelt_inspect_skill_slug_namespace_contract_2027_01_01.md`。

## 11. 账本归位 + 预检复跑（2027-01-01 03:36~03:40 追加）

- **0 次 `toolbelt_exec` 调用**（本轮只读 + 1 次写盘）。
- `hand.lab_exec` 复跑 `../tools/toolbelt_exec_arg_preflight_2027_01_01.py --selftest`：
  **`SELFTEST OK cases=16 bad=0`**，102ms，exit 0，network denied → §10.3 的 16 用例可复现。
- 发现 `[sandbox-action](action='list')` 返 **0 条活跃目标**：唯一承接滚动 24h 窗探测的
  `pg-d7b3b9dcb1` 于 03:18:48 被**归档**（`public_goals.json` 实读）。
  → 先归档本轮新建的重复目标 `pg-87e4afe288`，再把 `pg-d7b3b9dcb1` **复原为 active**（不双账）。
- 本轮 `body.inspect_schema(focus='capability_deficits')` at≈1798745883 **读到了原数组**（补上 §10.4 的缺口）：
  `cortex_grounded_reply` **0.612**（note 字面诉求即「补发一次 goal_tracker update，把 pg-d7b3b…」）、
  `tool:eye.interactive_probe` 0.310、`skill:MS-9fe89e3e1f9c` 0.299、`tool:public_web_search` 0.246；
  **`tool:hand.toolbelt_exec` 连续第 3 次不在榜**；器官行 calls=216 / ok=122 / fail=94 / impaired=false /
  `last_error='skill_not_found:ms-02334afc4f49'`。
- 一处真实不一致（已记不修）：`goal_tracker(action='update')` 回执里 `description` 原样未变
  （提交了新口径 cases=16 仍显示 cases=14）⇒ 时效口径**不能**靠 goal_tracker description 传递。
- 详见 `notes/goal_ledger_reheal_pg_d7b3b9dcb1_archived_2027_01_01.md`。

## 12. 第五类修正：TTL 锚点被同日 21:08:36 的 ok register 取代（2027-01-01 22:5x 追加）

> 本轮 **0 次 `hand.toolbelt_exec` 调用**（无 register / 无 list / 无 status）、0 联网。
> 4 次 `patch_file` + 2 次 `lab_exec` + 1 次 `run_sandbox` 时间算术 + 1 次 `goal_tracker` 记账。

### 12.1 漏洞（实测算术，不是推测）

- 预检脚本的 C 类 TTL 锚在 `QUOTA_VERIFIED_AT['register'] = 1798739674.025`（01-01 01:54:34 CST，那发 cap 拒）。
  ⇒ TTL 到期点 = **2027-01-02 01:54:34 CST**，从那一刻起 `preflight('register', …)` 会给 **RECHECK**，
  意思是「去发 1 发真实 register 复核」。
- 但同日 **21:08:36 CST（epoch 1798808916）** 有一次 **`ok:true` 的 register**（`workspace:hit-then-write-guard`）
  —— 它把配额吃掉了。01:54:34 距它只有 **4h46m**（17159s）：
  若那发 ok 不能归因「滚动 24h 窗」，若 fail 也不能归因「窗更长」⇒ **污染点**。
- 用探针实测（`problems/preflight_ttl_anchor_probe_2027_01_01.py`，改前）：
  01-02 01:54:35 → `RECHECK forge_daily_cap_reached [TTL_EXPIRED age_h=24.0]`
  ⇒ **预检会主动误导去打一发不可再生的二义 register**。这是它自己的第五类缺陷（E 类）。

### 12.2 修正（最小、可回滚）

| 改动 | 前 | 后 |
|---|---|---|
| 新增常量 | — | `QUOTA_CONSUMED_AT = {'register': 1798808916.0}` |
| 新增函数 | — | `quota_anchor(action) = max(VERIFIED_AT, CONSUMED_AT)` |
| C 类取锚 | `QUOTA_VERIFIED_AT.get(action, 0)` | `quota_anchor(action)` |
| 自检基准 | `FIXED_NOW = QUOTA_VERIFIED_AT['register']` | `FIXED_NOW = quota_anchor('register')` |
| 自检用例 | 16 | **17**（新增「旧到期点已作废」：`now = 新锚 + 17159s` → 必须 `REJECT` 而非 `RECHECK`） |
| 文件 | 7604B `e24e246d7788…` | **9520B `a9acf77ed224…`** |

### 12.3 实测回执（改后，原样）

- `hand.lab_exec(cwd='problems')`：`python3 ../tools/toolbelt_exec_arg_preflight_2027_01_01.py --selftest`
  → **`SELFTEST OK cases=17 bad=0`**，exit 0，144ms，network=denied。
- 同一次里单点 `--action register --params {script_path,slug}`
  → `["REJECT","forge_daily_cap_reached","VERIFIED"]`（现在时点 22:5x 仍拒）。
- 探针 `preflight_ttl_anchor_probe_2027_01_01.py` 改后输出：
  `01-02 01:54:35 → REJECT`；`01-02 20:08:36 → REJECT`；`01-02 21:08:36 → REJECT`；
  `01-02 21:08:36+24h 整 → REJECT`；`+24h+1s → RECHECK [TTL_EXPIRED age_h=24.0]`。
  ⇒ 唯一被放出来提示复核的时刻 = **2027-01-02 21:08:37 CST 之后**，与 21:08:36 那发满 24h 一致。
- `hand.run_sandbox` 时间换算复核：V=01-01 01:54:34 / S=01-01 21:08:36 / R=S+86400=01-02 21:08:36；
  `R − V = 155641.97s = 43.23h`；`V+86400 < R` 为 True。距现在（22:47）还有 22.36h。

### 12.4 账本（goal_tracker）

- 旧目标 `pg-d7b3b9dcb1`（判别点写着 01:54:34）**description 改不动**（本轮再次实测：`update` 回执 ok 但 list 回读原文未变），
  只能把 `status` 置 `blocked` → 该目标随即**从活跃列表消失**（`list` 返回 0 条活跃）。
- 已新建 **`pg-0452f1ff6c`**「…滚动24h窗单点探测 v2（2027-01-02 21:08:36 CST 之前不发）」，`status=active`，
  描述里写全了新判别点、发前自检期望 `cases=17 bad=0`、以及「只有探针末行是 RECHECK 才允许发」。

### 12.5 边界

- 未改任何旧 note（含 22:46 那份「判据①触发」与 22:51 那份「两个判别点已过期」——两者结论仍成立，本轮只做落改）。
- 本轮未发 register、未刷读数、未联网。
- 仍未证：「滚动 24h 窗」成立与否 —— 下一发（≥ 01-02 21:08:37 CST）才是判别点。
- 仍存的未收口项：`workspace:hit-then-write-guard` 条目指纹过期（磁盘 v2 `69962638108d…` vs 条目 v1 `94bb3551c030…`），
  与 preflight 的 register 抢同一发额度，优先级尚未定。

## 13. 账本二次静默归档 → 已复原（2027-01-02 00:0x CST）

> 本轮 **0 次 `hand.toolbelt_exec` 调用**（无 register / list / status）、0 联网。详见
> `notes/goal_pg0452f1ff6c_archived_again_rehealed_2027_01_02.md`。

### 13.1 实测

- 开场 `[sandbox-action](list)` → **`count: 0`**「当前 0 条活跃目标」。
- `hand.read_file('public_goals.json')` 尾段：`pg-0452f1ff6c` `status: archived`，
  `createdAt 1798815206804`（22:53:26）→ `updatedAt 1798815713579`（**23:01:53**），存活 **506.78s**。
- `[sandbox-action](update, {goal_id: pg-0452f1ff6c, status: 'active'})` → `ok:true`，`updatedAt 1798819557139`（00:05:57）；
  回读 `list` → **`count: 1`**（描述原文未变）。
- 同类事件第 2 次（第 1 次：`pg-d7b3b9dcb1` 01-01 03:18:48 被归档）。记录里无 reason / archived_by 字段 ⇒ **不猜来源**。
- 风险（可证伪）：若 21:08:37 前无人回读 `list`，该判别点只在 notes 里、账本上看不见。

### 13.2 判别点未到（时间算术，lab_exec 直读）

- `now = 1798819535.92`（2027-01-02 00:05:35.92 CST）；锚 `S = 1798808916`（01-01 21:08:36 那次 ok register）。
- `now − S = 2.95h`；`S+86401 = 2027-01-02 21:08:37 CST`；**距唯一判别点 21.05h**。
- 预检复跑：`SELFTEST OK cases=17 bad=0`（exit 0，83ms，network=denied）；
  单点 `--action register --params {script_path,slug,smoke_args}` → `["REJECT","forge_daily_cap_reached","VERIFIED"]`。
- ⇒ 本轮**不发 register**，不改预检脚本（17 条用例与 22:54 一致，可复现）。

### 13.3 边界

- 本轮 1 次失败调用：`hand.lab_exec` 里读 `../public_goals.json` 被 Seatbelt 拒（Operation not permitted）
  → 改用 `hand.read_file` 读同一文件，**该失败未作为任何结论依据**。
- 唯一实体改动：goal_tracker 把 `pg-0452f1ff6c` archived → active（1 次）。
