# 补充材料生成记录 · round-013 候选 2 中文投稿稿 v1（拟投《安全与环境学报》）

> 2026-12-26 ｜ 目录：`阶段3-Eurostat接触方式材料因子/补充材料/` ｜ 生成脚本：`_src/round013_material_agent/stage3/build_supplementary_zh_v1.py` ｜ 独立校验脚本：`_src/round013_material_agent/stage3/verify_supplementary_zh_v1.py` ｜ 数据来源：阶段2 `results_stage2.json` 与 `matagent_panel.csv`

## 1. 生成清单

本目录共 10 个文件，对应 `Manuscript_zh_v1_安全与环境学报.md` 补充材料列表 6 项。

| 编号 | 文件 | 字节 | SHA-256 |
|---|---|---|---|
| 补充表S1 | `补充表S1_各国完整度与阈值国家名单_2014_2024.md` | 16,494 | 87cc3941658b7948e074c6714da89013f02fda198bed202e2dfe175b3daef409 |
| 补充表S2 | `补充表S2_年度描述序列与旗标_2014_2024.md` | 7,510 | b7322b7d6164bcab344d612d7c9937f570e6a3d47376004700f619d48279d363 |
| 补充表S3 | `补充表S3_完整度门槛_FAT计数门槛_分母口径与EU27汇总敏感性.md` | 7,920 | 7de8206c9525f6b76a40929ce316f4d98fe443e4f9ffaa67f79c9865cd17d3fd |
| 补充表S4 | `补充表S4_全部valid配对_符号检验与置换检验.md` | 18,864 | 65b8d17399e685d2a73386cb7bcf7b861aadeb8bf39942072bece5b3a34f923c |
| 补充表S5 | `补充表S5_STROBE报告清单.md` | 22,602 | 6c56682daf519da4d8492934a4e46f678b6397164d44840587919a60b80f9a5c |
| 补充图S1 | `补充图S1_完整度与FAT计数门槛敏感性.png` | 304,027 | 28f1de42b3aaebedbc2d8298df07d19303a7a952dec4ec8d43265483c4658f35 |
| 补充图S1 | `补充图S1_完整度与FAT计数门槛敏感性.tif` | 25,785,806 | b293b6daa8c8c48dc51fb1cfe389dd4980e09da66a1e8d66d70a81fd1adac77a |
| 补充图S1源数据 | `补充图S1_source.csv` | 3,422 | 309db67e378a47158d2d7dcd6a5ae8432b4a6fb858ac6c5896d1f49237809cd3 |
| 图注 | `补充图注.md` | 917 | 06eaa6bd9a48516a1ecb2dbd3034fd2498395cc17b4915810a7a121f528b026d |
| 清单 | `补充材料清单.md` | 2,580 | 33442b118be6466d440e9be9ed886f80d79c226e417e6eea9f475cc5a8898c47 |

## 2. 内容口径

