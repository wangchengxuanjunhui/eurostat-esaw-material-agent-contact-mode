> 中文投稿稿 v3（《安全与环境学报》）

# 欧洲职业事故接触方式材料因子构成与严重度梯度

**作者：** 王呈瑄

**单位：** 中国矿业大学 安全工程学院，江苏 徐州 221116

**通信作者：** 王呈瑄，E-mail：16263597@cumt.edu.cn，ORCID：0009-0002-9609-2968，电话：15905213607

**作者简介：** 王呈瑄，男，江苏徐州人，研究方向为职业安全统计，E-mail：16263597@cumt.edu.cn

**中图分类号：** X928　　**文献标志码：** A

## 摘要

【目的】描述欧洲职业事故接触方式材料因子构成与严重度梯度。【方法】基于Eurostat表hsw_ph3_09，以21类合计为分母，完整度不低于0.90且无旗标，FAT总数不低于20起，比较2014与2024年构成及同国同年致死减非致死配对差。【结果】2024年非致死主样本13国前列为地面层构筑物28.00%、物料碎片与粉尘17.80%、地上层构筑物8.42%、输送运输与存储系统8.38%与非动力手工具6.55%，致死主样本10国前列为陆地车辆23.08%、地面层构筑物15.25%与物料碎片与粉尘9.37%。配对差中陆地车辆15.98个百分点（8对全正，q=0.0363）、地面层构筑物−12.17与便携或移动机器设备4.29，2014至2024年变化无类别通过BH校正。【结论】主样本完整分解国家间两个横断面21类中19类方向一致，国家集合不完全相同，陆地车辆与移动机器设备在致死端更高，建筑构筑物与物料粉尘在非致死端更高，不作趋势推断。

**关键词：** 安全工程，职业事故，接触方式，材料因子，严重度，欧洲工作事故统计

## Abstract

**Purpose:** The material agent of the contact mode describes the physical object involved in an occupational accident, and cross-country evidence on its composition across severity levels is limited. This study describes the composition of recorded occupational accidents across 21 material-agent categories and the fatal-to-non-fatal severity gradient in European countries in 2014 and 2024. **Methods:** Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) was analysed. Category shares used the sum of the 21 categories as denominator. Country-years with a completeness of at least 0.90 and no status flag entered the main sample, and fatal accidents additionally required at least 20 cases. Within country and year, fatal minus non-fatal shares with four or more days of absence (D_GE4) were tested with a country bootstrap of 2,000 resamples, Wilcoxon signed-rank tests and Benjamini-Hochberg correction across categories. **Results:** In 2024 the non-fatal main sample included 13 countries and the fatal main sample 10 countries. The highest non-fatal median shares were buildings and surfaces at ground level (28.00%), materials and debris (17.80%), buildings and surfaces above ground level (8.42%), conveying, transport and storage systems (8.38%) and non-powered hand tools (6.55%). The highest fatal median shares were land vehicles (23.08%), buildings and surfaces at ground level (15.25%) and materials and debris (9.37%). In the eight paired countries in 2024, the median difference was +15.98 percentage points for land vehicles (8 of 8 positive, q = 0.0363), −12.17 for ground-level buildings and surfaces (q = 0.0450), −8.32 for materials and debris (q = 0.0363) and +4.29 for mobile machines (q = 0.0363). Directions were consistent in the 11 paired countries in 2014. No category passed the Benjamini-Hochberg threshold for the 2014–2024 paired change. **Conclusions:** In main-sample countries with complete decomposition, the severity gradient was directionally consistent for 19 of the 21 categories between the 2014 and 2024 cross-sections, with higher fatal shares for land vehicles and mobile machinery and higher non-fatal shares for buildings and debris. Country sets differed and no category passed the Benjamini-Hochberg threshold for the paired change; no trend is inferred and results are not extrapolated to Europe. Reporting should state the denominator, completeness rule and zero-reporting countries.

**Keywords:** Safety engineering; Occupational accidents; Contact mode; Material agent; Severity; Eurostat ESAW

## 1 引言

工作相关原因2019年导致约290万例死亡，其中职业伤害约32万例[1]。欧洲在《欧洲工作事故统计》（ESAW）框架下按协调变量记录职业事故[2]，Eurostat表hsw_ph3_09按严重度与接触方式材料因子发布年度事故计数[3]。材料因子为接触方式对应的物质媒介，其构成刻画记录事故的物理对象分布。

