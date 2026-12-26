# 本刊自引检索与核验 · 阶段3-Eurostat接触方式材料因子（改投 IAOEH）

> 日期：2026-12-27 ｜ 依据：全局规则 20（参考文献须含 2 至 3 条拟投期刊自身文章，≥2 且 ≤3）、`00_运行手册.md` 第六节、`改投备选评估_IAOEH_20261227.md` 第五节第 2 条与第六节第 1 条
> 目标刊：International Archives of Occupational and Environmental Health（IAOEH，Springer，ISSN 0340-0131 印刷版与 1432-1246 电子版。收录库：SCIE 非 ESCI-only。JCR 分区 Q2 待核。中科院分区：医学 3 区，公共卫生、环境卫生与职业卫生 3 区，非 Top，二手待官网复核。影响因子 2.7 待官网复核。版面费：订阅制不收 APC。来源：期刊登记表 2026-12-08 与改投备选评估 20261227，官网 2026-12-27 返回 503 未取到指南原文）
> 检索工具：PubMed E-utilities（`search_pubmed`）、Crossref REST API（journal ISSN 0340-0131，脚本 `_src/round013_material_agent/alt_journal/verify_iaoeh_selfcite_crossref.py`）、`paper_get` 与 `reference_verify`（2026-12-27 实跑）。OpenAlex API 与 paper_search 的 OpenAlex 源均返回 429 限流，已记录并改走 PubMed 与 Crossref。

## 一、检索过程

- PubMed 检索（2026-12-27）：检索式 `"Int Arch Occup Environ Health"[Journal] AND ("occupational injuries"[Title/Abstract] OR "occupational accidents"[Title/Abstract] OR "work-related injuries"[Title/Abstract] OR "occupational accident"[Title/Abstract] OR "work injuries"[Title/Abstract])`，限定 2021 年以来，返回 36 条，逐条阅读题名与摘要。
- Crossref 检索（2026-12-27）：按 ISSN 0340-0131 过滤 2021-01-01 以后 journal-article，检索词 occupational injuries severity，取前 20 条核对。
- 筛选条件：来源期刊为 International Archives of Occupational and Environmental Health，刊出年 2021 至 2026 年（近 5 年），主题与职业事故构成、接触方式或机制分类、严重度梯度、报告完整度或漏报直接相关，有经 Crossref 可解析的 DOI 与完整卷期页，可经 PubMed 与 Crossref 双重核实，与本文 21 类接触方式材料因子构成及同国同年致死非致死配对差有实质联系，本刊自引上限 3 条。
- 入选结果：选 3 条，分别为 Heimonen 等 2023（ESAW 变量、芬兰头部工伤、20 个 NACE 行业、手持工具与操作机器风险），Moon 2022（ILO 四套数据集、非致死职业伤害漏报份额估计、报告制度差异），Benkhalifa 2026（突尼斯 34,699 条补偿伤害索赔、分行业分机制伤害谱与复合风险评分、严重度负担）。
- 未入选的核对对象：Joghataei 等 2023 为伊朗职业事故 DALY 与时空趋势，属疾病负担测算而非材料因子或机制构成，列为候补。Soykan 2026（土耳其海产品业 2013 至 2023 伤害与致死指标）、Çabuk 2025（土耳其兽医行业 15 年事故与疾病）、Islam 2023（碎石行业横断面问卷）、Abegaz 2025（埃塞俄比亚建筑安全氛围问卷）均为单国单行业选题，与本文跨国构成与严重度配对差联系较弱。Nilsson 2025 为算法管理与事故的横断面研究，主题偏离。Moon 2022 之外以漏报为题的条目无。Heimonen 2023 已为中文 v3 参考文献 [9]，沿用并复核。

## 二、入选的 3 条本刊自引

### 2.1 Heimonen 等 2023

