# 门 B 对抗自审记录（round-013 候选 2 · Eurostat ESAW 接触方式材料因子 hsw_ph3_09 · 英文投稿稿 v3 复评 · 拟投 IAOEH）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v3_IAOEH.md`（218 行，40,150 字符，33,825 非空白字符，40,334 字节，SHA-256 e474738d8a2953a3d5c62225aafe1e31182f53bb4bffd03ddc4925764d3f0f9e），拟投 International Archives of Occupational and Environmental Health（IAOEH，Springer，Original Article）。
- 依据：`00_运行手册.md` 第六节与 `质量标准.md` 第八节与第九节。英文 v2 首评记录见 `对抗自审_en_v2_IAOEH.md`，前序中文 v1 与 v2 门 B 记录见 `对抗自审_zh_v1.md` 与 `对抗自审_zh_v2.md`。
- 审稿轮次：英文投稿稿 v3 复评。四家不同厂商独立作答，分别是 DeepSeek deepseek-v4-pro（对抗角色）、Kimi-K2.6（Moonshot，独立第三家）、智谱 GLM-4-flash（复核角色）与 ByteDance Seed-OSS-36B-Instruct（新厂商独立复核，未参与英文 v2 原审）。满足不少于 3 家不同厂商与至少 1 家未参与原审的复评门槛。

## 一、审稿厂商与调用记录

1. 对抗角色 DeepSeek deepseek-v4-pro（DeepSeek API）：提示词 `gateB_en_v3_prompt_deepseek.txt`（54,321 字节，SHA-256 bc4b0c6b…），prompt_tokens 14,795，completion_tokens 15,081（reasoning 13,429），max_tokens 16,000，temperature 0.2，elapsed 164.1 秒，finish stop。原始回复 `gateB_en_v3_deepseek_raw.json`，文本 `gateB_en_v3_deepseek_text.txt`（6,995 字符，SHA-256 14b49ba8…）。Verdict = Minor revision，No P0。
2. 独立第三家 Kimi-K2.6（SiliconFlow，Moonshot）：提示词 `gateB_en_v3_prompt_kimi.txt`（54,341 字节，SHA-256 aa6bba15…），prompt_tokens 14,741，completion_tokens 14,103（reasoning 12,543），max_tokens 16,000，temperature 0.2，elapsed 560.0 秒，finish stop。原始回复 `gateB_en_v3_kimi_raw.json`，文本 `gateB_en_v3_kimi_text.txt`（6,568 字符，SHA-256 80ceb6c0…）。Verdict = Accept，No P0。
3. 复核角色 智谱 GLM-4-flash（智谱 API）：提示词 `gateB_en_v3_prompt_zhipu.txt`（54,615 字节，SHA-256 519d0e52…），prompt_tokens 14,917，completion_tokens 1,182，max_tokens 6,000，temperature 0.2，elapsed 21.7 秒，finish stop。原始回复 `gateB_en_v3_zhipu_raw.json`，文本 `gateB_en_v3_zhipu_text.txt`（4,998 字符，SHA-256 764f4e34…）。Verdict = Accept，No P0。
4. 新厂商独立复核 ByteDance Seed-OSS-36B-Instruct（SiliconFlow，字节跳动，未参与英文 v2 原审）：提示词 `gateB_en_v3_prompt_seed.txt`（54,371 字节，SHA-256 829593b5…），prompt_tokens 16,848，completion_tokens 3,299（reasoning 2,096），max_tokens 16,000，temperature 0.2，elapsed 79.8 秒，finish stop。原始回复 `gateB_en_v3_seed_raw.json`，文本 `gateB_en_v3_seed_text.txt`（4,442 字符，SHA-256 b89d6c10…）。Verdict = Minor revision，No P0。

- 构建脚本 `_src/round013_material_agent/en_v1/build_gateB_en_v3_prompt.py`，调用脚本 `_src/round013_material_agent/en_v1/run_gateB_en_v3_all.py` 与 `_src/round013_material_agent/stage3/run_gateB_zh_v1_vendor.py`，元数据 `gateB_en_v3_meta.json`。
- 四家提示词均含英文 v3 全文、研究摘要、IAOEH Aims & Scope 与 Original Article 要求、v3 相对 v2 的 15 行变更清单（L1、L3、L13、L15、L17、L19、L47、L65、L71、L79、L93、L97、133、L154、L201）、前序 P1/P2 与裁决，并要求逐条核对、不得预设修订已生效。