相关研究多为单国、单行业或单一事故类型。Jacinto与Guedes Soares将ESAW变量用于葡萄牙矿业与采石业，区分致死与非致死事故成因链[4]。Lombardi等以建筑业触电致死事故为例建立风险剖面[5]。Molinero-Ruiz等评估ESAW变量编码的可靠性与有效性[6]。此后，Rey-Merchán等分析西班牙高处坠落事故的严重度相关变量[7]，Fuentes-Bargues等描述西班牙致死职业事故[8]，Heimonen等分析芬兰头部工伤的行业情境[9]，Herrera-Pérez等分析西班牙建筑业起重机事故的关键因素[10]，Pylaeva与Podshivalova报告俄罗斯一工业城市致死事故的致因媒介[11]。这些研究尚未在协调口径下比较21类材料因子的跨国构成与同国同年严重度差异。

国内事故统计与分析多按事故类型、伤害类型或作业环节组织。2024年，李显等引入频数统计与相关性检验分析1,353份船舶修造事故报告，发现物体打击、机械伤害与高处坠落常发生人员伤害[12]。2026年，李鑫等基于340份机械伤害事故报告构建贝叶斯网络模型，比较不同伤害类型的致因机制差异[13]。2026年，晋良海等基于381起起重伤害事故报告建立拓扑势分级模型，识别部件故障与违规指挥等直接诱因[14]。这些研究与ESAW材料因子维度并不对应。

综上，现有文献缺少以hsw_ph3_09为基础的21类材料因子跨国构成比较与同国同年严重度配对差。本文使用该表描述2014年31国与2024年30国记录的致死与非致死职业事故材料因子构成，估计同国同年配对差，并作完整度门槛、FAT计数门槛、分母口径与汇总参照敏感性分析。相较Eurostat原表与欧盟汇总数据，本文增加统一完整度门槛、零值国排除、同国同年配对差与断点旗标处理。研究为描述性生态学分析，不估计发生率、个体风险或因果效应，按STROBE声明报告[15]。

## 2 数据与方法

### 2.1 数据来源与指标

分析使用Eurostat表hsw_ph3_09（DOI：10.2908/HSW_PH3_09，元数据更新日期2026-10-21）[3]，记录规则遵循ESAW汇总方法学[2]。数据于2026-12-26从Eurostat API获取，覆盖31国，年份为2014至2024共11年，主比较年为2014与2024。分析取活动TOTAL、性别T合计、年龄TOTAL与单位NR（计数）。严重度含D_GE4（非致死但引致4天及以上缺勤）与FAT（致死）。材料因子含TOTAL与21个MAT类别（MAT_0100至MAT_9900）。第m类份额按式(1)计算：

$$
\text{Share}_{m}=\frac{N_{m}}{\sum_{k=1}^{21}N_{k}}\times 100\%
$$

式中N_m为第m类事故数。完整度C＝sum21/TOTAL，未分类残差为TOTAL减sum21，该表无NSP或UNK类别，缺口体现为未分类。主口径用sum21反映21类内部相对构成，官方TOTAL含未分类残差，仅作敏感性对照（2024年主样本完整度中位95.61%与98.99%，见3.4）。

### 2.2 样本构建与定义

国年有效指TOTAL大于0、sum21大于0且21个MAT单元格均有数值。零值国指TOTAL有值而21个MAT类别全部为0，为未上报，不视为零份额。国年分解完整度不低于0.90且无状态旗标进入主样本，FAT主样本另要求TOTAL不低于20起。0.80、0.85与0.95作敏感性。同国同年配对要求该年两严重度同时入主样本，跨年配对要求2014与2024年均入同一严重度主样本。2014年31国与2024年30国两严重度均无状态旗标，中间年份存在b旗标，2020年29国断点，不作趋势锚点。

### 2.3 统计分析与报告

份额与配对差以国家间中位数、四分位数（Q1与Q3）与贡献国数n汇总，四分位数按inclusive法计算。95%置信区间用国家有放回重采样bootstrap（2,000次，种子20261226）。同国同年配对差用双侧Wilcoxon符号秩检验（含结校正近似），并作精确符号检验与20,000次符号翻转置换检验，q值为21类内Benjamini-Hochberg校正。2024与2014年主配对仅8对与11对，全部21类见补充表S4。份额与配对差受合计100%及和为0约束，各类别不独立（20维单纯形），BH q仅作探索性参考，解释为份额再分配。敏感性含完整度0.80至0.95、FAT计数门槛0至50起、TOTAL分母与EU27_2020汇总参照。缺失值未插补，分析在Python 3.14（NumPy、pandas、SciPy）完成，分析计划未公开注册。

### 2.4 偏倚与缺失

