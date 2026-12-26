# 门 B 对抗自审记录（round-013 候选 2 · Eurostat ESAW 接触方式材料因子 hsw_ph3_09 · 英文投稿稿 v2 拟投 IAOEH）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v2_IAOEH.md`（218 行，38,901 字符，32,751 非空白字符，39,083 字节，SHA-256 ad6dc77bf8145b85fca12e2bd8db99474f1ca3319a730a5566305b055b7ad364），拟投 International Archives of Occupational and Environmental Health（IAOEH，Springer，Original Article）。
- 依据：`00_运行手册.md` 第六节与 `质量标准.md` 第八节与第九节。英文 v2 为英文稿首评，前序中文 v1 与 v2 门 B 记录见 `对抗自审_zh_v1.md` 与 `对抗自审_zh_v2.md`。
- 审稿轮次：英文投稿稿 v2 首评，三家不同厂商独立作答（DeepSeek 对抗角色，Kimi 独立第三家，智谱 GLM 复核角色）。Qwen 复核角色两次调用超时，失败记录保留，见第一节第 4 条。

## 一、审稿厂商与调用记录

1. 对抗角色 DeepSeek deepseek-v4-pro（DeepSeek API）：提示词 `gateB_en_v2_prompt_deepseek.txt`（48,934 字节，SHA-256 9bfedef835a0d71c9f4b1e672090aa1c7aa89a916f72ca52e65e1e1a77fa6ed0），prompt_tokens 13,350，completion_tokens 14,887（reasoning 13,399），max_tokens 16,000，temperature 0.2，elapsed 207.2 秒，finish stop。原始回复 `gateB_en_v2_deepseek_raw.json`（6,781 字符）。Verdict = Major revision，No P0。
2. 独立第三家 Kimi-K2.6（SiliconFlow，Moonshot）：提示词 `gateB_en_v2_prompt_kimi.txt`（49,003 字节，SHA-256 19e39bd0e45a38418a7f3275cb9a50c6b01a12646463d4d4e559f7e74ce1f060），prompt_tokens 13,318，completion_tokens 11,584（reasoning 10,444），max_tokens 16,000，temperature 0.2，elapsed 415.1 秒，finish stop。原始回复 `gateB_en_v2_kimi_raw.json`（5,036 字符）。Verdict = Minor revision，No P0。
3. 复核角色 智谱 GLM-4-flash（智谱 API）：提示词 `gateB_en_v2_prompt_zhipu.txt`（49,178 字节，SHA-256 bb90e81f3bf30ded0697cac6919dc5bed9b15885098b7ea291d280197b37ad86，与 Qwen 复核提示词同文），prompt_tokens 13,461，completion_tokens 540，max_tokens 6,000，temperature 0.2，elapsed 14.1 秒，finish stop。原始回复 `gateB_en_v2_zhipu_raw.json`（2,830 字符）。Verdict = Major revision，No P0。
4. 备选复核 Qwen（SiliconFlow，阿里）：Qwen/Qwen2.5-72B-Instruct 首次 600 秒读取超时（`gateB_en_v2_qwen_raw.json`），扩大至 900 秒重试仍读取超时（`gateB_en_v2_qwen_retry_raw.json`），按不无限重试原则停用并改由同复核角色的智谱 GLM-4-flash 完成。三家不同厂商门槛仍满足（DeepSeek、Moonshot Kimi、智谱 GLM）。前一日中文 v2 复评时 Qwen/Qwen3.8-27B 曾 900 秒超时后改用 Qwen2.5-72B-Instruct 成功，该次英文提示词更长导致同模型也超时，属外部服务响应问题，不构成审稿缺口。

- 构建脚本 `_src/round013_material_agent/en_v1/build_gateB_en_v2_prompt.py`，调用脚本 `_src/round013_material_agent/stage3/run_gateB_zh_v1_vendor.py`。
- 三家提示词均含英文 v2 全文、研究摘要、IAOEH Aims & Scope 与 Original Article 要求、四问要求、前序中文门 B 记录与英文 v2 修订声明，并要求每家独立核对、不得预设前序修订已生效。