## 二、前序问题逐条核对（四家汇总）

1. P1-1 统计检验表述与表 3 注：4/4 RESOLVED。四家均引 L201 表 3 注已写 two-sided Wilcoxon signed-rank test (tie-corrected normal approximation)，L71 已补精确符号检验 p = 0.0078 与置换检验 p = 0.0075（S4E）。
2. P1-2 题目、摘要与结论收窄：4/4 RESOLVED。四家均引 L3 题名、L13 摘要 Purpose 与 L97 结论首句的 reporting-complete European countries 限定。
3. P1-3 摘要补 MAT_0600：4/4 RESOLVED。四家均确认 L17 已含 −6.04 for non-powered hand tools (0 of 8 positive)。
4. P1-4 exploratory q 与全名：4/4 RESOLVED。四家均确认 L17/L19 已含 exploratory q = 0.0363 与 portable or mobile machines and equipment。
5. P1-5 地区集中与记录体系：3/4 RESOLVED，DeepSeek 判 PARTIAL。L93 已补八国名单与记录编码体系相似句，但八国含 ES 西班牙，属南欧，concentrated in Central and Eastern Europe 措辞不精确。
6. P1-6 零上报国处理：4/4 RESOLVED。四家均引 L47 零上报国因 sum21 为 0 未过有效性规则并被排除于全部份额的句子。
7. P1-7 文献 [13] 标记：4/4 RESOLVED。四家均引 L133 已补 Advance online publication。
8. P1-8 STROBE 6b 维持 N/A：4/4 确认合理（非匹配设计）。
9. P1-9 与 all-valid 基准并排：4/4 RESOLVED。四家均引 L79 的 28.00% 对 26.44% 与 17.80% 对 17.00%。
10. P2-10 3.2 节重复短语：4/4 RESOLVED。四家均确认 L65 已重写。
11. P2-11 表 1 注：4/4 RESOLVED。四家均引 L154 的 among valid country-years (zero-reporting countries excluded)。
12. P2-12 精确/置换检验 p 只在附表：并入 P1-1，4/4 RESOLVED。
13. P2-13 公开仓库同步：稿件 Data availability 声明链接在场且一致，仓库本体不在审稿可查范围，待同步与匿名回读。
14. P2-14 摘要移动机械全名：4/4 RESOLVED（并入 P1-4）。
15. P2-15/P2-16 国家名单与更详细局限：4/4 确认 S1C 有名单，局限讨论已并入 P1-5。

## 三、新发现问题与逐条裁决

### P0（必须改完方可提交）
- 无。四家独立作答均为 No P0，前序 P1 除第 5 条措辞外全部 RESOLVED，无新增 P0。