潜在偏倚包括各国记录与编码差异、零值上报与部分上报造成的完整度缺口、FAT小计数、断序列旗标与生态学混杂。2024年主样本不含DE、FR、IT、NL、SE、DK、NO等国家或完整分解。2024年D_GE4完整度最低为法国4.69%、瑞士36.95%、意大利78.05%与立陶宛80.40%，零值国德国D_GE4仍达761,309例。源表含性别、年龄与行业分层，本文仅取TOTAL汇总。

## 3 结果

### 3.1 样本与报告完整性

表1汇总样本流与报告完整度，各国完整度分布见图1。2014年31国中D_GE4与FAT均valid 23国、零值国8国（BE、DE、IS、MT、NL、NO、SE与UK），完整度中位分别为93.20%与92.68%。完整度门槛0.80、0.85、0.90与0.95下D_GE4入选18、17、16与8国，FAT入选16、16、15与9国，主样本D_GE4为16国、FAT为13国。2024年30国（英国缺失）中D_GE4 valid 22国、零值国8国（BE、DE、DK、IS、MT、NL、NO与SE），FAT valid 21国、零值国9国（再加IE），完整度中位分别为93.53%与94.55%。门槛0.80、0.85、0.90与0.95下D_GE4入选18、15、13与8国，FAT入选14、13、13与10国，其中FAT总数不低于20起的为11、10、10与8国，主样本D_GE4为13国、FAT为10国。2024年FAT主样本10国总数25至402起，中位91.5起。中间年份b旗标共1,562格，2020年29国断点，主比较年无旗标。

### 3.2 2014年与2024年构成

表2与图2给出主样本21类材料因子的跨国中位份额。2024年D_GE4主样本13国中，地面层构筑物与表面28.00%（IQR 21.16%至28.89%）、物料碎片与粉尘17.80%（15.89%至20.66%）、地上层构筑物与表面8.42%（7.64%至8.70%）、输送运输与存储系统8.38%（6.84%至9.26%）与非动力手工具6.55%（4.60%至7.90%）居前，前五合计69.15%。2024年FAT主样本10国中，陆地车辆23.08%（IQR 18.68%至25.70%）、地面层构筑物与表面15.25%（13.30%至26.70%）、物料碎片与粉尘9.37%（6.61%至12.90%）、生物体与人6.30%（4.13%至6.70%）与输送运输与存储系统5.64%（1.28%至6.14%）居前，前五合计59.64%。中位为0的类别为手持机械工具、未指明动力源手工具、安全装置与防护装备、办公与个人装备、大宗废弃物与其他材料因子，其中未指明动力源手工具在10国全部为0。

2014年D_GE4主样本16国前列为地面层构筑物与表面23.90%、物料碎片与粉尘20.80%、地上层构筑物与表面7.38%、输送运输与存储系统7.27%与固定机器设备7.07%，前五合计66.42%。2014年FAT主样本13国前列为陆地车辆26.25%、地面层构筑物与表面12.50%、物料碎片与粉尘8.00%、生物体与人7.69%与便携或移动机器设备6.18%，前五合计60.62%。全部valid国家对照方向一致：2024年D_GE4前列为地面层构筑物26.44%、物料碎片与粉尘17.00%与输送运输与存储系统8.41%，2024年FAT前列为陆地车辆23.08%、地面层构筑物16.00%与物料碎片与粉尘8.74%。

### 3.3 同国同年严重度配对差

表3与图3给出同国同年FAT减D_GE4的配对差。2024年主配对样本8对（AT、BG、CZ、ES、HU、LV、PL与RO）中，陆地车辆中位差15.98个百分点（IQR 14.06至20.04，95%区间12.06至23.78，8对全正，Wilcoxon p=0.0143，BH q=0.0363），便携或移动机器设备4.29（区间0.90至7.11，8对全正）、物理现象与自然要素2.53、化学与生物物质2.11与其他运输工具1.88（q均为0.0363）为正。负值前列为地面层构筑物与表面−12.17（1正7负，q=0.0450）、物料碎片与粉尘−8.32（0正8负，q=0.0363）、非动力手工具−6.04（0正8负）、输送运输与存储系统−3.88（0正8负）与固定机器设备−3.72（1正7负，q均为0.0363）。2014年主配对样本11对方向相同，陆地车辆21.63（11对全正，p=0.0039，q=0.0202）、地面层构筑物与表面−11.62（q=0.0388）、物料碎片与粉尘−12.07（q=0.0202）、非动力手工具−5.94（q=0.0202）与便携或移动机器设备5.04（q=0.0305）。两年中位差符号相同的有19类，陆地车辆、便携或移动机器设备、物理现象与自然要素、化学与生物物质、其他运输工具与电机与能量传输存储系统6类均为正，地面层构筑物、物料碎片粉尘、手工具与固定机器等13类均为负，地下层构筑物与生物体与人异号。