## 二、四问回答摘要

1. 贡献一句话
- DeepSeek：对报告较完整欧洲国家的 21 类 ESAW 材料因子份额与同国同年致死减非致死份额差作探索性描述比较，证据只支持进入 8 对与 11 对的国家，不支持欧洲整体。
- Kimi：质量过滤后的构成与同国同年致死减非致死配对差由表 2 与表 3 及敏感性分析支持，结论限于 2024 年 8 对的小样本。
- 智谱 GLM：提供材料因子类别的跨国比较，聚焦致死与非致死严重度梯度，有详细统计分析与与 Eurostat 数据对照支撑。

2. 相对最笨合理基准的增量
- DeepSeek：仅略强于官方 Eurostat 表，增量是统一 0.90 完整度门槛、零上报国排除、同国同年配对差与敏感性分析，但缺与已发布 EU27/Eurostat 表的正式并排基准对照。
- Kimi：相对简单 Eurostat 表增量真实但有限，Eurostat 不发布门槛过滤样本、零上报排除或同国同年严重度梯度，但稿件未把原始 Eurostat 基准并排展示。
- 智谱 GLM：强于简单对照，因为含完整度门槛、零上报排除、同国同年配对、Eurostat 对照与敏感性分析。

3. 结论是否超出证据
- DeepSeek：结论总体克制，反复写明不作趋势推断与不外推欧洲，但题目与摘要仍写 European occupational accidents 与 in Europe，结论首句称 21 类 showed a consistent composition and severity gradient，超出 8 至 13 个选定国家与两年国家集合不同的证据范围。
- Kimi：未超出证据，no trend is inferred、results are not extrapolated to Europe、BH q 仅探索性并写明 20 维单纯形约束，方向一致表述限定在所列类别与 19/21 同号，与表 3 及 3.3 节一致。
- 智谱 GLM：未超出证据，避免因果主张，属描述性分析，结果不外推，与报告统计量一致。

4. 目标刊是否接收
- DeepSeek：IAOEH 对口性处于边缘，稿件是记录事故构成的描述性生态学分析，不是含个体暴露或健康结局数据的暴露与健康结局关联研究，作为 Original Article 可能被认为偏薄，需加强新意或改为监测简报框架。
- Kimi：符合 IAOEH 范围，因使用协调欧洲数据讨论职业健康结局。审稿人会要求说明为何未用标准成分数据方法、加强生态学聚合的理由、确认表 3 Wilcoxon p 与附表 S4 精确检验一致。
- 智谱 GLM：可能送审且接受其范围，审稿人会要求澄清零上报国处理与排除大国后的解释。

## 三、前序问题与一致性核对

1. 前序中文两项 P0 在英文 v2 中已解决。三家均确认摘要列全 2024 年 D_GE4 前五类 28.00%、17.80%、8.42%、8.38%、6.55%，stable 已删并改为 directionally consistent，英文 v2 摘要方法补 descriptive cross-sectional comparison 与 two cross-sections (2014 and 2024) 后 STROBE 1a 已 Reported。
2. 摘要数字与正文及表 1 至表 3 一致。2024 年 D_GE4 主样本 13 国、FAT 主样本 10 国、8 对，2014 年 16 国、13 国、11 对。表 2 与表 3 的份额、配对差与 q 值同摘要对应。零上报国按未上报处理，完整度不低于 0.90 与 FAT 不少于 20 起规则一致，TOTAL 分母敏感性下前五类差异均小于 0.6 个百分点，参考文献按首现顺序编号，三条 IAOEH 本刊自引 [9][12][13] 相关且描述准确，STROBE 清单为 Reported 33、Partial 0、Pending 0、N/A 1，声明齐全。
3. 新发现的报告口径问题。表 3 注只写 p is the two-sided Wilcoxon test，而方法 2.3 写的是 two-sided Wilcoxon signed-rank test (approximation with tie correction)。2024 年 8 对全同号时 0.0143 是带连续性校正的正态近似值，附表 S4E 的精确符号检验 p = 0.0078、置换检验 p = 0.0075，同向且更显著（见 `补充材料_en_v1/Supplementary_Table_S4_all_valid_pairs_and_tests.md` S4E 段 MAT_1200 行）。数值本身无错，但表 3 注未写近似，摘要与结果未展示精确检验同向结论。
4. 英文 v2 与中文 v3、英文补充材料与补充材料_en_v1 的样本量、口径、表图与数字一致。未发现中文改写引入的新数字错误或新矛盾。

