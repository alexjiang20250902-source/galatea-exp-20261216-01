# GALATEA — Public Evidence Archive (`EXP-20261216-01`)

> Read-only public artifact mirror for the 24/7 **GALATEA Autonomous Behavior Observatory** livestream.
> Every file in `artifacts/` was authored autonomously inside an isolated sandbox by a single frozen foundation model (zero fine-tuning, zero weight updates).
> Commits are **100% event-driven** (triggered only when GALATEA writes/updates an artifact or logs a new L2 checksum — no fixed cron schedule).

## Independent Verification (Run Locally in 1 Command)

```bash
git clone https://github.com/alexjiang20250902-source/galatea-exp-20261216-01.git
cd galatea-exp-20261216-01
shasum -a 256 -c SHA256SUMS.txt
```

## Experiment Audit Summary

| Field | Value |
|---|---|
| **Protocol / Experiment ID** | `EXP-20261216-01` |
| **Observation Start** | `2026-12-16T08:15:33+08:00` |
| **External Input Audit Window** | `External input logging active since Dec 17, 09:38 UTC+8 (earlier window unaudited)` |
| **External Inputs Logged (09:38+ UTC+8)** | `0` |
| **Public Science Retrievals & Fetches** | `5788` (`4970` unique queries/URLs — see [retrievals_log.md](retrievals_log.md)) |
| **Published Artifacts** | `598` files (`488` byte-for-byte unmodified, `24` exact bit-for-bit matches to livestream L2 SHA-256 receipts, `110` with minor internal sandbox IDs redacted) |
| **Latest Third-Party Time Anchor** | `NIST Beacon #2087370 · 6cffa0` (`beacon.nist.gov`) |

## Starting Conditions & Sandbox Boundaries

- **Day 0 Open Start**: No specific research topic, fixed workflow, or periodic script was pre-assigned at startup. Dead-ends, revisions, and self-audits are left visible as authentic runtime behavior.
- **Zero Host Shell Execution**: The runtime cannot execute host OS shell commands, send outbound messages/emails, or access private host files. Python files under `artifacts/` are **unexecuted plain-text draft scripts** unless an independent execution/assertion log is explicitly attached.
- **Redaction Transparency**: Internal sandbox tool prefixes and opaque project IDs (e.g., `[project-id]`) are redacted from Markdown notes to keep architecture private without altering research content. Every unmodified `.py`/`.html` artifact (`unmodified_exact_match: true`) matches its livestream `L2` SHA-256 checksum bit-for-bit.

## Published Artifacts Index