全部valid配对方向一致：2024年21对陆地车辆16.97（20对为正）、物料碎片与粉尘−9.80（3对为正）、地面层构筑物−9.27（4对为正）与非动力手工具−6.09（0对为正），2014年23对依次为21.63、−12.07、−9.23与−5.94。不设FAT计数门槛时2024年11对陆地车辆16.97（11对全正，q=0.0119）、地面层构筑物−11.20、物料碎片与粉尘−9.34与非动力手工具−6.48，方向与主样本一致。

### 3.4 同国配对变化与敏感性

2014至2024年同国配对变化为次要探索性结局。D_GE4主样本13对中，地面层构筑物与表面变化中位+2.44个百分点（12升1降，p=0.0052，q=0.1088）、物料碎片与粉尘−2.17（2升11降）、固定机器设备−0.71（2升11降）与输送运输与存储系统+0.66（9升4降，q均为0.2805），无类别通过BH q小于0.05。FAT主样本9对无类别显著，绝对值最大的陆地车辆为−5.77（1升7降，q=0.9679）。全部valid国家中D_GE4的物料碎片与粉尘变化为−2.18（q=0.0384），该口径包含低完整度国家，只作对照。

敏感性结果见补充表S3。2024年完整度门槛0.80至0.95与全部valid下D_GE4地面层构筑物中位份额为26.44%至28.33%，FAT陆地车辆恒为23.08%。FAT计数门槛0、10、20、30与50起下国家数13、12、10、9与9，配对数11、10、8、7与7，配对陆地车辆中位差16.97、17.71、15.98、15.00与15.00。官方TOTAL分母下2024年主样本D_GE4与FAT完整度中位分别为95.61%与98.99%，前五类份额差异均小于0.6个百分点且名单不变。EU27_2020官方汇总完整度2014年D_GE4为35.19%与FAT为56.15%，2024年为37.25%与52.27%，只作残缺参照。按完整度不低于0.90与FAT不低于20起筛选的年度国家数D_GE4为16至13国，FAT为13至9国，中间年份部分国家带b标，年份间差异不作趋势解释。

## 4 讨论

基于Eurostat ESAW表hsw_ph3_09的2014与2024年数据，描述21类材料因子构成与严重度梯度在两个横断面间的方向异同。配对差中陆地车辆致死端份额更高，地面层构筑物与表面、物料碎片与粉尘、手工具与固定机器设备非致死端份额更高，方向在2014与2024年一致，并在全部valid配对与11对不设门槛样本中一致。两期主样本国家集合不完全相同，跨年变化无类别通过BH校正，不作趋势推断，结果限于完整分解国家，不外推到欧洲整体。

构成方面，非致死事故以地面层构筑物与表面、物料碎片粉尘、地上层构筑物、输送存储系统与非动力手工具为主，可能与跌倒、被物体击中或挤压等情境相关，属解释性推断。该表仅编码材料因子，不含接触方式或伤害类型。李显等报告的物体打击、机械伤害与高处坠落[12]可作参照。李鑫等指出机械伤害致因随伤害类型差异明显[13]，本文数据不能分离机制。晋良海等报告起重伤害部件故障与违规指挥为直接诱因[14]，与本文便携设备及物料类方向相近。

严重度梯度方面，陆地车辆在致死端份额最高且配对差最大，2024年FAT中位23.08%、配对差15.98个百分点，2014年为26.25%与21.63个百分点。Fuentes-Bargues等报告西班牙运输子行业与致死事故高度相关[8]，Herrera-Pérez等报告起重机与材料因子的关键联系[10]，Heimonen等报告芬兰头部工伤中手工具与机器操作风险比升高[9]。Jacinto与Guedes Soares[4]、Molinero-Ruiz等[6]、Rey-Merchán等[7]与Pylaeva和Podshivalova[11]的单国证据为情境解释提供参照，本文提供跨国同国同年配对比较。