## 四、问题清单与逐条裁决

### P0（必须改完方可提交）
- 无。三家独立作答均为 No P0，前序中文两项 P0 均 CLEARED。

### P1（应改，实质弱点）
1. 统计检验表述与表 3 注不一致（DeepSeek P1-1、Kimi P1-2 与 P2 第 1 条、DeepSeek P2-3）。裁决：采信。方法 2.3 已写近似，表 3 注只写 Wilcoxon test，须在 v3 表 3 注改为 two-sided Wilcoxon signed-rank test with tie-corrected normal approximation，并在结果 3.3 节补一句说明附表 S4E 的精确符号检验与置换检验对 2024 年前列类别给出 p = 0.0078 与 0.0075，方向与显著性一致。不改任何数字。
2. 题目、摘要与结论的地理覆盖与一致性强表述（DeepSeek P1-2 与 P1-3，智谱 GLM P1-3，Kimi 认为无超证据）。裁决：部分采信 DeepSeek，存在分歧。稿内已写不作外推与不推断趋势，但题目 European occupational accidents、摘要 in Europe 与结论首句 21 material agents ... showed a consistent composition and severity gradient 确实可收窄。v3 在题目、摘要目的句与结论首句改为限定在 reporting-complete 选定欧洲国家与所列类别方向一致，不改任何数字与结论强度。
3. 摘要选择性报告配对差（Kimi P1-1）。裁决：采信。摘要列出 MAT_0900 的 +4.29 而略去绝对值更大的 MAT_0600 的 −6.04（0/8 为正，同 q = 0.0363）。v3 在摘要结果句补 non-powered hand tools 的 −6.04（0 of 8 positive）或在句首加 among the largest differences，保持摘要 300 词以内。
4. 摘要未标明 BH q 为探索性（DeepSeek P1-6，智谱 GLM P1-2）。裁决：采信。方法 2.3 与局限 L93 已写探索性，摘要结果只列 q 值。v3 在摘要结果或结论补 exploratory 限定，并将摘要内移动机械改用完整类名后仍守 300 词上限。
5. 代表性、地区集中与记录体系差异（Kimi P1-4，智谱 GLM P1-3）。裁决：采信。2024 年 8 对为 AT、BG、CZ、ES、HU、LV、PL、RO，排除 DE、FR、IT、NL、SE、DK、NO 后集中于中东欧，局限段未讨论这些国家是否共享相似记录与编码惯例。v3 在局限 L93 补一句说明。
6. 零上报国处理与有效性定义（智谱 GLM P1-1，DeepSeek P1-5）。裁决：DeepSeek P1-5 不成立，L47 原文已写 A country-year was valid when TOTAL was greater than 0, sum21 was greater than 0 and all 21 MAT cells had values，与零上报国定义为不矛盾。Zhipu P1-1 所指处理已在 2.1、2.2、2.4 与表 1 注写明，v3 仅在 2.2 补一句零上报国因 sum21 为 0 被有效性规则排除，消除歧义。
7. 文献 [13] Benkhalifa 2026 核验（DeepSeek P1-4）。裁决：不改。该文献经 reference_verify 核验 VERIFIED，PMID 43066772，DOI 10.1007/s00420-026-02256-w，34,699 条索赔、六类机制与综合风险评分中建筑业最高均出自摘要与正文，属在线先发，宜在 v3 参考文献补 advance online publication 标记。
8. STROBE 第 6b 项由 N/A 改 Reported（Kimi P1-3）。裁决：不采纳。STROBE 6b 原文为 For matched studies, give matching criteria and number of exposed and unexposed，本研究非匹配设计，6b 不适用。Kimi 所指样本量问题属第 10 项，清单已 Reported（2.3 L51、3.1 L61 与表 1）。STROBE 汇总仍为 Reported 33、Partial 0、Pending 0、N/A 1。
9. 与原始 Eurostat 表并排基准（DeepSeek 问 2 与建议 3，Kimi 问 2）。裁决：部分采信。正文 3.2 与 3.3 已报告 all-valid 与 EU27 参照，3.4 与 S3 有完整度与 EU27 结论，v3 在结果 3.4 补一句主样本与 all-valid 基准的直接对照（2024 年 D_GE4 的 MAT_0100 为 28.00% 对 26.44%，MAT_1400 为 17.80% 对 17.00%），使门槛与排除零上报国的增量显式可见，不新增分析。