- 英文著录（待按 Springer 最终格式排版）：Heimonen A, Nousiainen K, Lassila H, Kaukiainen A. Work-related head injury and industry sectors in Finland: causes and circumstances. Int Arch Occup Environ Health. 2023;96(4):577–586. https://doi.org/10.1007/s00420-022-01950-9
- DOI：10.1007/s00420-022-01950-9
- PMID：36593301 ｜ PMCID：10079731
- Crossref 元数据（2026-12-27）：刊名 International Archives of Occupational and Environmental Health，卷 96，期 4，页 577-586，在线 2023-01-03，印刷 2023-05，作者 Aura Heimonen、Kari Nousiainen、Heikki Lassila、Ari Kaukiainen，类型 journal-article，出版方 Springer。
- 研究内容（按原文摘要）：芬兰 2010 至 2017 年 32,898 例职业头部伤害，用 ESAW 变量刻画事故与伤害特征，按 NACE 20 个行业分析致险因素、促成事件与伤害机制。最常见受累部位为眼（49.6%），建筑业职业头部伤害发生率最高（15.7/1000 保险年）。建筑业中手持工具作业风险比 2.23（95% CI 2.14 至 2.32），制造业中操作机器风险比 3.32（95% CI 3.01 至 3.66）与手持工具风险比 1.99（95% CI 1.91 至 2.07）预测头部伤害。卫生社工行业中暴力与威胁风险约为其他行业的九倍。
- 与本文的联系与引用用途：该文用 ESAW 变量在单国单伤类层面说明手持工具、机器操作与机器设备等材料因子相关的伤害路径及其行业差异，与本文 21 类接触方式材料因子的构成及严重度梯度直接呼应。该文为芬兰单国头部伤害数据，本文为 31 国协调口径的汇总比较。用于引言单国 ESAW 研究现状段与讨论中机器设备与手持工具类材料因子严重度差异解释边界段，只作路径背景，不作机制结论。

### 2.2 Moon 2022

- 英文著录（待按 Springer 最终格式排版）：Moon J. Missed reporting of nonfatal occupational injuries: estimation using the International Labor Organization datasets. Int Arch Occup Environ Health. 2022;95(6):1343–1356. https://doi.org/10.1007/s00420-022-01892-2
- DOI：10.1007/s00420-022-01892-2
- PMID：35680671
- Crossref 元数据（2026-12-27）：刊名 International Archives of Occupational and Environmental Health，卷 95，期 6，页 1343-1356，在线 2022-06-09，印刷 2022-08，作者 Jinyoung Moon，类型 journal-article，出版方 Springer。
- 研究内容（按原文摘要）：用四套国际劳工组织数据集（按性别与移民身份的致死与非致死职业伤害率、每万就业人员检查员数、每名检查员检查访问数）、27 项 ILO 公约批准状态（分 12 类）与世界银行 GDP 数据，通过多层泊松回归与新估计方法估计非致死职业伤害的漏报份额。发现的非致死伤害与估计总数之比为 0.13（95% CI 0.13 至 0.14）至 0.89（95% CI 0.84 至 0.95），漏报份额最低 11%、最高 87%，均值对应漏报约 48%。
- 与本文的联系与引用用途：该文说明非致死职业伤害的报告完整度在跨国之间差异很大且漏报严重，对应本文以完整度门槛（≥0.90）筛除未指明份额过高的国家年与按门槛做敏感性分析的依据，并为未知类别份额与零份额的解读边界提供文献支撑。引用不改变本文只描述已记录事故的定位。用于引言研究缺口段与讨论局限段。

### 2.3 Benkhalifa 2026

- 英文著录（待按 Springer 最终格式排版）：Benkhalifa A. Sector-specific occupational injury profiles in Tunisia: a national claims analysis with composite risk scoring. Int Arch Occup Environ Health. 2026;99(10). https://doi.org/10.1007/s00420-026-02256-w
- DOI：10.1007/s00420-026-02256-w
- PMID：43066772
- Crossref 元数据（2026-12-27）：刊名 International Archives of Occupational and Environmental Health，卷 99，期 10，页码未分配（在线先发），在线 2026-11-21，印刷 2026-12，作者 Abdelaziz Benkhalifa，类型 journal-article，出版方 Springer。
- 研究内容（按原文摘要）：突尼斯 2019 年 34,699 条补偿职业伤害索赔（CNAM），补充 2022 至 2023 年汇总指标，按六大行业计算伤害指数、复合风险评分（整合发生率、严重度与机制多样性）与六类伤害机制的调整患病比。建筑业伤害指数最高（53.0，95% CI 51.2 至 54.8），复合风险评分 0.82，制造业 0.67，矿业 0.53。2019 至 2023 年全国伤害率下降约 13.5%，但建筑业致死案例份额由 18% 升至 25%，呈严重度转移。分行业与机制交互显著，建筑业跌倒 PR 2.2、矿业困压 PR 3.8、制造业过度用力 PR 2.0、农业烧伤 PR 2.4。
- 与本文的联系与引用用途：该文为中东非地区单国分行业分机制的伤害谱与严重度负担分析，与本文以接触方式材料因子刻画 21 类构成与致死非致死严重度梯度属同一类机制分解思路。该文基于单国索赔数据且用综合征风险评分，本文用 ESAW 汇总统计的 31 国协调口径与同国同年配对差，两者互补。用于引言单国机制谱研究现状段与讨论中严重度负担不由发生率趋势反映、机制分解价值的段。