报告完整性决定结果解释。hsw_ph3_09无NSP或UNK类别，未分类残差为TOTAL减sum21。2024年有8至9国TOTAL有值而21类全为0，德国D_GE4达761,309例，为未上报而非无事故。瑞士、法国、意大利与葡萄牙部分上报使2024年D_GE4完整度仅36.95%、4.69%、78.05%与63.59%。EU27汇总完整度仅35.19%至56.15%，其前四类排序与主样本不同，不能当作欧盟整体构成。主样本采用0.90门槛与零值国排除，敏感性见补充表S3。国内事故统计多按事故类型或伤害类型组织[12-14]，可迁移实践包括说明分母、区分未上报与真实零、设置同国同年对照、报告完整度与断点旗标。例如构成表表注给出分母定义与有效报告单位数，未上报单列而不并入零值。同地区比较严重度或年度时，先核对报告单位集合，再作同单位配对并附完整性指标。

时间比较不支持趋势主张。2014与2024年为两个横断面，中间年份存在b旗标且2020年29国断点，2024年缺少英国。D_GE4主样本13对中两类点估计在未校正检验下p小于0.05，但BH q均大于0.05。全部valid国家中物料碎片与粉尘变化−2.18通过q小于0.05，该口径包含低完整度国家，不作为主要时间结论。两期仅作方向比较。

本研究有局限。作为汇总统计的生态学分析，结果不能估计个体风险或因果效应，份额不等同发生率。2024年主样本仅D_GE4 13国、FAT 10国与配对8对，bootstrap区间与秩检验近似不精确，补充表S4并列精确符号与置换检验。份额与配对差受21类单纯形约束，各类别检验不独立，BH q只作探索性参考。FAT主样本10国总数25至402起，单类计数小，零份额不能当作零风险。本文未纳入性别、年龄与行业分层，主样本不含德国、法国、意大利、荷兰、瑞典、丹麦与挪威，不能外推到欧洲整体。未来可按行业或伤害类型分层[13]。

## 5 结论

基于Eurostat ESAW表hsw_ph3_09，2014年31国与2024年30国记录的21类接触方式材料因子呈现构成与严重度梯度。主样本完整分解国家中，2024年非致死13国前列为地面层构筑物与表面28.00%、物料碎片与粉尘17.80%、地上层构筑物8.42%、输送运输与存储系统8.38%与非动力手工具6.55%，致死10国前列为陆地车辆23.08%、地面层构筑物15.25%与物料碎片与粉尘9.37%。配对差中陆地车辆与便携或移动机器设备致死端份额更高，地面层构筑物、物料碎片粉尘与手工具非致死端份额更高，所列类别方向在2014与2024年一致，同国跨年变化无类别通过BH校正。两期国家集合不完全相同，不作趋势推断，结果不外推到欧洲整体。报告构成应说明分母、完整度门槛与零值国处理。

## 声明

**伦理声明：** 不适用（公开汇总统计，无个体数据）。

**数据与代码可用性：** Eurostat ESAW表hsw_ph3_09（DOI：10.2908/HSW_PH3_09）公开获取。分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode 。

**利益冲突声明与基金项目：** 无。

**作者贡献：** 王呈瑄负责研究构思、数据分析、方法学、可视化与原稿撰写。

**AI使用声明：** 使用生成式人工智能工具辅助语言编辑与部分代码起草，全部估计经作者核对验证。

**报告规范：** 按STROBE横断面研究声明报告[15]，完整清单见补充材料。

## 参考文献

[1] TAKALA J, HÄMÄLÄINEN P, SAUNI R, et al. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019[J]. Scandinavian Journal of Work, Environment & Health, 2023, 50(2): 73-82. DOI:10.5271/sjweh.4132.

[2] EUROPEAN COMMISSION, EUROSTAT. European Statistics on Accidents at Work (ESAW): summary methodology[R]. Luxembourg: Publications Office of the European Union, 2013. DOI:10.2785/40882.

[3] EUROSTAT. Accidents at work by sex, age, severity, NACE Rev. 2 activity and material agent of contact mode injury (hsw_ph3_09)[DB/OL]. (2026)[2026-12-26]. https://doi.org/10.2908/HSW_PH3_09.

[4] JACINTO C, GUEDES SOARES C. The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry[J]. Journal of Safety Research, 2008, 39(6): 631-644. DOI:10.1016/j.jsr.2008.10.009.

[5] LOMBARDI M, FARGNOLI M, PARISE G. Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents′ databases: a case study in construction sites[J]. International Journal of Environmental Research and Public Health, 2019, 16(23): 4748. DOI:10.3390/ijerph16234748.

[6] MOLINERO-RUIZ E, PITARQUE S, FONDEVILA-MCDONALD Y, et al. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies[J]. Safety Science, 2015, 79: 72-79. DOI:10.1016/j.ssci.2015.05.005.