### P2（可选改进）
10. 结果 3.2 末句重复 hand tools with unspecified power source（DeepSeek P2-1）。采信，v3 重写该句。
11. 表 1 注未说明完整度中位与范围是否含零上报国（DeepSeek P2-2）。采信，v3 表 1 注补 among valid country-years (zero-reporting countries excluded)。
12. 精确符号检验与置换检验 p 值只在附表 S4（DeepSeek P2-3）。并入 P1 第 1 条处理。
13. 公开仓库需同步最新英文稿与文件并匿名回读（DeepSeek P2-4）。采信，v3 完成后同步公开仓库并回读核验。
14. 摘要移动机械用全名（Kimi P2-1）。采信，与 P1 第 4 条合并处理。
15. 附表列每个配对的国家名单（Kimi P2-2）。已在 Supplementary Table S1C 列出主样本、配对、零上报与缺失国家名单，无需新增，v3 在正文引用处保持指向 S1。
16. 更详细局限讨论（智谱 GLM P2-1）。并入 P1 第 4 与第 5 条。

### 分歧裁决
17. 判决分歧：DeepSeek Major revision、Kimi Minor revision、智谱 GLM Major revision。裁决取保守结论 Major revision，因 P1 涉及题目摘要结论措辞、检验标注、代表性讨论与摘要完整性，均非 P0 级数据或可信度问题，三家均 No P0，修订后复评即可。
18. 结论是否超证据：Kimi 认为不超，DeepSeek 认为题目、摘要与结论首句超出，智谱 GLM 认为不超。裁决部分采信 DeepSeek 的收窄建议，不改统计结果与结论方向。
19. Kimi 对 STROBE 6b 的意见不采纳，理由见第 8 条。DeepSeek 对有效性定义冲突的指认不成立，理由见第 6 条。
20. Qwen 两次超时属外部服务响应问题，已由智谱 GLM-4-flash 完成复核角色并保留失败记录，不构成审稿缺口。

## 五、结论与下一步

- 门 B 英文 v2 首评结论：三家不同厂商（DeepSeek、Kimi、智谱 GLM）独立作答，P0 清零（三家均 No P0），三家判决为 Major revision / Minor revision / Major revision，综合取 Major revision，须按第四节裁决完成 v3 修订后复评。
- 下一步：出 `Manuscript_en_v3_IAOEH.md` 落实第四节可执行项（P1 第 1 至第 5、9 条与 P2 第 10 至 14 条），同步英文 STROBE 清单、数字对账与 paper_quality_gate，再请至少 2 家含 1 家与原审不同厂商复评确认 P0 为零并逐条核对已改项，随后门 A 逐页目检、门 C 机械检查与 IAOEH 投稿排版。
- 本次未改英文 v2 稿件、中文稿件与排版件、中英文图件、英文补充材料、STROBE 清单、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、改投评估、公开仓库、投稿台账与投稿锁，未投稿，未推飞书。