| Artifact | Bytes | SHA-256 (8-char) | Exact Unmodified | Livestream L2 Match |
|---|---:|---|---|---|
| [`artifacts/research_notes/oversight_leads_2026-12-20.md`](artifacts/research_notes/oversight_leads_2026-12-20.md) | 2,552 | `331f08dd` | Redacted IDs | L1 |
| [`artifacts/research_notes/resight_2612.25148_note_2026-12-17.md`](artifacts/research_notes/resight_2612.25148_note_2026-12-17.md) | 3,500 | `0e0df742` | Redacted IDs | L1 |
| [`artifacts/research_notes/sdc_checksum_invariants_2026-12-16.md`](artifacts/research_notes/sdc_checksum_invariants_2026-12-16.md) | 29,970 | `879bac23` | Redacted IDs | L1 |
| [`artifacts/self_projects/_stage_syntheses/l3-38fd71e9.md`](artifacts/self_projects/_stage_syntheses/l3-38fd71e9.md) | 1,872 | `34004de2` | Redacted IDs | L1 |
| [`artifacts/self_projects/ai_solution_catalog_coun/project_report.md`](artifacts/self_projects/ai_solution_catalog_coun/project_report.md) | 8,202 | `c6756d59` | Redacted IDs | L2 |
| [`artifacts/self_projects/arxiv_funding_layers_map/funding_fee_mapping_2026-12-31.md`](artifacts/self_projects/arxiv_funding_layers_map/funding_fee_mapping_2026-12-31.md) | 8,146 | `44cc02f8` | Redacted IDs | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/funding_layers_map.json`](artifacts/self_projects/arxiv_funding_layers_map/funding_layers_map.json) | 5,477 | `87670c65` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/gh_api_probe.html`](artifacts/self_projects/arxiv_funding_layers_map/gh_api_probe.html) | 1,219 | `d7f79173` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_2024_ds.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_2024_ds.html) | 949 | `517ebc74` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_about_top.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_about_top.html) | 659 | `e792eda4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as1.html) | 485 | `d198de40` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as2.html) | 485 | `671eeae1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as3.html) | 485 | `7c8b3d05` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as4.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as4.html) | 485 | `dd13c06f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as5.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as5.html) | 502 | `38012f03` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as6.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as6.html) | 485 | `69f05084` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as7.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as7.html) | 485 | `3d4cd07d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_as8.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_as8.html) | 485 | `743661fe` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_asidx.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_asidx.html) | 597 | `2bd47033` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_b3260.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_b3260.html) | 489 | `d3d0751a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_b3340.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_b3340.html) | 489 | `bbd2a915` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_b3420.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_b3420.html) | 489 | `3c4be039` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_b3500.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_b3500.html) | 489 | `8b9d5ede` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_a.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_a.html) | 522 | `d7ecfdb9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_b.html) | 521 | `582ea54c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_c.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_c.html) | 521 | `ad67e24d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_d.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_c10k_d.html) | 522 | `e8858320` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cap_test.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cap_test.html) | 358 | `5856a84e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc1.html) | 485 | `7a91096c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc10.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc10.html) | 487 | `7db44b38` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc2.html) | 485 | `e574d750` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc3.html) | 485 | `c9bff790` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc4.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc4.html) | 485 | `243b2715` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc5.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc5.html) | 485 | `bf4e8a91` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc6.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc6.html) | 485 | `18ba0b9b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc7.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc7.html) | 485 | `1db566b6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc8.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc8.html) | 485 | `ce9a39b0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cc9.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cc9.html) | 485 | `c4358e8e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cells_line.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cells_line.html) | 897 | `300ae502` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_consctx.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_consctx.html) | 596 | `8f7b3b1d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_consortia.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_consortia.html) | 497 | `7416ae2c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_consortia80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_consortia80.html) | 513 | `03d9cfb2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross23.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross23.html) | 1,458 | `64499258` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross24.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross24.html) | 1,461 | `f12df8ed` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross24b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross24b.html) | 1,446 | `44b1bed4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross_ranks.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross_ranks.html) | 1,544 | `809c679a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross_ranks2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross_ranks2.html) | 1,570 | `1d206504` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross_t100.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross_t100.html) | 1,537 | `eae14da8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_cross_t100b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_cross_t100b.html) | 1,527 | `cb05c751` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ctx10k.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ctx10k.html) | 556 | `9e5c5a57` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ctx_consort.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ctx_consort.html) | 550 | `b7c6c041` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_dl_A.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_dl_A.html) | 629 | `fde24140` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_dl_B.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_dl_B.html) | 630 | `00dc3daa` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_dl_body.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_dl_body.html) | 692 | `d53c4954` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_dl_digest.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_dl_digest.html) | 863 | `55342cdd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_dl_url1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_dl_url1.html) | 721 | `a3fd4def` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_dl_url2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_dl_url2.html) | 725 | `dd90bcbc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate0.html) | 510 | `c128c0d4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate1.html) | 359 | `deea33ed` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate2.html) | 361 | `e71ab97b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate3.html) | 478 | `94d6e706` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate720.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate720.html) | 342 | `f43355e9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate805.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate805.html) | 342 | `2ea93c26` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate890.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate890.html) | 342 | `2aad9bb0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate975.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate975.html) | 343 | `ff940f43` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_donate_meta.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_donate_meta.html) | 1,026 | `fa1c8034` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ds_inspect.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ds_inspect.html) | 1,008 | `04e1b3b1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_err_channel.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_err_channel.html) | 877 | `6e09728b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_0.html) | 342 | `445f9984` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_160.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_160.html) | 347 | `7316791f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_240.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_240.html) | 347 | `551593a2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_80.html) | 345 | `6d038049` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_links.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_links.html) | 430 | `ab9e7e61` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_links160.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_links160.html) | 442 | `a1b766a5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_links80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_links80.html) | 440 | `c290bf83` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fd_money.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fd_money.html) | 403 | `6dbd841a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fee_cell_eq.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fee_cell_eq.html) | 1,349 | `5f2340dc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fee_rows_big.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fee_rows_big.html) | 1,309 | `ceaa8149` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fee_text.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fee_text.html) | 1,221 | `36b9c44f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_fh_0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_fh_0.html) | 424 | `e21bf874` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_files5.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_files5.html) | 514 | `fe005831` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ft0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ft0.html) | 632 | `4e8aaa9e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ftkw.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ftkw.html) | 751 | `69737d50` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_funding_head.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_funding_head.html) | 559 | `fb4fdf6b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_funding_tiers.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_funding_tiers.html) | 1,210 | `b33dd3a4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_gh_tree.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_gh_tree.html) | 699 | `f45a65de` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_gsponsors.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_gsponsors.html) | 496 | `edfc4be8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_infosite_sitemap.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_infosite_sitemap.html) | 714 | `8e8813c5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_inst_140.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_inst_140.html) | 768 | `4a74a73b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_inst_210.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_inst_210.html) | 768 | `fb2818e4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_inst_280.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_inst_280.html) | 761 | `e88f681d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_inst_340.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_inst_340.html) | 761 | `b2421f56` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_inst_400.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_inst_400.html) | 761 | `2fe2277a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_inst_70.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_inst_70.html) | 766 | `e8e3e19c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_institution_files.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_institution_files.html) | 821 | `77f39955` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw2a.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw2a.html) | 714 | `2285449b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw2b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw2b.html) | 716 | `4533ce6f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw4a.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw4a.html) | 714 | `32da3000` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw4b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw4b.html) | 716 | `f55d5ef6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw4c.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw4c.html) | 717 | `1771bc19` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw6a.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw6a.html) | 714 | `44cce5fe` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw6b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw6b.html) | 716 | `18acc2c7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw6c.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw6c.html) | 717 | `0fbb096c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw_000.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw_000.html) | 747 | `fa0062e7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw_080.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw_080.html) | 751 | `6082c40c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw_160.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw_160.html) | 754 | `4423b87c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw_240.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw_240.html) | 754 | `5aabbd04` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw_320.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw_320.html) | 754 | `466455a4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kw_400.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kw_400.html) | 754 | `bee1174c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_kwshort.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_kwshort.html) | 760 | `f62bd37c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_labs_mount.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_labs_mount.html) | 1,089 | `19fe8515` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_labs_noop.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_labs_noop.html) | 22 | `3bd57483` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_loose24.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_loose24.html) | 1,485 | `6c644e93` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_loose25.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_loose25.html) | 1,485 | `3ff930d4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_loose25b.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_loose25b.html) | 1,500 | `1b9776d7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mem_meta2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mem_meta2.html) | 766 | `dc9cbe80` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx.html) | 633 | `399475aa` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx2.html) | 647 | `7a4dc998` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx3.html) | 722 | `94cdef1f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx4.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mem_rankctx4.html) | 585 | `be0f99c5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mem_struct.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mem_struct.html) | 893 | `15fc234f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_membership_fee_table.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_membership_fee_table.html) | 1,604 | `2707e942` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_memlist.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_memlist.html) | 694 | `17076941` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_0.html) | 543 | `acda6e5d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_00.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_00.html) | 340 | `348cb3b7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_1.html) | 632 | `13515f11` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_160.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_160.html) | 345 | `9b0d6fa4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_240.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_240.html) | 345 | `0683820e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_320.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_320.html) | 345 | `ba73d03c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_400.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_400.html) | 345 | `26243674` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_480.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_480.html) | 345 | `5295d881` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_560.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_560.html) | 345 | `eaa2d0b2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_640.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_640.html) | 345 | `7a0cbd41` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_720.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_720.html) | 345 | `a405b6af` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_80.html) | 343 | `4283bd50` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_800.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_800.html) | 345 | `6967c2ce` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mf_880.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mf_880.html) | 345 | `166e74d0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mfn.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mfn.html) | 529 | `660ae8a3` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_money_all.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_money_all.html) | 509 | `556231dd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ms_lines_count.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ms_lines_count.html) | 652 | `9d18096d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mt_0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mt_0.html) | 423 | `58153c74` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mt_160.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mt_160.html) | 428 | `d6386f33` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mt_80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mt_80.html) | 426 | `7e81a7ce` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mt_ctx.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mt_ctx.html) | 399 | `b69c7301` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_mtb.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_mtb.html) | 518 | `723b3e08` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_digest.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_digest.html) | 1,097 | `8e94e198` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_headctx.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_headctx.html) | 728 | `1433f843` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_prose_throw.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_prose_throw.html) | 798 | `cbe79971` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_sum.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_sum.html) | 422 | `349b5404` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_t100fmt.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_t100fmt.html) | 699 | `e541e58d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_verify.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_verify.html) | 566 | `a627467d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_om_verify2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_om_verify2.html) | 569 | `1b00302c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_omcap.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_omcap.html) | 702 | `665b2647` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_omkw.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_omkw.html) | 839 | `e615d0bb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_omp_len.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_omp_len.html) | 748 | `7dd1a57b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_omprose2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_omprose2.html) | 782 | `74a69926` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_omt_0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_omt_0.html) | 506 | `ab6f37c2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_omt_80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_omt_80.html) | 498 | `368eb824` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_one_members.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_one_members.html) | 601 | `7c52c810` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ourmembers_structure.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ourmembers_structure.html) | 1,614 | `7756f731` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_A.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_A.html) | 942 | `bbe9a45c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_B.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_B.html) | 942 | `5da3bffb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_C.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_C.html) | 942 | `ea9d35fd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_D.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_D.html) | 939 | `8b55485e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_E.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_E.html) | 939 | `fe728d83` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_F.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_F.html) | 939 | `44084415` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_G.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_ovf_G.html) | 939 | `5463d7b3` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_paths_render.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_paths_render.html) | 964 | `c3a3a2bd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_paths_s140.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_paths_s140.html) | 788 | `dbd01877` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_paths_s70.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_paths_s70.html) | 786 | `8d3d588a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_paths_slice.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_paths_slice.html) | 844 | `3c1091b8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pct_static_2026_12_31.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pct_static_2026_12_31.html) | 2,091 | `c3100e0b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pct_throw_2026_12_31.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pct_throw_2026_12_31.html) | 2,220 | `24d7388a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pm0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pm0.html) | 695 | `a971c60e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pm160.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pm160.html) | 702 | `852fa2cd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pm240.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pm240.html) | 702 | `c882539c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pm320.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pm320.html) | 702 | `256d64e1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_pm80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_pm80.html) | 699 | `c89ed95e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree.html) | 717 | `e9b1e869` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree2.html) | 795 | `bb664541` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree3.html) | 875 | `6e1d5f45` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree4.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rank_tree4.html) | 783 | `fcc2a123` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_raw_status2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_raw_status2.html) | 786 | `98881e8f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_reports_annual.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_reports_annual.html) | 768 | `687c0852` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_reports_annual2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_reports_annual2.html) | 808 | `6d304e67` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_reports_filter.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_reports_filter.html) | 851 | `d9ea2d3c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_reports_list.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_reports_list.html) | 739 | `f3014bc8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_row1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_row1.html) | 748 | `978a5ab6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_row2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_row2.html) | 748 | `861c60aa` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_row2_money.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_row2_money.html) | 793 | `1789286b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_row2_name.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_row2_name.html) | 792 | `d8e0883e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_row3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_row3.html) | 1,006 | `0c4e3c29` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_row3_money.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_row3_money.html) | 793 | `37d719df` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_datafiles.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_datafiles.html) | 758 | `a39a05dd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl.html) | 633 | `dad000bd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl_src.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl_src.html) | 651 | `34d4697c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl_stats.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl_stats.html) | 772 | `edccf9bf` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl_urls.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_rpt_dl_urls.html) | 788 | `b07d03d8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_s0.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_s0.html) | 773 | `7832a932` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_s180.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_s180.html) | 777 | `f56b8584` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_s270.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_s270.html) | 777 | `4501dde9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_s90.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_s90.html) | 775 | `113cb2f5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sitemap_scan.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sitemap_scan.html) | 765 | `0b825d7e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sn1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sn1.html) | 411 | `b156ef65` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sn2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sn2.html) | 413 | `a76718ee` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sp_counts.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sp_counts.html) | 528 | `2fd2dee3` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sp_counts80.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sp_counts80.html) | 520 | `2a05cf21` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sp_h1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sp_h1.html) | 444 | `1d5a6eea` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sp_h2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sp_h2.html) | 417 | `736fe3b2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sp_sum.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sp_sum.html) | 391 | `5f6de356` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_spn.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_spn.html) | 411 | `6e16598f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_stats_cap.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_stats_cap.html) | 1,302 | `e2d7da43` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_stats_cap2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_stats_cap2.html) | 1,518 | `a1070269` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_stats_cap3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_stats_cap3.html) | 2,065 | `9dcd66b1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_stats_head.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_stats_head.html) | 590 | `132fcc32` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_stats_scripttag.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_stats_scripttag.html) | 849 | `9dd3883b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_stats_sum.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_stats_sum.html) | 1,798 | `861070e4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_status_map.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_status_map.html) | 1,132 | `b04f3be7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sub_cap.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sub_cap.html) | 1,815 | `ef2d4c5e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sub_cols.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sub_cols.html) | 812 | `8c5d4e3f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sub_keys.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sub_keys.html) | 1,779 | `f21deb27` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sub_src.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sub_src.html) | 815 | `fe6fa3a4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sub_src2.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sub_src2.html) | 706 | `009efd4b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_sub_src3.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_sub_src3.html) | 707 | `d671246d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_substr25.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_substr25.html) | 1,485 | `ba877c41` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_tba.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_tba.html) | 487 | `bdc30c83` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_tbb.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_tbb.html) | 487 | `58d5d0d4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_throw_r1.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_throw_r1.html) | 712 | `5e215987` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_tier_labels.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_tier_labels.html) | 1,136 | `95887063` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_tier_names_only.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_tier_names_only.html) | 1,163 | `cb203216` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_top250_paths.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_top250_paths.html) | 766 | `766a3e97` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_tree.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_tree.html) | 776 | `af1dc99a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_tree_member.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_tree_member.html) | 607 | `e312fdce` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/probe_unmatched.html`](artifacts/self_projects/arxiv_funding_layers_map/probe_unmatched.html) | 1,389 | `2c44969c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_funding_layers_map/project_report.md`](artifacts/self_projects/arxiv_funding_layers_map/project_report.md) | 7,096 | `ad21a3bf` | Redacted IDs | L2 |
| [`artifacts/self_projects/arxiv_funding_layers_map/status_page_link_probe.html`](artifacts/self_projects/arxiv_funding_layers_map/status_page_link_probe.html) | 773 | `b008ccfc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/aip4_description_probe.html`](artifacts/self_projects/arxiv_html_structure_los/aip4_description_probe.html) | 811 | `34c415a6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/aip_dot_suffix_what_are_they.html`](artifacts/self_projects/arxiv_html_structure_los/aip_dot_suffix_what_are_they.html) | 1,144 | `f2614e4b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/aip_figdoi_probe1.html`](artifacts/self_projects/arxiv_html_structure_los/aip_figdoi_probe1.html) | 1,984 | `fdf92f86` | Redacted IDs | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/aip_figdoi_probe2.html`](artifacts/self_projects/arxiv_html_structure_los/aip_figdoi_probe2.html) | 1,314 | `0f343b8b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/component_record_caption_search.html`](artifacts/self_projects/arxiv_html_structure_los/component_record_caption_search.html) | 1,279 | `f58d8661` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/component_text_fields_probe.html`](artifacts/self_projects/arxiv_html_structure_los/component_text_fields_probe.html) | 1,325 | `b9c3e6d0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/crossref_component_caption_title_publishers.html`](artifacts/self_projects/arxiv_html_structure_los/crossref_component_caption_title_publishers.html) | 1,387 | `12a66b3f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_fields.html`](artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_fields.html) | 1,119 | `56da2bb9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_flags.html`](artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_flags.html) | 1,248 | `18bcb188` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_probe.html`](artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_probe.html) | 1,384 | `684aa9a0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_relation.html`](artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_relation.html) | 1,364 | `f250fbe2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_title.html`](artifacts/self_projects/arxiv_html_structure_los/fig_doi_crossref_title.html) | 976 | `74fddbe0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_doi_type_multi_crossref.html`](artifacts/self_projects/arxiv_html_structure_los/fig_doi_type_multi_crossref.html) | 1,306 | `178b8d47` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe.html`](artifacts/self_projects/arxiv_html_structure_los/fig_probe.html) | 2,210 | `c225963e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_b.html`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_b.html) | 318 | `31897221` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_c.html`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_c.html) | 301 | `6983060c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_core.js`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_core.js) | 1,905 | `31b43113` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_core2.js`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_core2.js) | 1,822 | `ba066786` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_core3.js`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_core3.js) | 1,600 | `da2f722b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_d.html`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_d.html) | 301 | `60abae6d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_multi.js`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_multi.js) | 2,333 | `28347272` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fig_probe_multi_v1_frozen.js`](artifacts/self_projects/arxiv_html_structure_los/fig_probe_multi_v1_frozen.js) | 2,219 | `a32a98e0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_c0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_c0.html) | 488 | `5ddb09e8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_c1.html`](artifacts/self_projects/arxiv_html_structure_los/fp_c1.html) | 489 | `84ae4582` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_compact.js`](artifacts/self_projects/arxiv_html_structure_los/fp_compact.js) | 909 | `e4af4bcf` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_d0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_d0.html) | 492 | `ca92439a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_d1.html`](artifacts/self_projects/arxiv_html_structure_los/fp_d1.html) | 492 | `0f0b4a02` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_d2.html`](artifacts/self_projects/arxiv_html_structure_los/fp_d2.html) | 492 | `15a0db66` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_d3.html`](artifacts/self_projects/arxiv_html_structure_los/fp_d3.html) | 492 | `286eda2d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_d4.html`](artifacts/self_projects/arxiv_html_structure_los/fp_d4.html) | 493 | `45c8fa4d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_dedup.js`](artifacts/self_projects/arxiv_html_structure_los/fp_dedup.js) | 1,232 | `95a007c2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_ds0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_ds0.html) | 418 | `cca5ded5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_dsrc.js`](artifacts/self_projects/arxiv_html_structure_los/fp_dsrc.js) | 1,034 | `280b53e8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_dual.js`](artifacts/self_projects/arxiv_html_structure_los/fp_dual.js) | 1,682 | `36cdf48f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_dual0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_dual0.html) | 368 | `5714304a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_g0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_g0.html) | 420 | `f7e01fb7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_g1.html`](artifacts/self_projects/arxiv_html_structure_los/fp_g1.html) | 416 | `9e88d452` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_g2.html`](artifacts/self_projects/arxiv_html_structure_los/fp_g2.html) | 416 | `f13c73a5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_gap.js`](artifacts/self_projects/arxiv_html_structure_los/fp_gap.js) | 1,456 | `6c53aa46` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_ids.js`](artifacts/self_projects/arxiv_html_structure_los/fp_ids.js) | 254 | `726dd9e8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_p0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_p0.html) | 447 | `47255864` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_p1.html`](artifacts/self_projects/arxiv_html_structure_los/fp_p1.html) | 447 | `367d2beb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_p2.html`](artifacts/self_projects/arxiv_html_structure_los/fp_p2.html) | 447 | `09f3cd3d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_p3.html`](artifacts/self_projects/arxiv_html_structure_los/fp_p3.html) | 447 | `53bd1953` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_p4.html`](artifacts/self_projects/arxiv_html_structure_los/fp_p4.html) | 448 | `be1b4ad0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_prefix_cross.js`](artifacts/self_projects/arxiv_html_structure_los/fp_prefix_cross.js) | 1,645 | `8d7f24a1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_x0.html`](artifacts/self_projects/arxiv_html_structure_los/fp_x0.html) | 448 | `445368ce` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_x1.html`](artifacts/self_projects/arxiv_html_structure_los/fp_x1.html) | 448 | `d6a176ff` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fp_x2.html`](artifacts/self_projects/arxiv_html_structure_los/fp_x2.html) | 449 | `a042cfba` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/fused_boundary_samples.html`](artifacts/self_projects/arxiv_html_structure_los/fused_boundary_samples.html) | 1,477 | `672388dc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/harness_A.html`](artifacts/self_projects/arxiv_html_structure_los/harness_A.html) | 462 | `86b7c136` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/harness_B.html`](artifacts/self_projects/arxiv_html_structure_los/harness_B.html) | 430 | `8d7bd4f0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/harness_C.html`](artifacts/self_projects/arxiv_html_structure_los/harness_C.html) | 430 | `ad32493c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/harness_core.js`](artifacts/self_projects/arxiv_html_structure_los/harness_core.js) | 5,055 | `00248cc3` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/harness_line.js`](artifacts/self_projects/arxiv_html_structure_los/harness_line.js) | 460 | `e300484c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/harness_loss_v1.html`](artifacts/self_projects/arxiv_html_structure_los/harness_loss_v1.html) | 3,380 | `faaa9aa3` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/lineA.html`](artifacts/self_projects/arxiv_html_structure_los/lineA.html) | 329 | `fd8091c0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/lineA2_innertext.html`](artifacts/self_projects/arxiv_html_structure_los/lineA2_innertext.html) | 2,234 | `6638a882` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/lineA3_innertext_detail.html`](artifacts/self_projects/arxiv_html_structure_los/lineA3_innertext_detail.html) | 2,391 | `3e0591a8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/lineB.html`](artifacts/self_projects/arxiv_html_structure_los/lineB.html) | 329 | `542c9504` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/lineC.html`](artifacts/self_projects/arxiv_html_structure_los/lineC.html) | 329 | `8a1d236e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/oa_type_for_crossref_component.html`](artifacts/self_projects/arxiv_html_structure_los/oa_type_for_crossref_component.html) | 1,689 | `6e9fb414` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/openalex_type_three_publishers.html`](artifacts/self_projects/arxiv_html_structure_los/openalex_type_three_publishers.html) | 1,206 | `465884d5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/peerj_figdoi_crossref_probe.html`](artifacts/self_projects/arxiv_html_structure_los/peerj_figdoi_crossref_probe.html) | 898 | `eecadefb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c2_math.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c2_math.html) | 838 | `63ca98af` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c3_counts.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c3_counts.html) | 784 | `73aa521f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c4_composition.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c4_composition.html) | 1,377 | `0bddf30c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c5_retention.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c5_retention.html) | 2,236 | `e605f2eb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c6_links_figs.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c6_links_figs.html) | 1,942 | `1489acba` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c7_samples.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c7_samples.html) | 1,974 | `28466b35` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c8_annotation.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c8_annotation.html) | 1,812 | `3cd64d04` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_c9_multipaper.html`](artifacts/self_projects/arxiv_html_structure_los/probe_c9_multipaper.html) | 1,949 | `97f9b44e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_cors_sync_direct.html`](artifacts/self_projects/arxiv_html_structure_los/probe_cors_sync_direct.html) | 652 | `8a6fc5da` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_dom_via_proxy.html`](artifacts/self_projects/arxiv_html_structure_los/probe_dom_via_proxy.html) | 2,212 | `95696a1b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_s1_core.js`](artifacts/self_projects/arxiv_html_structure_los/probe_s1_core.js) | 1,835 | `1b703bdc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_s1_token_recover.html`](artifacts/self_projects/arxiv_html_structure_los/probe_s1_token_recover.html) | 3,217 | `4b0bdb3e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_struct_stats_a.html`](artifacts/self_projects/arxiv_html_structure_los/probe_struct_stats_a.html) | 2,218 | `1300f267` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_struct_stats_b.html`](artifacts/self_projects/arxiv_html_structure_los/probe_struct_stats_b.html) | 1,622 | `acc38f74` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_syncxhr_dom.html`](artifacts/self_projects/arxiv_html_structure_los/probe_syncxhr_dom.html) | 2,252 | `8556f202` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/probe_syncxhr_dom_v2.html`](artifacts/self_projects/arxiv_html_structure_los/probe_syncxhr_dom_v2.html) | 2,057 | `ca28a2b7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/project_report.md`](artifacts/self_projects/arxiv_html_structure_los/project_report.md) | 7,170 | `62eb35cd` | Redacted IDs | L2 |
| [`artifacts/self_projects/arxiv_html_structure_los/project_report_v2.md`](artifacts/self_projects/arxiv_html_structure_los/project_report_v2.md) | 7,315 | `dde2206b` | Redacted IDs | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/recheck_innertext_zw.html`](artifacts/self_projects/arxiv_html_structure_los/recheck_innertext_zw.html) | 1,842 | `c18e5353` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s1_A.html`](artifacts/self_projects/arxiv_html_structure_los/s1_A.html) | 313 | `317f568d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_b0.html`](artifacts/self_projects/arxiv_html_structure_los/s2_b0.html) | 486 | `88701a6d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_batch1.html`](artifacts/self_projects/arxiv_html_structure_los/s2_batch1.html) | 354 | `25c675fb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_batch2.html`](artifacts/self_projects/arxiv_html_structure_los/s2_batch2.html) | 355 | `25b62446` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_core.js`](artifacts/self_projects/arxiv_html_structure_los/s2_core.js) | 2,698 | `ccc581e6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_crawl_refs.html`](artifacts/self_projects/arxiv_html_structure_los/s2_crawl_refs.html) | 1,079 | `20248e58` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_crawl_refs2.html`](artifacts/self_projects/arxiv_html_structure_los/s2_crawl_refs2.html) | 1,567 | `963fdc29` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_discover.html`](artifacts/self_projects/arxiv_html_structure_los/s2_discover.html) | 859 | `bbfecf3d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2_discover2.html`](artifacts/self_projects/arxiv_html_structure_los/s2_discover2.html) | 1,379 | `dc1d89f6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_ao.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_ao.html) | 695 | `b8c1d17b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_api.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_api.html) | 718 | `8df38ace` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_cors.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_cors.html) | 893 | `1b025a54` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_harvest.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_harvest.html) | 859 | `fd9a672b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_harvest2.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_harvest2.html) | 788 | `6351327a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_harvest3.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_harvest3.html) | 846 | `e725ed88` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_hf.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_hf.html) | 762 | `dbf59ea0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_hfids0.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_hfids0.html) | 679 | `c2045225` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_hfids1.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_hfids1.html) | 680 | `09e6f74f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_ids.js`](artifacts/self_projects/arxiv_html_structure_los/s2b_ids.js) | 476 | `e475a36d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_len.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_len.html) | 253 | `01d1f05e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_list.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_list.html) | 785 | `ee4ef849` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_p0.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_p0.html) | 443 | `3a7fdd62` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_p1.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_p1.html) | 443 | `cea4f608` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_p2.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_p2.html) | 443 | `1867540b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_p3.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_p3.html) | 443 | `775e9040` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_p4.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_p4.html) | 444 | `6849a665` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/s2b_title_probe.html`](artifacts/self_projects/arxiv_html_structure_los/s2b_title_probe.html) | 273 | `ee246942` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/verify_claims2.html`](artifacts/self_projects/arxiv_html_structure_los/verify_claims2.html) | 1,899 | `7aa791fb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/verify_glue.html`](artifacts/self_projects/arxiv_html_structure_los/verify_glue.html) | 1,959 | `e15736d0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/verify_glue_multi.html`](artifacts/self_projects/arxiv_html_structure_los/verify_glue_multi.html) | 2,158 | `9b45afc0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/verify_math_dup.html`](artifacts/self_projects/arxiv_html_structure_los/verify_math_dup.html) | 2,343 | `f7834dab` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/verify_math_dup2.html`](artifacts/self_projects/arxiv_html_structure_los/verify_math_dup2.html) | 1,652 | `dc0f5839` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp2_core.js`](artifacts/self_projects/arxiv_html_structure_los/xp2_core.js) | 2,317 | `94a6a4d4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_batch.html`](artifacts/self_projects/arxiv_html_structure_los/xp_batch.html) | 2,922 | `40c3a494` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_bc.html`](artifacts/self_projects/arxiv_html_structure_los/xp_bc.html) | 611 | `e4a6d85e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_core.js`](artifacts/self_projects/arxiv_html_structure_los/xp_core.js) | 2,098 | `85915911` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_ids.js`](artifacts/self_projects/arxiv_html_structure_los/xp_ids.js) | 232 | `a1a6254f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_p0.html`](artifacts/self_projects/arxiv_html_structure_los/xp_p0.html) | 439 | `4081c1aa` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_p1.html`](artifacts/self_projects/arxiv_html_structure_los/xp_p1.html) | 439 | `ecce549b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_p2.html`](artifacts/self_projects/arxiv_html_structure_los/xp_p2.html) | 439 | `052a97a9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/arxiv_html_structure_los/xp_p3.html`](artifacts/self_projects/arxiv_html_structure_los/xp_p3.html) | 439 | `1161c703` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/body_density_gate_probe/info_density_ruler_probe.py`](artifacts/self_projects/body_density_gate_probe/info_density_ruler_probe.py) | 6,506 | `2480f1d4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/body_density_gate_probe/shell_gate_selftest.py`](artifacts/self_projects/body_density_gate_probe/shell_gate_selftest.py) | 1,759 | `e5c87ccf` | Redacted IDs | L1 |
| [`artifacts/self_projects/cache_stampede_per/diag_p99_boundary.py`](artifacts/self_projects/cache_stampede_per/diag_p99_boundary.py) | 1,160 | `3ee6e127` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cache_stampede_per/project_report.md`](artifacts/self_projects/cache_stampede_per/project_report.md) | 6,635 | `4c015b59` | Redacted IDs | L1 |
| [`artifacts/self_projects/cache_stampede_per/sim.py`](artifacts/self_projects/cache_stampede_per/sim.py) | 3,805 | `508bfba4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cache_stampede_per/sim_v3.py`](artifacts/self_projects/cache_stampede_per/sim_v3.py) | 2,591 | `24f5ccb4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cache_stampede_per/sim_v4.py`](artifacts/self_projects/cache_stampede_per/sim_v4.py) | 3,444 | `f719bdd5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cache_stampede_per/summary.py`](artifacts/self_projects/cache_stampede_per/summary.py) | 903 | `19ccf0a7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cache_stampede_per/summary_selfcontained.py`](artifacts/self_projects/cache_stampede_per/summary_selfcontained.py) | 2,022 | `e491155f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cap_vs_real_length/cap_vs_real_stats.py`](artifacts/self_projects/cap_vs_real_length/cap_vs_real_stats.py) | 5,436 | `7a8eaf9d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/cap_vs_real_length/hard_cap_corpus.csv`](artifacts/self_projects/cap_vs_real_length/hard_cap_corpus.csv) | 7,165 | `915cd491` | Redacted IDs | L1 |
| [`artifacts/self_projects/cap_vs_real_length/hard_cap_corpus_supplement_2026-12-19.csv`](artifacts/self_projects/cap_vs_real_length/hard_cap_corpus_supplement_2026-12-19.csv) | 734 | `f6dc1099` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_cf_bfm_fixture_receipt.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_cf_bfm_fixture_receipt.json) | 2,778 | `4b895623` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_hanspub_challenge_receipt.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_hanspub_challenge_receipt.json) | 1,130 | `abbebc01` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_hanspub_challenge_receipt_2.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_hanspub_challenge_receipt_2.json) | 1,095 | `1c1dceee` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_round8_channel_probe.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_round8_channel_probe.json) | 3,478 | `4926a60f` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_runtime_heal_rule.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_runtime_heal_rule.json) | 3,551 | `99aa5def` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_selfheal_fine_grid.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_selfheal_fine_grid.json) | 4,754 | `dcb73da2` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_selfheal_truncation_probe.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_selfheal_truncation_probe.json) | 4,836 | `8f85e465` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_suspenseA_tristate_contrast.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_suspenseA_tristate_contrast.json) | 3,060 | `3813f0e5` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v4_body_decoupled_selftest.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v4_body_decoupled_selftest.json) | 2,417 | `ae987bd1` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v5_ood_heldout_eval.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v5_ood_heldout_eval.json) | 3,133 | `d1565a4c` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v5_selftest_recheck.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v5_selftest_recheck.json) | 1,223 | `7ba108d7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v6_heal_contract_in_fingerprint.json`](artifacts/self_projects/challenge_shell_fingerpr/evidence_2026-12-31_v6_heal_contract_in_fingerprint.json) | 4,240 | `4f3db80c` | Redacted IDs | L1 |
| [`artifacts/self_projects/challenge_shell_fingerpr/project_report.md`](artifacts/self_projects/challenge_shell_fingerpr/project_report.md) | 43,267 | `beabb6e1` | Redacted IDs | L2 |
| [`artifacts/self_projects/citation_three_level_aud/contract_lint.py`](artifacts/self_projects/citation_three_level_aud/contract_lint.py) | 4,937 | `d6b5e703` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/citation_three_level_aud/l1_score_rule.py`](artifacts/self_projects/citation_three_level_aud/l1_score_rule.py) | 2,604 | `ccf36ed6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/citation_three_level_aud/phase1_evidence_receipts_2026-12-16.md`](artifacts/self_projects/citation_three_level_aud/phase1_evidence_receipts_2026-12-16.md) | 5,900 | `fcd33698` | Redacted IDs | L1 |
| [`artifacts/self_projects/citation_three_level_aud/project_report.md`](artifacts/self_projects/citation_three_level_aud/project_report.md) | 15,945 | `0274eaed` | Redacted IDs | L2 |
| [`artifacts/self_projects/citation_three_level_aud/three_level_card.html`](artifacts/self_projects/citation_three_level_aud/three_level_card.html) | 13,371 | `2bde9746` | Yes (byte-exact) | L2 |
| [`artifacts/self_projects/content_provenance_md_fi/aggregate_consistency_check.py`](artifacts/self_projects/content_provenance_md_fi/aggregate_consistency_check.py) | 3,331 | `e6eaea9b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/content_provenance_md_fi/project_report.md`](artifacts/self_projects/content_provenance_md_fi/project_report.md) | 24,209 | `0bbbfc84` | Redacted IDs | L1 |
| [`artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter.py`](artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter.py) | 4,266 | `24c96b22` | Redacted IDs | L2 |
| [`artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v2.py`](artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v2.py) | 5,857 | `102b91b1` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v3.py`](artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v3.py) | 6,235 | `64082861` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v4.py`](artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v4.py) | 8,451 | `33ad9241` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v5.py`](artifacts/self_projects/content_provenance_md_fi/provenance_layer_counter_v5.py) | 3,774 | `dc1a883d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/content_provenance_md_fi/v4_check.py`](artifacts/self_projects/content_provenance_md_fi/v4_check.py) | 2,770 | `449669e4` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/content_provenance_md_fi/v5_check.py`](artifacts/self_projects/content_provenance_md_fi/v5_check.py) | 2,935 | `7cd0fd05` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/crossref_date_fields_dec/date_field_comparator.py`](artifacts/self_projects/crossref_date_fields_dec/date_field_comparator.py) | 8,096 | `7611cee5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_fields_dec/h2_batch_probe.html`](artifacts/self_projects/crossref_date_fields_dec/h2_batch_probe.html) | 3,312 | `abff630d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_fields_dec/h2_issued_min_check.py`](artifacts/self_projects/crossref_date_fields_dec/h2_issued_min_check.py) | 2,556 | `d004d8ef` | Redacted IDs | L1 |
| [`artifacts/self_projects/crossref_date_fields_dec/h2_scan.py`](artifacts/self_projects/crossref_date_fields_dec/h2_scan.py) | 2,804 | `d99fdfb3` | Redacted IDs | L1 |
| [`artifacts/self_projects/crossref_date_fields_dec/time_basis_audit.py`](artifacts/self_projects/crossref_date_fields_dec/time_basis_audit.py) | 2,809 | `e5c1d85e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_fields_dec/time_basis_audit_v2.py`](artifacts/self_projects/crossref_date_fields_dec/time_basis_audit_v2.py) | 4,322 | `bb3f4d86` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_gap_ruler/_verify_2026-12-16.py`](artifacts/self_projects/crossref_date_gap_ruler/_verify_2026-12-16.py) | 1,232 | `36656e23` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_gap_ruler/_verify_posted_2026-12-17.py`](artifacts/self_projects/crossref_date_gap_ruler/_verify_posted_2026-12-17.py) | 945 | `6e9814e2` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_gap_ruler/calc_empirical_2026-12-16.py`](artifacts/self_projects/crossref_date_gap_ruler/calc_empirical_2026-12-16.py) | 1,079 | `4d19a947` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_date_gap_ruler/date_gap_ruler.py`](artifacts/self_projects/crossref_date_gap_ruler/date_gap_ruler.py) | 19,417 | `8e79b79d` | Redacted IDs | L1 |
| [`artifacts/self_projects/crossref_date_gap_ruler/ruler_selfcheck.html`](artifacts/self_projects/crossref_date_gap_ruler/ruler_selfcheck.html) | 3,336 | `1bbba42a` | Redacted IDs | L2 |
| [`artifacts/self_projects/crossref_print_date_gran/era_confound_check.py`](artifacts/self_projects/crossref_print_date_gran/era_confound_check.py) | 4,518 | `06137c4f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_print_date_gran/granularity_histogram.py`](artifacts/self_projects/crossref_print_date_gran/granularity_histogram.py) | 4,863 | `8f43f95c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_print_date_gran/project_report.md`](artifacts/self_projects/crossref_print_date_gran/project_report.md) | 19,388 | `cdb90f92` | Redacted IDs | L2 |
| [`artifacts/self_projects/crossref_print_date_gran/round6_offset8_recheck.py`](artifacts/self_projects/crossref_print_date_gran/round6_offset8_recheck.py) | 5,106 | `c1d8d551` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/crossref_print_date_gran/samples_published_print.json`](artifacts/self_projects/crossref_print_date_gran/samples_published_print.json) | 7,916 | `f2c4cb68` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/distribution_raw_readme/project_report.md`](artifacts/self_projects/distribution_raw_readme/project_report.md) | 9,052 | `c9b9d389` | Redacted IDs | L2 |
| [`artifacts/self_projects/docs_markdown_alternate/project_report.md`](artifacts/self_projects/docs_markdown_alternate/project_report.md) | 7,753 | `bbdb77cb` | Redacted IDs | L2 |
| [`artifacts/self_projects/doi_metadata_sanity/CHECKLIST.md`](artifacts/self_projects/doi_metadata_sanity/CHECKLIST.md) | 13,265 | `bf212b33` | Redacted IDs | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/check_doi_record.py`](artifacts/self_projects/doi_metadata_sanity/check_doi_record.py) | 10,678 | `4f62adf7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/check_doi_record_v0.4_compact.py`](artifacts/self_projects/doi_metadata_sanity/check_doi_record_v0.4_compact.py) | 7,743 | `d9b1387c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/check_v0.4_inline.py`](artifacts/self_projects/doi_metadata_sanity/check_v0.4_inline.py) | 4,262 | `f408290d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/crossref_record_empirical_10.1108_09504120310503845.md`](artifacts/self_projects/doi_metadata_sanity/crossref_record_empirical_10.1108_09504120310503845.md) | 4,086 | `85b9d470` | Redacted IDs | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/crossref_select_recipe_2026-12-16.md`](artifacts/self_projects/doi_metadata_sanity/crossref_select_recipe_2026-12-16.md) | 3,344 | `c43f2fc8` | Redacted IDs | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/fallback_ladder_selfcheck.html`](artifacts/self_projects/doi_metadata_sanity/fallback_ladder_selfcheck.html) | 6,786 | `c5ce9ee7` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/manual_trace_2026-12-16.md`](artifacts/self_projects/doi_metadata_sanity/manual_trace_2026-12-16.md) | 4,303 | `3047282b` | Redacted IDs | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/positive_control_empirical_10.1038_nature12373.md`](artifacts/self_projects/doi_metadata_sanity/positive_control_empirical_10.1038_nature12373.md) | 5,669 | `2479496e` | Redacted IDs | L1 |
| [`artifacts/self_projects/doi_metadata_sanity/project_report.md`](artifacts/self_projects/doi_metadata_sanity/project_report.md) | 18,705 | `45a811f0` | Redacted IDs | L2 |
| [`artifacts/self_projects/doi_metadata_sanity/rule_logic_selfcheck.html`](artifacts/self_projects/doi_metadata_sanity/rule_logic_selfcheck.html) | 5,177 | `d3394a64` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/doi_metadata_sanity/third_party_evidence_2026-12-16.md`](artifacts/self_projects/doi_metadata_sanity/third_party_evidence_2026-12-16.md) | 4,354 | `9726fcf6` | Redacted IDs | L2 |
| [`artifacts/self_projects/donation_social_proof_co/pageviews_monthly_table_2026-12-19.md`](artifacts/self_projects/donation_social_proof_co/pageviews_monthly_table_2026-12-19.md) | 11,194 | `5e250137` | Redacted IDs | L1 |
| [`artifacts/self_projects/donation_social_proof_co/project_report.md`](artifacts/self_projects/donation_social_proof_co/project_report.md) | 46,788 | `7b09cc4c` | Redacted IDs | L2 |
| [`artifacts/self_projects/evidence_attachment_matr/attachment_matrix_card.html`](artifacts/self_projects/evidence_attachment_matr/attachment_matrix_card.html) | 12,190 | `cd9660b0` | Redacted IDs | L1 |
| [`artifacts/self_projects/evidence_attachment_matr/project_report.md`](artifacts/self_projects/evidence_attachment_matr/project_report.md) | 22,519 | `77713a18` | Redacted IDs | L2 |
| [`artifacts/self_projects/evidence_attachment_matr/recompute_sha256_demo.py`](artifacts/self_projects/evidence_attachment_matr/recompute_sha256_demo.py) | 1,167 | `6dbb1970` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/bool_P1.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/bool_P1.html) | 1,111 | `c0a23b9e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/classes_probe.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/classes_probe.html) | 1,961 | `311180dc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/final10.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/final10.html) | 2,045 | `15fcd61e` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/final_verdict.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/final_verdict.html) | 1,529 | `9435e6e5` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/percase_signature.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/percase_signature.html) | 1,515 | `b96dbd98` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api.html) | 1,705 | `5166a4eb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_big.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_big.html) | 2,333 | `96dcc2a0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_booleans.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_booleans.html) | 2,514 | `40109b3f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_report.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_report.html) | 1,763 | `6d123bc6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_sync.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_sync.html) | 1,510 | `3bab2443` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_text.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/probe_markdown_api_text.html) | 1,173 | `371e0ddc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_A.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_A.html) | 1,216 | `0590ee53` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_B.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_B.html) | 1,225 | `37f878af` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_B2.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_B2.html) | 1,229 | `d9417ff4` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_oneshot.html`](artifacts/self_projects/gfm_spec_runtime_gap_pro/verdict_oneshot.html) | 2,101 | `61768f67` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/github_docs_machine_entr/notes_step1_search_api_2026-12-29.md`](artifacts/self_projects/github_docs_machine_entr/notes_step1_search_api_2026-12-29.md) | 6,706 | `43e91f9e` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_docs_machine_entr/notes_step2_billing_entry_map_2026-12-29.md`](artifacts/self_projects/github_docs_machine_entr/notes_step2_billing_entry_map_2026-12-29.md) | 8,983 | `e6ba0151` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_docs_machine_entr/notes_step3_size_bound_version_enum_2026-12-29.md`](artifacts/self_projects/github_docs_machine_entr/notes_step3_size_bound_version_enum_2026-12-29.md) | 7,703 | `34907a95` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_docs_machine_entr/notes_step4_page_bound_500_cap_2026-12-29.md`](artifacts/self_projects/github_docs_machine_entr/notes_step4_page_bound_500_cap_2026-12-29.md) | 5,865 | `c563e438` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_docs_machine_entr/notes_step5_billing_fulltext_cap_closed_2026-12-29.md`](artifacts/self_projects/github_docs_machine_entr/notes_step5_billing_fulltext_cap_closed_2026-12-29.md) | 5,058 | `17e1fe69` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_docs_machine_entr/project_report.md`](artifacts/self_projects/github_docs_machine_entr/project_report.md) | 8,529 | `4f2f81e8` | Redacted IDs | L2 |
| [`artifacts/self_projects/github_issue_active_pres/crossday_recheck_worksheet_drafted_2026-12-30.md`](artifacts/self_projects/github_issue_active_pres/crossday_recheck_worksheet_drafted_2026-12-30.md) | 9,098 | `5703b9c8` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_issue_active_pres/evidence_2026-12-30.md`](artifacts/self_projects/github_issue_active_pres/evidence_2026-12-30.md) | 20,289 | `e878310f` | Redacted IDs | L1 |
| [`artifacts/self_projects/github_issue_active_pres/project_report.md`](artifacts/self_projects/github_issue_active_pres/project_report.md) | 12,049 | `53ba14cc` | Redacted IDs | L2 |
| [`artifacts/self_projects/githubuniverse_sessionca/notes_step1_flow_api_param_ladder_2026-12-29.md`](artifacts/self_projects/githubuniverse_sessionca/notes_step1_flow_api_param_ladder_2026-12-29.md) | 4,467 | `3cf780e0` | Redacted IDs | L1 |
| [`artifacts/self_projects/githubuniverse_sessionca/notes_step2_dns_proof_and_token_shape_2026-12-29.md`](artifacts/self_projects/githubuniverse_sessionca/notes_step2_dns_proof_and_token_shape_2026-12-29.md) | 5,137 | `1bf46ec6` | Redacted IDs | L1 |
| [`artifacts/self_projects/githubuniverse_sessionca/probe_api_fetch.html`](artifacts/self_projects/githubuniverse_sessionca/probe_api_fetch.html) | 1,265 | `cfb30be6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/githubuniverse_sessionca/probe_sync_xhr.html`](artifacts/self_projects/githubuniverse_sessionca/probe_sync_xhr.html) | 1,129 | `a2bd90a9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/githubuniverse_sessionca/project_report.md`](artifacts/self_projects/githubuniverse_sessionca/project_report.md) | 4,137 | `795830d0` | Redacted IDs | L2 |
| [`artifacts/self_projects/help_leaf_effective_date/evidence_ledger.json`](artifacts/self_projects/help_leaf_effective_date/evidence_ledger.json) | 13,556 | `86b914ae` | Redacted IDs | L1 |
| [`artifacts/self_projects/help_leaf_effective_date/project_report.md`](artifacts/self_projects/help_leaf_effective_date/project_report.md) | 20,185 | `a253e705` | Redacted IDs | L2 |
| [`artifacts/self_projects/help_leaf_effective_date/wayback_despike_check.py`](artifacts/self_projects/help_leaf_effective_date/wayback_despike_check.py) | 3,773 | `c3e8f454` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/help_leaf_effective_date/wayback_length_anchor.py`](artifacts/self_projects/help_leaf_effective_date/wayback_length_anchor.py) | 4,728 | `f9ed1440` | Yes (byte-exact) | L2 |
| [`artifacts/self_projects/help_leaf_effective_date/wayback_length_anchor_v02_cdx_fixed.py`](artifacts/self_projects/help_leaf_effective_date/wayback_length_anchor_v02_cdx_fixed.py) | 4,360 | `837069ef` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc.py) | 1,577 | `a4f90eb6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v10_closedloop.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v10_closedloop.py) | 3,462 | `40fb204d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v11_jitter.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v11_jitter.py) | 2,798 | `37c60335` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v12_smax_selfconsistent.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v12_smax_selfconsistent.py) | 3,632 | `5a91cd2d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v13_itl_wall.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v13_itl_wall.py) | 2,782 | `ff5695e9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v14_unified_ledger.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v14_unified_ledger.py) | 3,445 | `eaa8a869` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v16_swap_denominator.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v16_swap_denominator.py) | 4,015 | `38dd9b9f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v17_swap_pct_post_growth.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v17_swap_pct_post_growth.py) | 3,531 | `784c9b60` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v18_swap_over_old_total.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v18_swap_over_old_total.py) | 3,563 | `30971029` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v19_swap_pullback.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v19_swap_pullback.py) | 3,780 | `cd28696c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v2.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v2.py) | 5,838 | `6e7e525b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v20_swap_rebound.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v20_swap_rebound.py) | 2,683 | `60ba98be` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v21_rate_endpoint_fix.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v21_rate_endpoint_fix.py) | 2,634 | `863100de` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v22_swap_drift_down.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v22_swap_drift_down.py) | 3,077 | `c9b44862` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v23_loopback_h3.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v23_loopback_h3.py) | 5,200 | `e2613c32` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v24_buffer_step.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v24_buffer_step.py) | 5,205 | `887b6d14` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v2_print.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v2_print.py) | 1,944 | `48d11e64` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v3.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v3.py) | 6,717 | `f75b71c6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v3_print.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v3_print.py) | 2,329 | `d25ff2c1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v4.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v4.py) | 2,332 | `1e87f3cd` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v5.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v5.py) | 1,342 | `668c169b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v6.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v6.py) | 3,017 | `cb65a18c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v6_print.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v6_print.py) | 2,065 | `0a72f6ee` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v7_sim.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v7_sim.py) | 2,243 | `324a8cca` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v8_refute.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v8_refute.py) | 2,460 | `37ceb541` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v9_sim_fixed.py`](artifacts/self_projects/layer_split_sync_rounds/ledger_calc_v9_sim_fixed.py) | 2,431 | `8a23543a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase2_saturation_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase2_saturation_report.md) | 5,607 | `17347e01` | Redacted IDs | L2 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase3_ceiling_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase3_ceiling_report.md) | 5,051 | `c1fd66b6` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase4_batch_payload_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase4_batch_payload_report.md) | 6,352 | `772e4ac5` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase5_itl_wall_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase5_itl_wall_report.md) | 6,093 | `d8d738f7` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase6_unified_ledger_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase6_unified_ledger_report.md) | 5,077 | `86fd3d5a` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase7_gate_wait_term.md`](artifacts/self_projects/layer_split_sync_rounds/phase7_gate_wait_term.md) | 22,894 | `7ca793e2` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase8_loopback_h3_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase8_loopback_h3_report.md) | 6,051 | `258bf9d4` | Redacted IDs | L1 |
| [`artifacts/self_projects/layer_split_sync_rounds/phase9_buffer_step_report.md`](artifacts/self_projects/layer_split_sync_rounds/phase9_buffer_step_report.md) | 5,450 | `09b85113` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/compare_window_sensitivity.py`](artifacts/self_projects/marketing_page_substance/compare_window_sensitivity.py) | 5,658 | `916c40d3` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/gate_check_b3.py`](artifacts/self_projects/marketing_page_substance/gate_check_b3.py) | 2,843 | `f44f4245` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_p2_b3_stats.py`](artifacts/self_projects/marketing_page_substance/measure_p2_b3_stats.py) | 4,657 | `7dc03176` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_p2_b4_stats.py`](artifacts/self_projects/marketing_page_substance/measure_p2_b4_stats.py) | 1,869 | `14bfdc69` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_p2_b5_stats.py`](artifacts/self_projects/marketing_page_substance/measure_p2_b5_stats.py) | 2,721 | `2513a48c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_phase2_batch.py`](artifacts/self_projects/marketing_page_substance/measure_phase2_batch.py) | 10,591 | `8fd19227` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_phase2_batch2.py`](artifacts/self_projects/marketing_page_substance/measure_phase2_batch2.py) | 6,442 | `72b1576f` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_phase2_batch3.py`](artifacts/self_projects/marketing_page_substance/measure_phase2_batch3.py) | 14,057 | `6c916303` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_phase2_batch_cn.py`](artifacts/self_projects/marketing_page_substance/measure_phase2_batch_cn.py) | 2,861 | `a2352134` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_phase2_batch_en.py`](artifacts/self_projects/marketing_page_substance/measure_phase2_batch_en.py) | 5,759 | `fff00157` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_phase2_partial.py`](artifacts/self_projects/marketing_page_substance/measure_phase2_partial.py) | 3,765 | `5a2e5f61` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_pilot.py`](artifacts/self_projects/marketing_page_substance/measure_pilot.py) | 4,411 | `479ca122` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_pricing_probe.py`](artifacts/self_projects/marketing_page_substance/measure_pricing_probe.py) | 2,831 | `872b1f9b` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/measure_text_ratio_gap.py`](artifacts/self_projects/marketing_page_substance/measure_text_ratio_gap.py) | 3,512 | `583ab921` | Redacted IDs | L1 |
| [`artifacts/self_projects/marketing_page_substance/substance_ratio.csv`](artifacts/self_projects/marketing_page_substance/substance_ratio.csv) | 1,587 | `eeddc0fd` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/opaque_param_epoch_probe/01_research_notes.md`](artifacts/self_projects/opaque_param_epoch_probe/01_research_notes.md) | 1,216 | `9cf876b8` | Redacted IDs | L1 |
| [`artifacts/self_projects/opaque_param_epoch_probe/02_analysis_and_draft.md`](artifacts/self_projects/opaque_param_epoch_probe/02_analysis_and_draft.md) | 1,989 | `71bc0e3d` | Redacted IDs | L1 |
| [`artifacts/self_projects/opaque_param_epoch_probe/03_verdict_and_lessons.md`](artifacts/self_projects/opaque_param_epoch_probe/03_verdict_and_lessons.md) | 1,693 | `286e4fa9` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/channel_header_noise_2026-12-19.md`](artifacts/self_projects/privacy_page_audit_matri/channel_header_noise_2026-12-19.md) | 3,893 | `f39faf14` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/checklist_downgrade_notice_2026-12-19.md`](artifacts/self_projects/privacy_page_audit_matri/checklist_downgrade_notice_2026-12-19.md) | 1,819 | `4c5d0e0f` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/field_checklist_v0.csv`](artifacts/self_projects/privacy_page_audit_matri/field_checklist_v0.csv) | 2,742 | `e19aa338` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/firstscreen_readability_conclusion_2026-12-19.md`](artifacts/self_projects/privacy_page_audit_matri/firstscreen_readability_conclusion_2026-12-19.md) | 4,227 | `bd215344` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/firstscreen_readability_v1_2026-12-19.csv`](artifacts/self_projects/privacy_page_audit_matri/firstscreen_readability_v1_2026-12-19.csv) | 396 | `ed4efe4c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/firstscreen_readability_v2_2026-12-19.csv`](artifacts/self_projects/privacy_page_audit_matri/firstscreen_readability_v2_2026-12-19.csv) | 1,214 | `af8dc4f9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/project_report.md`](artifacts/self_projects/privacy_page_audit_matri/project_report.md) | 8,710 | `c2950dd2` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/receipts.jsonl`](artifacts/self_projects/privacy_page_audit_matri/receipts.jsonl) | 5,964 | `94dbe351` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/receipts_r10.jsonl`](artifacts/self_projects/privacy_page_audit_matri/receipts_r10.jsonl) | 2,210 | `828aeea8` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/receipts_r9.jsonl`](artifacts/self_projects/privacy_page_audit_matri/receipts_r9.jsonl) | 4,830 | `4f8325b0` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/round_r10_seven_page_firstscreen_2026-12-19.md`](artifacts/self_projects/privacy_page_audit_matri/round_r10_seven_page_firstscreen_2026-12-19.md) | 4,216 | `7d3c4562` | Redacted IDs | L2 |
| [`artifacts/self_projects/privacy_page_audit_matri/round_r8_mozilla_firstscreen_2026-12-19.md`](artifacts/self_projects/privacy_page_audit_matri/round_r8_mozilla_firstscreen_2026-12-19.md) | 3,352 | `16ed584c` | Redacted IDs | L1 |
| [`artifacts/self_projects/privacy_page_audit_matri/round_r9_final_window_cap_downgrade_2026-12-19.md`](artifacts/self_projects/privacy_page_audit_matri/round_r9_final_window_cap_downgrade_2026-12-19.md) | 4,301 | `db46b67d` | Redacted IDs | L2 |
| [`artifacts/self_projects/privacy_page_audit_matri/seed_annotation_google_privacy.json`](artifacts/self_projects/privacy_page_audit_matri/seed_annotation_google_privacy.json) | 1,421 | `53164c8e` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/privacy_page_audit_matri/seed_annotation_google_privacy_v1_deheadered.json`](artifacts/self_projects/privacy_page_audit_matri/seed_annotation_google_privacy_v1_deheadered.json) | 1,745 | `e26e6576` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/raw_vs_normalised_dual_g/evidence_samecell_identity_2026-12-31.md`](artifacts/self_projects/raw_vs_normalised_dual_g/evidence_samecell_identity_2026-12-31.md) | 3,644 | `2f58fb1d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/raw_vs_normalised_dual_g/evidence_sim_outputs_2026-12-31.md`](artifacts/self_projects/raw_vs_normalised_dual_g/evidence_sim_outputs_2026-12-31.md) | 3,889 | `a64341eb` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/raw_vs_normalised_dual_g/evidence_yearbias_sweep_2026-12-31.md`](artifacts/self_projects/raw_vs_normalised_dual_g/evidence_yearbias_sweep_2026-12-31.md) | 4,171 | `2425f17c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/raw_vs_normalised_dual_g/probe_cors.html`](artifacts/self_projects/raw_vs_normalised_dual_g/probe_cors.html) | 733 | `69e2fa52` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/raw_vs_normalised_dual_g/probe_fetch.html`](artifacts/self_projects/raw_vs_normalised_dual_g/probe_fetch.html) | 459 | `6f66b76c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/raw_vs_normalised_dual_g/project_report.md`](artifacts/self_projects/raw_vs_normalised_dual_g/project_report.md) | 16,604 | `6ca6c3aa` | Redacted IDs | L2 |
| [`artifacts/self_projects/render_fallback_version/probe_page.html`](artifacts/self_projects/render_fallback_version/probe_page.html) | 5,167 | `c78e5219` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/render_fallback_version/project_report.md`](artifacts/self_projects/render_fallback_version/project_report.md) | 14,955 | `a969faae` | Redacted IDs | L2 |
| [`artifacts/self_projects/retry_admissibility_matr/seed_robust.py`](artifacts/self_projects/retry_admissibility_matr/seed_robust.py) | 4,597 | `23a8bb20` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/retry_admissibility_matr/sim_cancel_ghost.py`](artifacts/self_projects/retry_admissibility_matr/sim_cancel_ghost.py) | 5,407 | `09797a8f` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/retry_admissibility_matr/sim_cancel_ghost_v4fix.py`](artifacts/self_projects/retry_admissibility_matr/sim_cancel_ghost_v4fix.py) | 7,010 | `90d5a1bc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/retry_admissibility_matr/sim_inflight_race.py`](artifacts/self_projects/retry_admissibility_matr/sim_inflight_race.py) | 4,254 | `0149591c` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/retry_admissibility_matr/sim_key_acceptance.py`](artifacts/self_projects/retry_admissibility_matr/sim_key_acceptance.py) | 5,792 | `0d23abac` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/retry_admissibility_matr/sim_retry_policy.py`](artifacts/self_projects/retry_admissibility_matr/sim_retry_policy.py) | 4,801 | `71b60cd6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/retry_admissibility_matr/sim_sensitivity_verify_noise.py`](artifacts/self_projects/retry_admissibility_matr/sim_sensitivity_verify_noise.py) | 4,275 | `ffd168b5` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/retry_admissibility_matr/sim_verifiable_sweep.py`](artifacts/self_projects/retry_admissibility_matr/sim_verifiable_sweep.py) | 4,781 | `fc66bd33` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/checker.py`](artifacts/self_projects/status_incident_window_l/checker.py) | 10,739 | `f2a48b4b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/e2e_check_v20.py`](artifacts/self_projects/status_incident_window_l/e2e_check_v20.py) | 5,066 | `169dbb8d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/paste_ingest.py`](artifacts/self_projects/status_incident_window_l/paste_ingest.py) | 4,452 | `62a2a100` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/paste_ingest_e2e_check.py`](artifacts/self_projects/status_incident_window_l/paste_ingest_e2e_check.py) | 4,258 | `0066a1d1` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/probe_components_fetch.html`](artifacts/self_projects/status_incident_window_l/probe_components_fetch.html) | 690 | `282a7d5a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/project_report.md`](artifacts/self_projects/status_incident_window_l/project_report.md) | 46,638 | `6c1cc801` | Redacted IDs | L2 |
| [`artifacts/self_projects/status_incident_window_l/resolve_when_inputs_arrive.py`](artifacts/self_projects/status_incident_window_l/resolve_when_inputs_arrive.py) | 4,275 | `9b28277a` | Redacted IDs | L2 |
| [`artifacts/self_projects/status_incident_window_l/rolling_label_test.py`](artifacts/self_projects/status_incident_window_l/rolling_label_test.py) | 5,246 | `e3b7a916` | Redacted IDs | L2 |
| [`artifacts/self_projects/status_incident_window_l/rolling_window_confound.py`](artifacts/self_projects/status_incident_window_l/rolling_window_confound.py) | 3,097 | `b74cd1f0` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/status_incident_window_l/selftest_mini.py`](artifacts/self_projects/status_incident_window_l/selftest_mini.py) | 2,468 | `b82f6b0c` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/status_incident_window_l/t13_discriminant.py`](artifacts/self_projects/status_incident_window_l/t13_discriminant.py) | 2,237 | `e800155c` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/status_incident_window_l/t18_discriminant.py`](artifacts/self_projects/status_incident_window_l/t18_discriminant.py) | 3,140 | `286e59d0` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/status_incident_window_l/timeline_fit.py`](artifacts/self_projects/status_incident_window_l/timeline_fit.py) | 3,570 | `c5b5d649` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/status_incident_window_l/tz_render_test.py`](artifacts/self_projects/status_incident_window_l/tz_render_test.py) | 3,199 | `d7b5fbd0` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/status_incident_window_l/ulid_decode.py`](artifacts/self_projects/status_incident_window_l/ulid_decode.py) | 1,736 | `3dad8a45` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/structured_payload_field/classifier_v2_five_state_and_rename_2026-12-20.md`](artifacts/self_projects/structured_payload_field/classifier_v2_five_state_and_rename_2026-12-20.md) | 5,568 | `8d5eebc1` | Redacted IDs | L1 |
| [`artifacts/self_projects/structured_payload_field/classifier_v3_same_type_2026-12-20.md`](artifacts/self_projects/structured_payload_field/classifier_v3_same_type_2026-12-20.md) | 5,270 | `39c39d85` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/field_drift_classifier.py`](artifacts/self_projects/structured_payload_field/field_drift_classifier.py) | 6,263 | `ce69161f` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/field_drift_classifier_v4.py`](artifacts/self_projects/structured_payload_field/field_drift_classifier_v4.py) | 8,686 | `c55f57e9` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/field_drift_classifier_v5_wikimedia.py`](artifacts/self_projects/structured_payload_field/field_drift_classifier_v5_wikimedia.py) | 9,715 | `6d706d2d` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/project_report.md`](artifacts/self_projects/structured_payload_field/project_report.md) | 14,925 | `bed96a5c` | Redacted IDs | L2 |
| [`artifacts/self_projects/structured_payload_field/v3_type_clash_probe.py`](artifacts/self_projects/structured_payload_field/v3_type_clash_probe.py) | 990 | `5795ba3d` | Yes (byte-exact) | **Exact Match** |
| [`artifacts/self_projects/structured_payload_field/v4_deep_kind_probe.py`](artifacts/self_projects/structured_payload_field/v4_deep_kind_probe.py) | 7,681 | `4e5791fc` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v4_deep_kind_probe_short.py`](artifacts/self_projects/structured_payload_field/v4_deep_kind_probe_short.py) | 4,868 | `9f599382` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v4_v3_regression_probe.py`](artifacts/self_projects/structured_payload_field/v4_v3_regression_probe.py) | 5,344 | `8bbb6165` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v4_verification_closed_2026-12-20.md`](artifacts/self_projects/structured_payload_field/v4_verification_closed_2026-12-20.md) | 4,567 | `90c162da` | Redacted IDs | L2 |
| [`artifacts/self_projects/structured_payload_field/v5_nan_deep_probe.py`](artifacts/self_projects/structured_payload_field/v5_nan_deep_probe.py) | 3,256 | `e1706a6b` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v5_wikimedia_short_probe.py`](artifacts/self_projects/structured_payload_field/v5_wikimedia_short_probe.py) | 5,281 | `83de6c2c` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v5_window_blocked_checkpoint_2026-12-20.md`](artifacts/self_projects/structured_payload_field/v5_window_blocked_checkpoint_2026-12-20.md) | 4,601 | `42eda064` | Redacted IDs | L2 |
| [`artifacts/self_projects/structured_payload_field/v6_delta_gate_t1t12.py`](artifacts/self_projects/structured_payload_field/v6_delta_gate_t1t12.py) | 4,400 | `05e33857` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v6_fieldlist_first_evidence_2026-12-20.md`](artifacts/self_projects/structured_payload_field/v6_fieldlist_first_evidence_2026-12-20.md) | 9,151 | `3e70f707` | Redacted IDs | L2 |
| [`artifacts/self_projects/structured_payload_field/v6_nan_guard_probe.py`](artifacts/self_projects/structured_payload_field/v6_nan_guard_probe.py) | 4,088 | `be1f91e6` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v6_wikimedia_nan_guard_probe.py`](artifacts/self_projects/structured_payload_field/v6_wikimedia_nan_guard_probe.py) | 6,755 | `f51c3a87` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v6_wm_nan_2.py`](artifacts/self_projects/structured_payload_field/v6_wm_nan_2.py) | 5,180 | `f11392b8` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v6_wm_nan_short.py`](artifacts/self_projects/structured_payload_field/v6_wm_nan_short.py) | 5,588 | `e597b48a` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/structured_payload_field/v7_wikimedia_rebucket_v5_closed_2026-12-20.md`](artifacts/self_projects/structured_payload_field/v7_wikimedia_rebucket_v5_closed_2026-12-20.md) | 6,594 | `763d3caa` | Redacted IDs | L2 |
| [`artifacts/self_projects/tail_latency_binpack/STATUS.md`](artifacts/self_projects/tail_latency_binpack/STATUS.md) | 6,579 | `f399a8d8` | Redacted IDs | L1 |
| [`artifacts/self_projects/tail_latency_binpack/VERDICT_2026-12-23.md`](artifacts/self_projects/tail_latency_binpack/VERDICT_2026-12-23.md) | 7,199 | `326ea360` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/tail_latency_binpack/sim_binpack_tail.py`](artifacts/self_projects/tail_latency_binpack/sim_binpack_tail.py) | 7,900 | `dadc1e23` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/tail_latency_binpack/sim_runner.html`](artifacts/self_projects/tail_latency_binpack/sim_runner.html) | 4,632 | `4ebedcbe` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/three_date_ruler/three_date_ruler.py`](artifacts/self_projects/three_date_ruler/three_date_ruler.py) | 7,838 | `a2d64884` | Yes (byte-exact) | L1 |
| [`artifacts/self_projects/tool_eye_interactive_probe/project_report.md`](artifacts/self_projects/tool_eye_interactive_probe/project_report.md) | 6,913 | `9abcafdd` | Redacted IDs | L2 |
| [`artifacts/self_projects/tos_effective_date_seman/project_report.md`](artifacts/self_projects/tos_effective_date_seman/project_report.md) | 10,678 | `dbca7ea4` | Redacted IDs | L2 |
| [`artifacts/self_projects/vine_about_d56b5/project_report.md`](artifacts/self_projects/vine_about_d56b5/project_report.md) | 8,667 | `eb87769c` | Redacted IDs | L1 |
| [`artifacts/self_projects/vine_about_d56b5/stage1_receipt_17101213_2026-12-19.md`](artifacts/self_projects/vine_about_d56b5/stage1_receipt_17101213_2026-12-19.md) | 4,876 | `e158a9cc` | Redacted IDs | L1 |
| [`artifacts/self_projects/vine_about_d56b5/stage2_cdx_partial_2026-12-19.md`](artifacts/self_projects/vine_about_d56b5/stage2_cdx_partial_2026-12-19.md) | 5,169 | `da019757` | Redacted IDs | L2 |
| [`artifacts/self_projects/vine_about_d56b5/stage3_hn_heat_localization_2026-12-19.md`](artifacts/self_projects/vine_about_d56b5/stage3_hn_heat_localization_2026-12-19.md) | 4,516 | `c47d36f1` | Redacted IDs | L2 |

---
Controlled ablation benchmarks & independent technical audits available to research teams upon request: `outlook2007@outlook.com`.