[7] REY-MERCHÁN M D C, GÓMEZ-DE-GABRIEL J M, LÓPEZ-ARQUILLOS A, et al. Analysis of falls from height variables in occupational accidents[J]. International Journal of Environmental Research and Public Health, 2021, 18(24): 13417. DOI:10.3390/ijerph182413417.

[8] FUENTES-BARGUES J L, SÁNCHEZ-LITE A, GONZÁLEZ-GAYA C, et al. Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain[J]. Heliyon, 2023, 9(11): e22219. DOI:10.1016/j.heliyon.2023.e22219.

[9] HEIMONEN A, NOUSIAINEN K, LASSILA H, et al. Work-related head injury and industry sectors in Finland: causes and circumstances[J]. International Archives of Occupational and Environmental Health, 2023, 96(4): 577-586. DOI:10.1007/s00420-022-01950-9.

[10] HERRERA-PÉREZ V, SALGUERO-CAPARRÓS F, PARDO-FERREIRA M D C, et al. Key factors in crane-related occupational accidents in the Spanish construction industry (2012–2021)[J]. International Journal of Environmental Research and Public Health, 2023, 20(22): 7080. DOI:10.3390/ijerph20227080.

[11] PYLAEVA I, PODSHIVALOVA M. Occupational accidents in an industrial city: are causative agents' employee- and employer-related[J]. Journal of Occupational Health and Epidemiology, 2026, 15(1): 56-66. DOI:10.66224/johe.15.1.56.

[12] 李显, 焦宇, 史旦达, 等. 基于频数统计和相关性检验的船舶修造事故特征分析[J]. 安全与环境学报, 2024, 24(10): 3959-3972. DOI:10.13637/j.issn.1009-6094.2024.0477.
LI Xian, JIAO Yu, SHI Danda, et al. Feature analysis of accidents in ship repair and building enterprises based on frequency statistics and correlation testing[J]. Journal of Safety and Environment, 2024, 24(10): 3959-3972. DOI:10.13637/j.issn.1009-6094.2024.0477.

[13] 李鑫, 王乐瑶, 未宗帅, 等. 数据驱动的机械伤害事故致因机理差异化研究[J]. 安全与环境学报, 2026, 26(6): 2380-2388. DOI:10.13637/j.issn.1009-6094.2025.1225.
LI X, WANG L Y, WEI Z S, et al. A data-driven differentiated analysis of mechanical injury causation[J]. Journal of Safety and Environment, 2026, 26(6): 2380-2388. DOI:10.13637/j.issn.1009-6094.2025.1225.

[14] 晋良海, 姚文杰, 丁康玲, 等. 起重伤害事故致因风险的拓扑势分级方法研究[J]. 安全与环境学报, 2026, 26(4): 1429-1438. DOI:10.13637/j.issn.1009-6094.2025.0831.
JIN L H, YAO W J, DING K L, et al. Investigating a topological potential grading method for assessing causative risks in lifting injury accidents[J]. Journal of Safety and Environment, 2026, 26(4): 1429-1438. DOI:10.13637/j.issn.1009-6094.2025.0831.

[15] VON ELM E, ALTMAN D G, EGGER M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. The Lancet, 2007, 370(9596): 1453-1457. DOI:10.1016/S0140-6736(07)61602-X.

## 表

### 表1 样本流与报告完整度（2014年与2024年）

| 项目 | 2014年 | 2024年 |
|---|---|---|
| 有TOTAL数据的国家数 | 31 | 30 |
| D_GE4零值国数 | 8 | 8 |
| D_GE4 valid国家数 | 23 | 22 |
| FAT valid国家数 | 23 | 21 |
| D_GE4完整度中位数（范围）/% | 93.20（4.38至99.59） | 93.53（4.69至100.00） |
| FAT完整度中位数（范围）/% | 92.68（3.74至100.00） | 94.55（3.13至100.00） |
| 门槛0.80/0.85/0.90/0.95的D_GE4国家数 | 18/17/16/8 | 18/15/13/8 |
| 门槛0.80/0.85/0.90/0.95的FAT国家数 | 16/16/15/9 | 14/13/13/10 |
| D_GE4主样本国家数 | 16 | 13 |
| FAT主样本国家数（总数不低于20起） | 13 | 10 |
| 同国同年主配对数 | 11 | 8 |

注：D_GE4为非致死4天及以上缺勤事故，FAT为致死事故。完整度＝21类材料因子合计除以官方TOTAL。零值国为TOTAL有值而21类全为0，不视为零份额。主样本与零值国名单见补充表S1。2014与2024年无状态旗标。

### 表2 2014年与2024年21类接触方式材料因子的跨国中位份额（主样本）