- 补充表S1：S1A 为 2014 与 2024 年 31 国×2 严重度共 124 行完整度明细，含 TOTAL、sum21、完整度、valid、零值上报、主样本与状态说明。S1B 为两年两严重度的完整度门槛 0.80、0.85、0.90、0.95 与主样本国家名单共 20 行。S1C 为主样本、零值国、缺失国与同国同年配对样本、跨年配对样本共 20 行。零值国按 2014 年 D_GE4 与 FAT 各 8 国、2024 年 D_GE4 8 国与 FAT 9 国记录，英国 2024 年原表缺失。
- 补充表S2：S2A 为 2014 至 2024 年年度主样本国家数、主样本内带旗标国家数与全表旗标格数。S2B 为全表旗标汇总，五年旗标格数合计 1,562 格，均为 b 型，2020 年 29 国共 1,276 格。S2C 与 S2D 分别为 D_GE4 与 FAT 的 21 类年度中位份额，各 21 行×11 年。
- 补充表S3：S3A 为 2024 年完整度门槛敏感性表与门槛国家名单。S3B 为 2024 年 FAT 计数门槛 0、10、20、30 与 50 起的敏感性表与国家配对名单。S3C 为 2024 年主样本 sum21 与官方 TOTAL 两种分母的 21 类逐类对照，最大绝对差小于 0.6 个百分点。S3D 为 EU27_2020 官方聚合 2014 与 2024 年两严重度的 TOTAL、sum21、完整度与 21 类份额。
- 补充表S4：S4A 与 S4B 为 2024 年 21 对与 2014 年 23 对全部 valid 同国同年配对差，S4C 与 S4D 为 D_GE4 22 对与 FAT 21 对跨年全部 valid 配对变化，四表均含中位差、IQR、正负计数、bootstrap 95% 区间、Wilcoxon p、符号检验 p、置换均值 p 与 BH q，各 21 类。S4E 与 S4F 分别列主配对样本 2024 年 8 对与 2014 年 11 对的符号检验与置换检验，以及主样本跨年变化 D_GE4 13 对与 FAT 9 对的同组检验。
- 补充表S5：为 `STROBE_checklist_zh_v1.md` 的逐字节副本，SHA-256 与原件一致，未改动内容。
- 补充图S1：由 `figures/FigureS1_sensitivity.png` 与 `.tif` 逐字节归档，PNG 与 TIF 均为 600 dpi，源数据 `补充图S1_source.csv` 与 `figures/FigureS1_source.csv` 逐字节一致。补充图注为中英文对照。

## 3. 校验与门禁

- 生成脚本内置断言 877 项，0 失败，输出 `build_supplementary_zh_v1_check.json`。
- 独立校验脚本 `verify_supplementary_zh_v1.py` 解析 7 份 Markdown 中的全部表格并与 `results_stage2.json` 与 `matagent_panel.csv` 逐格比对，1698 项 0 失败，输出 `verify_supplementary_zh_v1.json`。校验覆盖 S1A 逐国 124 行原始值、S1B 与 S1C 全部名单、S2 全部年度数值、S3 全部敏感性表、S4 六表全部 21 类检验值、S5 与图件副本哈希、标点与草稿标记。
- writing_check：7 份 Markdown 全部通过，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无，日志 `writing_check_supplementary_zh_v1.txt`。
- gate_text：7 份 Markdown 全部可交付，FAIL 0 与 WARN 0，日志 `gate_text_supp_zh_v1_1.txt` 至 `gate_text_supp_zh_v1_7.txt` 与汇总 `gate_text_supp_zh_v1_all.txt`。
- writing-gate：7 份 Markdown 全部 PASS，S1 至 S4 与清单 AI 率 38.0 至 55.0 low，图注 684 字短文本 AI 率 61.4 仅参考，S5 AI 率 46.8 low，防御性命中仅 S5 有 2 处提示非阻断，AI 腔命中均为 0，日志 `writing_gate_supp_zh_v1_1.txt` 至 `writing_gate_supp_zh_v1_7.txt` 与汇总 `writing_gate_supp_zh_v1_all.txt`。

## 4. 影响范围与下一步

生成与校验未改 `Manuscript_zh_v1_安全与环境学报.md`（SHA-256 edc12113445076f7ab0ef25cda8f38dad5767998679ca91bee6902eb23a0b23d 未变）、`STROBE_checklist_zh_v1.md`、`figures/` 目录、创新性评估、目标刊推荐、本刊自引文件、数字对账与阶段2任何文件、阶段1与阶段2原数据与原结果、公开仓库、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。

下一步：按《安全与环境学报》投稿须知完成单栏 Word 排版，随后门 B 多厂商对抗审稿、门 A 逐页目检与门 C 机械检查，复核在投锁并按 PENDING 2026-12-26 条目办理投稿（审稿费 400 元与版面费 5900 元合计 6300 元以作者确认为准）。
