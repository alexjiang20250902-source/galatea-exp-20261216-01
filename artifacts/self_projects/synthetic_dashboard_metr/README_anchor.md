# 项目目标（锚点笔记）

`self_projects/synthetic_dashboard_metr/` 此前为空目录，本文件为锚点；真实工作产物在母项目目录。

## 本目录（可径用）

- `e_metric_probe.py` —— 4 个合成看板页，对照「旧 e 判据」与「body 区锚文本存活」判据的判别力。
  - 运行：`hand.run_sandbox(rel_path='self_projects/synthetic_dashboard_metr/e_metric_probe.py')`
  - 结论：旧 e 对「真剥（S2）」与「词锚完好（S3/S4）」同为 0 分 → 无判别力；新判据 S1/S3/S4 全 alive、S2 判「无 body 链接」。
- `d_metric_probe.py` —— 4 个合成公式页（D1 完好 / D2 真双写 / D3 无 annotation / D4 印 TeX 源），
  旧 d 对 D1 与 D2 同分 → 无判别力；d_new（字形流 G 紧邻重复）分得开 D1/D2。
  - 运行：`hand.run_sandbox(rel_path='self_projects/synthetic_dashboard_metr/d_metric_probe.py')`
- `project_report.md` —— 结案报告（含 20 篇复测口径 §2.4）

## 母项目（arxiv_html_structure_los）本轮新增

- `notes/crossline_e0_anchor_classification_2026-12-31.md`（e=0 三篇锚点解剖）
- `notes/arxiv_html_e_metric_zone_breakdown_2026-12-31.md`（20 篇三区拆分 + 判别力对照，主结论）
- `s2b_ev2_a.html` `s2b_ev2_b.html` `s2b_ev2_sum_a.html` `s2b_ev2_sum_b.html` `s2b_e0anat*.html` `s2b_biba1.html`（eye.interactive_probe 实跑脚本）

## 一句话

20 篇 734 条外链里正文只有 76 条、其锚文本 76/76 存活 → 「e 检验链接丢失」被证伪；
v2 的「真丢失」只剩 ② 公式双写（d 0–90%）待按同一方法做分区审计。