| 材料因子 | D_GE4 2014年（n=16） | D_GE4 2024年（n=13） | FAT 2014年（n=13） | FAT 2024年（n=10） |
|---|---|---|---|---|
| MAT_0100 地面层构筑物与表面 | 23.90（18.08至27.08） | 28.00（21.16至28.89） | 12.50（6.84至23.72） | 15.25（13.30至26.70） |
| MAT_0200 地上层构筑物与表面 | 7.38（5.97至8.58） | 8.42（7.64至8.70） | 5.41（1.28至9.38） | 4.77（1.76至9.55） |
| MAT_0300 地下层构筑物与表面 | 0.59（0.45至1.08） | 0.58（0.48至1.08） | 2.00（0.92至3.17） | 1.59（0.00至3.04） |
| MAT_0400 物料供应与分配系统 | 0.78（0.55至1.07） | 0.57（0.40至0.76） | 0.00（0.00至0.92） | 0.38（0.00至1.15） |
| MAT_0500 电机与能量传输存储系统 | 0.58（0.32至0.72） | 0.60（0.30至0.72） | 2.27（0.00至3.75） | 3.63（1.10至4.85） |
| MAT_0600 非动力手工具 | 6.84（5.06至7.37） | 6.55（4.60至7.90） | 0.00（0.00至0.39） | 0.25（0.00至1.14） |
| MAT_0700 手持机械工具 | 3.18（2.11至3.47） | 2.76（2.22至3.16） | 0.00（0.00至0.39） | 0.00（0.00至0.38） |
| MAT_0800 未指明动力源手工具 | 0.87（0.34至1.30） | 0.58（0.33至1.02） | 0.00（0.00至0.00） | 0.00（0.00至0.00） |
| MAT_0900 便携或移动机器设备 | 1.11（0.64至1.97） | 1.06（0.77至2.27） | 6.18（2.75至8.21） | 3.80（3.15至7.15） |
| MAT_1000 固定机器设备 | 7.07（3.70至8.30） | 6.00（4.19至7.27） | 3.17（1.92至4.00） | 3.20（1.72至5.10） |
| MAT_1100 输送运输与存储系统 | 7.27（5.89至8.51） | 8.38（6.84至9.26） | 3.85（3.09至5.56） | 5.64（1.28至6.14） |
| MAT_1200 陆地车辆 | 5.91（3.43至8.13） | 5.12（2.98至7.09） | 26.25（18.75至32.00） | 23.08（18.68至25.70） |
| MAT_1300 其他运输工具 | 0.48（0.34至0.76） | 0.47（0.31至0.54） | 2.32（1.59至3.85） | 1.64（0.88至3.01） |
| MAT_1400 物料、机器部件、碎片与粉尘 | 20.80（18.19至22.11） | 17.80（15.89至20.66） | 8.00（7.69至10.81） | 9.37（6.61至12.90） |
| MAT_1500 化学、爆炸与生物物质 | 1.75（1.32至2.12） | 1.77（1.46至1.95） | 4.76（0.92至7.69） | 3.46（2.07至5.88） |
| MAT_1600 安全装置与防护装备 | 0.20（0.13至0.28） | 0.23（0.12至0.31） | 0.00（0.00至0.00） | 0.00（0.00至0.00） |
| MAT_1700 办公、个人与运动装备 | 2.65（2.04至3.19） | 3.09（2.22至3.52） | 0.00（0.00至1.16） | 0.00（0.00至0.48） |
| MAT_1800 生物体与人 | 5.20（4.40至8.07） | 5.27（4.24至6.08） | 7.69（3.85至12.00） | 6.30（4.13至6.70） |
| MAT_1900 大宗废弃物 | 0.25（0.11至0.53） | 0.24（0.15至0.47） | 0.00（0.00至0.00） | 0.00（0.00至0.00） |
| MAT_2000 物理现象与自然要素 | 0.46（0.27至0.95） | 0.36（0.25至1.28） | 1.54（0.00至4.29） | 3.86（2.72至5.95） |
| MAT_9900 其他材料因子 | 0.97（0.06至2.86） | 0.46（0.04至1.39） | 0.00（0.00至2.63） | 0.00（0.00至0.00） |

注：表中数值为跨国家中位数（四分位距），单位为百分数。份额分母为21个材料因子类别的合计。n为进入主样本的国家数。D_GE4主样本要求完整度不低于0.90且无旗标，FAT主样本另要求TOTAL不低于20起。四分位数按inclusive方法计算。

### 表3 同国同年致死减非致死配对差（百分点，前12类）