### P2（可选改进，逐条裁决）
1. L93 八对国 concentrated in Central and Eastern Europe 含西班牙不精确（DeepSeek P2）。裁决：采信。出 v4 改为 seven of the eight (all except Spain) are in Central and Eastern Europe 或 predominantly Central and Eastern Europe (seven of eight, Spain included)。只改措辞，不改国家名单与数字。
2. 摘要 Results 末句 In 2014, 11 pairs were directionally consistent, and no category passed the Benjamini-Hochberg threshold for change 中的 change 易被误读为 2014 年严重度配对检验（DeepSeek P2 与 Kimi P2 均提）。裁决：采信。出 v4 改为 no category passed the Benjamini-Hochberg threshold for 2014-2024 change，并把摘要词数控制在 300 以内（现 296 词，改后 297 词）。
3. 讨论排除大国名单未显式写非穷尽（DeepSeek P2）。裁决：采信。出 v4 在 L93 名单前补 several large countries, including，其余不动。
4. 0.90 完整度门槛依据（Kimi P2）。裁决：采信，但只写可由阶段 2 分析计划核实的表述。v4 在 Methods 2.2 补一句 The 0.90 threshold was set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses，不编造预注册或文献依据。
5. 与未过滤 Eurostat 全表并排对照（Kimi P2）。裁决：部分采信。v3 的 3.4 已补主样本与 all-valid 基准对照，S3 已有完整度门槛与 EU27 对照，全 21 类并排表不追加进主文，仅列为后续可选补充。
6. Seed 的三项 P1（小样本、生态谬误、单纯形约束）不成立为新增问题。L93 已写 bootstrap intervals and rank-test approximations are imprecise、constrained to the 21-category simplex 与 BH q values serve only as exploratory reference、cannot estimate individual risk or causal effects，Methods 2.3 已有同一约束说明。Seed 称摘要 299/300 与自动计数 296 不符，四家与作者脚本计数均在 300 以内，不采纳该数字，不据此改动摘要。
7. 智谱 GLM 的问题清单中 P1 七条实为一致性确认（词数、符号、MAT_0600、题目收窄、文献编号、三条 IAOEH 自引、STROBE），不构成问题。其 P2 三项（更详细局限、扩敏感性、政策启示）与现有 L93 与 S3 重叠，且本稿定位描述性生态学分析，不追加政策性引申。

### 分歧裁决
1. Verdict：DeepSeek Minor revision、Kimi Accept、GLM Accept、Seed Minor revision。综合取保守结论 Minor revision，4/4 No P0，P0 清零成立。残留意见集中在 3 处措辞与 1 项门槛依据，均不涉及数字、表图与统计结论。
2. P1-5 分歧：3 家 RESOLVED，DeepSeek PARTIAL，按保守原则采信 PARTIAL，v4 修正措辞。
3. Seed 的三项 P1 与摘要词数判断不采纳，理由见第三节第 6 条。

## 四、四问回答摘要

1. 贡献一句话：DeepSeek 与 Kimi 均判在 reporting-complete 国家的 21 类材料因子份额与同国同年致死减非致死配对差，属有边界限定的描述性贡献（8 至 11 对），不支持欧洲整体推断。GLM 与 Seed 判贡献在于材料因子类别的跨国比较与严重度梯度，有完整度门槛与配对分析支撑。
2. 相对最笨合理基准的增量：四家均认为略强于 Eurostat 原始表与 Statistics Explained，因为含统一完整度门槛、零上报国排除、同国同年配对与敏感性分析，但属透明度与描述性汇总，非新推断基准，缺全 21 类原始表并排对照。Kimi 建议加门槛依据与配对集中讨论，DeepSeek 建议全类别对照表。
3. 结论是否超出证据：Kimi、GLM、Seed 判未超出。DeepSeek 判总体克制，唯一不精确处是八对国全称集中中东欧（含 ES）。四家均确认 no trend inferred、not extrapolated to Europe 与 descriptive 定位。
4. IAOEH 是否送审或接收：四家均判符合 IAOEH 范围并可能送审，审稿人可能要求修正地理措辞、说明门槛依据、补全量基准对照、核对仓库与 2026 新文献。

## 五、结论与下一步

- 门 B 英文 v3 复评结论：4 家不同厂商（DeepSeek、Moonshot Kimi、智谱 GLM、字节跳动 Seed，其中 Seed 未参与英文 v2 原审）独立作答，4/4 明示 No P0，P0 清零。综合判决 Minor revision，残留 3 处措辞级 P2 与 1 项门槛依据并入 v4 修订。
- 下一步：出 `Manuscript_en_v4_IAOEH.md`，仅改 L17、L93 与 Methods 2.2 三处（摘要 change 限定、八对国措辞、排除名单非穷尽、0.90 门槛依据句），摘要词数保持 ≤300，同步 STROBE v4、数字对账复跑与确定性门禁，随后公开仓库同步英文版并匿名回读、门 A 逐页目检、门 C 机械检查与 IAOEH 投稿排版。
- 本次未改英文 v3 稿件、中文稿件与排版件、中英文图件、英文补充材料、STROBE 清单、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、改投评估、公开仓库、投稿台账与投稿锁，未投稿，未推飞书。