## 三、核验结果

- `reference_verify`（2026-12-27 实跑）：4 条候选（含候补 Joghataei 2023）全部返回 VERIFIED，0 条 CHECK，0 条 NOT FOUND。核验要素为存在该题名、第一作者与年份的记录，题名、期刊、年卷期页另经 Crossref 逐条读取核对。
- Crossref 元数据（2026-12-27 实跑，脚本 `_src/round013_material_agent/alt_journal/verify_iaoeh_selfcite_crossref.py`，结果 `iaoeh_selfcite_crossref_check.json` 与 `verify_iaoeh_selfcite_stdout.txt`）：4 条均返回 OK，期刊字段全部为 International Archives of Occupational and Environmental Health，出版社为 Springer。Heimonen 2023 为 96(4):577-586，Moon 2022 为 95(6):1343-1356，Benkhalifa 2026 为 99(10) 在线先发无页码，候补 Joghataei 2023 为 96(7):1061-1076。此前草稿中按记忆试填的卷期页（Heimonen 96(3):351-360、Moon 95(7):1511-1522、Joghataei 96(8):1101-1112）与 Crossref 不符，已以 Crossref 记录为准更正，未写入任何稿件。
- PubMed 元数据（2026-12-27 `search_pubmed` 与 `paper_get`）：Heimonen 2023 的 PMID 36593301、Moon 2022 的 PMID 35680671、Benkhalifa 2026 的 PMID 43066772、Joghataei 2023 的 PMID 37308756，题名、作者与期刊一致。
- 数量合规：最终英文稿的本刊自引为 3 条（Heimonen 2023、Moon 2022、Benkhalifa 2026），满足全局规则 20 的 2 至 3 条上限，3 条全部为 IAOEH 文章，出版年为 2022 至 2026 年（近 5 年内），不混入其他期刊凑数。中文 v3 的 3 条《安全与环境学报》文章按改投评估不再作本刊自引，英文稿中是否保留待写稿时定（计划替换）。
- 不改变正文原论证：3 条只用于英文稿引言的研究现状与缺口段、讨论的解释边界与局限段，不新增任何结果数字，不改写结论方向和强度。

## 四、稿件引用安排（英文 Original Article v1）

- 目标稿：下一稿 `Manuscript_en_v1_IAOEH.md`。引用格式按 Springer numeric（References 按正文首次出现顺序编号，Springer Basic 或 Vancouver 变体待官网指南复核）。
- 引言：现有单国 ESAW 研究段保留并引用 Heimonen 2023（芬兰头部工伤，ESAW 变量，手持工具与操作机器风险），另新增 Moon 2022（跨国非致死职业伤害漏报份额 11% 至 87%）说明报告完整度差异与本文完整度门槛及敏感性分析的依据，新增 Benkhalifa 2026（突尼斯单国分行业分机制伤害谱与严重度负担）说明机制分解研究的单国局限与跨国协调口径缺口。
- 讨论：在 2024 年构成段、严重度梯度段引用 Heimonen 2023 说明工具与机器类材料因子的路径背景，在完整度与未知份额段引用 Moon 2022 说明报告完整度异质性限制，在严重度负担段引用 Benkhalifa 2026 说明严重度转移与机制分解价值。
- 编号：原中文 v3 的 [12] 至 [14]（《安全与环境学报》3 条）在英文稿中移除，新文献按首次出现位置插入并重排编号，最终编号以英文 v1 全文为准。
- 数字与结论：英文 v1 的摘要、正文、表 1 至表 6 与讨论数值保持与 `阶段2-Eurostat接触方式材料因子/results_stage2.json` 一致，不因引用调整改变任何结果。