| 材料因子 | 2024年中位差（IQR） | 正/负 | 2024年95%区间 | p | BH q | 2014年中位差 | 2014年正/负 | 2014年q |
|---|---|---|---|---|---|---|---|---|
| MAT_1200 陆地车辆 | 15.98（14.06至20.04） | 8/0 | 12.06至23.78 | 0.0143 | 0.0363 | 21.63 | 11/0 | 0.0202 |
| MAT_0100 地面层构筑物与表面 | −12.17（−15.54至−5.82） | 1/7 | −15.67至−0.89 | 0.0300 | 0.0450 | −11.62 | 3/8 | 0.0388 |
| MAT_1400 物料碎片与粉尘 | −8.32（−14.00至−6.99） | 0/8 | −14.93至−6.91 | 0.0143 | 0.0363 | −12.07 | 0/11 | 0.0202 |
| MAT_0600 非动力手工具 | −6.04（−7.43至−2.89） | 0/8 | −8.12至−2.29 | 0.0143 | 0.0363 | −5.94 | 0/11 | 0.0202 |
| MAT_0900 便携或移动机器设备 | 4.29（1.70至6.01） | 8/0 | 0.90至7.11 | 0.0143 | 0.0363 | 5.04 | 9/2 | 0.0305 |
| MAT_1100 输送运输与存储系统 | −3.88（−6.02至−2.80） | 0/8 | −8.43至−2.55 | 0.0143 | 0.0363 | −2.19 | 1/10 | 0.0388 |
| MAT_1000 固定机器设备 | −3.72（−5.00至−1.95） | 1/7 | −5.34至−1.04 | 0.0209 | 0.0363 | −3.58 | 2/9 | 0.0446 |
| MAT_2000 物理现象与自然要素 | 2.53（1.08至4.78） | 7/1 | 0.50至5.89 | 0.0209 | 0.0363 | 1.07 | 7/4 | 0.0957 |
| MAT_0700 手持机械工具 | −2.24（−2.37至−1.91） | 0/8 | −2.40至−1.82 | 0.0143 | 0.0363 | −2.42 | 1/10 | 0.0214 |
| MAT_1500 化学、爆炸与生物物质 | 2.11（1.35至4.39） | 7/1 | 1.06至5.60 | 0.0209 | 0.0363 | 3.04 | 7/4 | 0.0795 |
| MAT_1700 办公、个人与运动装备 | −2.09（−2.75至−1.53） | 0/8 | −3.23至−0.67 | 0.0143 | 0.0363 | −1.71 | 3/8 | 0.1313 |
| MAT_1300 其他运输工具 | 1.88（0.83至2.77） | 7/1 | 0.80至2.86 | 0.0209 | 0.0363 | 1.48 | 9/2 | 0.0388 |

注：配对差＝同国同年FAT份额减D_GE4份额，正值为致死端份额更高，按2024年绝对值排序取前12类。2024年主配对8对，2014年主配对11对，国家名单见补充表S1。95%区间为2,000次国家重采样（种子20261226），p为双侧Wilcoxon检验，q为21类内BH校正。主配对全部21类及精确符号检验与置换检验见补充表S4。

## 图注

**图1** 2014与2024年各国分解完整度（D_GE4与FAT），横线为0.90门槛，零值国以0标示。数据来源：Figure1_source.csv。

**Figure 1** Decomposition completeness by country, 2014 and 2024 (D_GE4 and FAT). Source data: Figure1_source.csv.

**图2** 2024年主样本21类材料因子中位份额，Panel A为D_GE4（n=13），Panel B为FAT（n=10）。数据来源：Figure2_source.csv。

**Figure 2** Median shares of 21 material-agent categories in the 2024 main samples (D_GE4, n=13; FAT, n=10). Source data: Figure2_source.csv.

**图3** 同国同年致死减非致死配对差，2024年主配对n=8与2014年主配对n=11，点和区间为中位差与bootstrap 95%区间。数据来源：Figure3_source.csv。

**Figure 3** Within-country-year paired difference between fatal and non-fatal shares (2024 n=8; 2014 n=11). Points and intervals are medians and bootstrap 95% intervals. Source data: Figure3_source.csv.

## 补充材料

- 补充表S1：各国完整度与阈值国家名单
- 补充表S2：年度描述序列与旗标
- 补充表S3：完整度门槛、FAT计数门槛、分母口径与EU27汇总敏感性
- 补充表S4：全部valid配对、符号检验与置换检验
- 补充图S1：完整度与FAT计数门槛敏感性
- 补充材料S5：STROBE报告清单
