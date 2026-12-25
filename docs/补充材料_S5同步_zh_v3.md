# 补充材料 S5 同步记录 · round-013 候选 2（中文投稿稿 v3）

> 2026-12-26 ｜ 目录：`阶段3-Eurostat接触方式材料因子/补充材料/` ｜ 脚本：`_src/round013_material_agent/stage3/update_supp_s5_zh_v3.py` ｜ 结果：`_src/round013_material_agent/stage3/update_supp_s5_zh_v3_result.json`

## 1. 同步原因

补充材料于中文投稿稿 v1 阶段生成，其中补充表 S5 为 `STROBE_checklist_zh_v1.md` 的逐字节副本。中文投稿稿已修订至 v3，`STROBE_checklist_zh_v3.md` 已建立（含 2024 年 30 国、源表分层与本文取 TOTAL、21 类中 19 类方向一致等 v3 口径，Reported 33、Partial 0、N/A 1），而补充表 S5 仍为 v1 文本。为避免投稿补充材料与正文 v3 的 STROBE 口径不一致，将 S5 同步为 v3。

## 2. 本次改动

1. `补充表S5_STROBE报告清单.md` 更新为 `STROBE_checklist_zh_v3.md` 的逐字节副本，25,242 字节，SHA-256 `36cba113fdf014142a560025d773d3b9b7acfdf46bf97ebd8628320bf2c357e5`，与 `STROBE_checklist_zh_v3.md` 一致。
2. `补充材料清单.md` 标题改为「中文投稿稿 v3」，对应正文稿改为 `Manuscript_zh_v3_安全与环境学报.md`，S5 说明改为与 `STROBE_checklist_zh_v3.md` 逐字节一致，说明第 3 条引用改为 v3 稿件与 STROBE v3，2,580 字节，SHA-256 `d6cfbc03a9f10fe2568731e41bb04b60bd4e3c18c3f84baccaeedc56b353b25f`。
3. `build_supplementary_zh_v1.py` 中 STROBE 常量、MD_PATH 与清单模板的版本引用改为 v3，`verify_supplementary_zh_v1.py` 中 `s5_equals_strobe` 比对对象改为 `STROBE_checklist_zh_v3.md`。

其余 8 个文件逐字节不变：补充表 S1 至 S4、补充图 S1 的 PNG 与 TIF、补充图 S1 源数据 CSV、补充图注。S1 至 S4 与图件不依赖稿件版本，数值与阶段 2 结果文件一致。

## 3. 重跑与校验

- `build_supplementary_zh_v1.py` 重跑 exit 0，877 项断言 0 失败，输出 `_src/round013_material_agent/stage3/build_supplementary_zh_v3_s5update_stdout.txt` 与 `build_supplementary_zh_v1_check.json`。
- `verify_supplementary_zh_v1.py` 重跑 exit 0，1,698 项检查 0 失败，输出 `verify_supplementary_zh_v3_s5update_stdout.txt` 与 `verify_supplementary_zh_v1.json`。
- 改前改后哈希比对确认仅 `补充表S5_STROBE报告清单.md` 与 `补充材料清单.md` 两个文件变化，其余 8 个文件不变。

## 4. 门禁

- `writing_check` 通过（1,409 字，引号 0、破折号 0、分号 0、省略号 0、AI 腔无），日志 `_src/round013_material_agent/stage3/writing_check_supp_s5_v3_manifest.txt`。
- `gate_text` FAIL 0 / WARN 0，日志 `gate_text_supp_s5_v3_manifest.txt`。
- `writing-gate` PASS（AI 率 55.0 low，防御 0，AI 腔 0），日志 `_writing_gate_supp_s5_v3_manifest.txt`。

## 5. 未改动范围

未改 `Manuscript_zh_v3_安全与环境学报.md`（SHA-256 77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b）、`Manuscript_zh_v2_安全与环境学报.md`、`Manuscript_zh_v1_安全与环境学报.md`、`STROBE_checklist_zh_v3.md`（SHA-256 36cba113fdf014142a560025d773d3b9b7acfdf46bf97ebd8628320bf2c357e5）、`STROBE_checklist_zh_v1.md`、`STROBE_checklist_zh_v2.md`、v3 排版 DOCX 与 PDF、`数字对账_zh_v3.md`、`figures/` 目录与源数据、阶段 1 与阶段 2 任何文件、其他候选稿件、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。

## 6. 下一步

公开仓库同步 v3 全套素材（含本次更新后的补充材料）并回读验证，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（审稿费 400 元与按 10 页估算的版面费 6,900 元合计 7,300 元以作者确认为准）。
