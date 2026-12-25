# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v2_安全与环境学报.md from v1, addressing gate B P0 (2) and P1 (7)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ST3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
V1 = ST3 / "Manuscript_zh_v1_安全与环境学报.md"
V2 = ST3 / "Manuscript_zh_v2_安全与环境学报.md"

t = V1.read_text(encoding="utf-8")
orig_lines = t.splitlines()

REPL = []
REPL.append(("> 中文投稿稿 v1（《安全与环境学报》）", "> 中文投稿稿 v2（《安全与环境学报》）"))

# --- P0-1 + P0-2 + P1-4: Chinese abstract ---
REPL.append((
    "【目的】描述欧洲职业事故接触方式材料因子构成与严重度梯度。【方法】基于欧盟统计局ESAW表hsw_ph3_09，以21类材料因子合计为分母，主样本完整度不低于0.90且无旗标，致死事故另要求总数不低于20起，比较2014与2024年构成及同国同年致死减非致死配对差。【结果】2024年非致死主样本13国前列为地面层构筑物28.00%、物料碎片与粉尘17.80%、地上层构筑物8.42%与非动力手工具6.55%，致死主样本10国前列为陆地车辆23.08%、地面层构筑物15.25%与物料碎片与粉尘9.37%。配对差中陆地车辆15.98个百分点（8对全正，q=0.0363）、地面层构筑物−12.17与便携或移动机器设备4.29，2014至2024年变化无类别通过BH校正。【结论】严重度梯度两年稳定，陆地车辆与移动机器设备在致死端更高，建筑构筑物与物料粉尘在非致死端更高。",
    "【目的】描述欧洲职业事故接触方式材料因子构成与严重度梯度。【方法】基于Eurostat表hsw_ph3_09，以21类合计为分母，完整度不低于0.90且无旗标，FAT总数不低于20起，比较2014与2024年构成及同国同年致死减非致死配对差。【结果】2024年非致死主样本13国前列为地面层构筑物28.00%、物料碎片与粉尘17.80%、地上层构筑物8.42%、输送运输与存储系统8.38%与非动力手工具6.55%，致死主样本10国前列为陆地车辆23.08%、地面层构筑物15.25%与物料碎片与粉尘9.37%。配对差中陆地车辆15.98个百分点（8对全正，q=0.0363）、地面层构筑物−12.17与便携或移动机器设备4.29，2014至2024年变化无类别通过BH校正。【结论】主样本完整分解国家间两个横断面严重度梯度方向一致，国家集合不完全相同，陆地车辆与移动机器设备在致死端更高，建筑构筑物与物料粉尘在非致死端更高，不作趋势推断。"
))

# --- P0-2 + P1-4: English abstract Conclusions ---
REPL.append((
    "**Conclusions:** Composition and severity gradient were stable across the two years, with higher fatal shares for land vehicles and mobile machinery and higher non-fatal shares for buildings and debris. Reporting should state the denominator, completeness rule and zero-reporting countries.",
    "**Conclusions:** In main-sample countries with complete decomposition, the severity gradient was directionally consistent between the 2014 and 2024 cross-sections, with higher fatal shares for land vehicles and mobile machinery and higher non-fatal shares for buildings and debris. Country sets differed and no category passed the Benjamini-Hochberg threshold for the 2014–2024 paired change; no trend is inferred and results are not extrapolated to Europe as a whole. Reporting should state the denominator, completeness rule and zero-reporting countries."
))

# --- 2.1: trim long English table title; add denominator rationale (P1-3) ---
REPL.append((
    "分析使用Eurostat表hsw_ph3_09（Accidents at work by sex, age, severity, NACE Rev. 2 activity and material agent of contact mode injury，DOI：10.2908/HSW_PH3_09，元数据更新日期2026-10-21）[3]，记录规则遵循ESAW汇总方法学[2]。",
    "分析使用Eurostat表hsw_ph3_09（DOI：10.2908/HSW_PH3_09，元数据更新日期2026-10-21）[3]，记录规则遵循ESAW汇总方法学[2]。"
))
REPL.append((
    "式中N_m为第m类事故数。完整度C＝sum21/TOTAL，未分类残差为TOTAL减sum21。该表没有NSP或UNK类别，未分类部分体现为完整度缺口。敏感性分母采用官方TOTAL。",
    "式中N_m为第m类事故数。完整度C＝sum21/TOTAL，未分类残差为TOTAL减sum21，该表无NSP或UNK类别，缺口体现为未分类。主口径用sum21反映21类内部相对构成，官方TOTAL含未分类残差，仅作敏感性对照。"
))

# --- intro paragraphs ---
REPL.append((
    "职业伤害构成工作相关疾病与死亡负担的重要部分。全球估计显示，2019年工作相关原因导致约290万例死亡，其中职业伤害约32万例[1]。欧洲在《欧洲工作事故统计》（ESAW）框架下按协调变量记录职业事故[2]，Eurostat表hsw_ph3_09按严重度与接触方式材料因子发布年度事故计数[3]。材料因子是接触方式对应的物质媒介，其构成可刻画记录事故在物理对象上的分布。",
    "工作相关原因2019年导致约290万例死亡，其中职业伤害约32万例[1]。欧洲在《欧洲工作事故统计》（ESAW）框架下按协调变量记录职业事故[2]，Eurostat表hsw_ph3_09按严重度与接触方式材料因子发布年度事故计数[3]。材料因子为接触方式对应的物质媒介，其构成刻画记录事故的物理对象分布。"
))
REPL.append((
    "国际上关于事故材料媒介与情境的研究多为单国、单行业或单一事故类型。2008年，Jacinto与Guedes Soares将新引入的ESAW变量用于葡萄牙矿业与采石业2001至2003年事故分析，区分了致死与非致死事故的典型成因链与接触和偏差变量的统计依赖[4]。2019年，Lombardi等以建筑业触电致死事故为例，用描述矩阵与聚类建立风险剖面[5]。2015年，Molinero-Ruiz等系统评估ESAW变量编码的可靠性与有效性，为识别测量误差建立了分析框架[6]。2021年，Rey-Merchán等系统分析西班牙2009至2019年290,583起高处坠落事故的严重度相关变量[7]。2023年，Fuentes-Bargues等描述西班牙2009至2021年致死职业事故并构建预测模型[8]。2023年，Heimonen等分析芬兰2010至2017年32,898例头部工伤的行业情境[9]。2023年，Herrera-Pérez等分析西班牙建筑业2012至2021年1,314起起重机事故的关键因素[10]。2026年，Pylaeva与Podshivalova报告俄罗斯一工业城市165例严重与致死事故的致因媒介[11]。这些研究提供情境线索，尚未在协调口径下比较21类材料因子的跨国构成与同国同年严重度差异。",
    "相关研究多为单国、单行业或单一事故类型。Jacinto与Guedes Soares将ESAW变量用于葡萄牙矿业与采石业，区分致死与非致死事故成因链[4]；Lombardi等以建筑业触电致死事故为例建立风险剖面[5]；Molinero-Ruiz等评估ESAW变量编码的可靠性与有效性[6]。此后，Rey-Merchán等分析西班牙高处坠落事故的严重度相关变量[7]，Fuentes-Bargues等描述西班牙致死职业事故[8]，Heimonen等分析芬兰头部工伤的行业情境[9]，Herrera-Pérez等分析西班牙建筑业起重机事故的关键因素[10]，Pylaeva与Podshovalova报告俄罗斯一工业城市致死事故的致因媒介[11]。这些研究尚未在协调口径下比较21类材料因子的跨国构成与同国同年严重度差异。"
))
REPL.append((
    "2026年，李鑫等基于340份机械伤害事故报告构建贝叶斯网络模型，系统比较不同伤害类型的致因机制差异[13]。2026年，晋良海等基于381起起重伤害事故报告建立拓扑势分级模型，识别部件故障与违规指挥等直接诱因[14]。",
    "2026年，李鑫等基于340份机械伤害事故报告构建贝叶斯网络模型，比较不同伤害类型的致因机制差异[13]。2026年，晋良海等基于381起起重伤害事故报告建立拓扑势分级模型，识别部件故障与违规指挥等直接诱因[14]。"
))
REPL.append((
    "研究为描述性生态学分析，不估计发生率、个体风险或因果效应，报告遵循2007年von Elm等提出的STROBE声明[15]。",
    "研究为描述性生态学分析，不估计发生率、个体风险或因果效应，按STROBE声明报告[15]。"
))

# --- 2.2 trimming ---
REPL.append((
    "零值国指TOTAL有值而21个MAT类别全部为0，属于未上报该变量，不视为零份额。国年分解完整度不低于0.90且无状态旗标进入主样本，FAT主样本另要求TOTAL不低于20起。0.80、0.85与0.95作敏感性。同国同年配对国家要求该年两个严重度同时进入主样本。跨年配对国家要求2014与2024两年均进入同一严重度主样本。",
    "零值国指TOTAL有值而21个MAT类别全部为0，为未上报，不视为零份额。国年分解完整度不低于0.90且无状态旗标进入主样本，FAT主样本另要求TOTAL不低于20起。0.80、0.85与0.95作敏感性。同国同年配对要求该年两严重度同时入主样本，跨年配对要求2014与2024年均入同一严重度主样本。"
))

# --- P1-1 + P1-2: 2.3 ---
REPL.append((
    "同国同年配对差用双侧Wilcoxon符号秩检验（含结校正正态近似），并作符号检验与20,000次符号翻转置换检验，q值为21类内Benjamini-Hochberg校正。敏感性包括完整度门槛0.80至0.95、FAT计数门槛0至50起、TOTAL分母与EU27_2020汇总参照。",
    "同国同年配对差用双侧Wilcoxon符号秩检验（含结校正正态近似），并作精确符号检验与20,000次符号翻转置换检验，q值为21类内Benjamini-Hochberg校正。2024与2014年主配对仅8对与11对，小样本近似、精确符号与置换检验及全部21类见补充表S4。份额与配对差受合计100%及和为0约束，各类别不独立（20维单纯形），BH q仅作探索性参考，解释为相对份额再分配。敏感性含完整度0.80至0.95、FAT计数门槛0至50起、TOTAL分母与EU27_2020汇总参照。"
))

# --- P0-2 + P1-4: discussion opening ---
REPL.append((
    "本研究基于Eurostat ESAW表hsw_ph3_09，覆盖2014年31国与2024年30国，发现记录职业事故的21类接触方式材料因子构成与致死非致死严重度梯度在两年间稳定。同国同年配对差中陆地车辆在致死端份额更高，地面层构筑物与表面、物料碎片与粉尘、手工具与固定机器设备在非致死端份额更高，方向在2014与2024年一致，在全部valid配对与不设FAT计数门槛的11对中同样一致。",
    "本研究基于Eurostat ESAW表hsw_ph3_09的2014与2024年数据，描述21类材料因子构成与严重度梯度在两横断面间的方向一致性。同国同年配对差中，陆地车辆在致死端份额更高，地面层构筑物与表面、物料碎片与粉尘、手工具与固定机器设备在非致死端份额更高，方向在2014与2024年一致，并在全部valid配对与11对不设门槛样本中一致。两期主样本国家集合不完全相同，跨年变化无类别通过BH校正，不作趋势推断，结果限于完整分解国家，不外推到欧洲整体。"
))

# --- P1-5 + compress discussion para 2 ---
REPL.append((
    "构成方面，非致死事故以地面层构筑物与表面、物料碎片粉尘、地上层构筑物、输送存储系统与非动力手工具为主，对应同一平面跌倒、被物体击中与挤压等接触方式，与2024年李显等报告的物体打击、机械伤害与高处坠落常致人员伤害一致[12]。2026年李鑫等指出机械伤害的致因机制随伤害类型差异明显[13]，本文数据不含伤害类型，不能分离机制。2026年晋良海等报告起重伤害事故中部件故障与违规指挥为直接诱因[14]，对应本文便携或移动机器设备与物料类类别。",
    "构成方面，非致死事故以地面层构筑物与表面、物料碎片粉尘、地上层构筑物、输送存储系统与非动力手工具为主，可能与跌倒、被物体击中或挤压等情境相关，属解释性推断；该表仅编码接触方式材料因子，不含接触方式或伤害类型。李显等报告的物体打击、机械伤害与高处坠落[12]提供情境参照；李鑫等指出机械伤害致因随伤害类型差异明显[13]，本文数据不能分离机制；晋良海等报告起重伤害中部件故障与违规指挥为直接诱因[14]，与本文便携设备及物料类方向相近。"
))

# --- compress severity gradient literature paragraph ---
REPL.append((
    "严重度梯度方面，陆地车辆在致死端份额最高且配对差最大，2024年FAT中位23.08%、配对差15.98个百分点，2014年为26.25%与21.63个百分点。2023年Fuentes-Bargues等报告西班牙运输子行业与致死事故高度相关[8]，2023年Herrera-Pérez等报告起重机作为材料因子的关键联系[10]，2023年Heimonen等报告芬兰头部工伤中手工具与机器操作风险比升高[9]。2008年Jacinto与Guedes Soares在葡萄牙矿业与采石业中区分致死与非致死事故的典型成因链[4]，2015年Molinero-Ruiz等指出ESAW编码质量直接影响比较[6]，2021年Rey-Merchán等报告西班牙高处坠落事故的严重度相关变量[7]，2026年Pylaeva与Podshivalova报告小样本地市严重与致死事故的致因媒介[11]。本文把这些单国证据扩展到21类材料因子的统一口径与同国同年配对差。",
    "严重度梯度方面，陆地车辆在致死端份额最高且配对差最大，2024年FAT中位23.08%、配对差15.98个百分点，2014年为26.25%与21.63个百分点。Fuentes-Bargues等报告西班牙运输子行业与致死事故高度相关[8]，Herrera-Pérez等报告起重机与材料因子的关键联系[10]，Heimonen等报告芬兰头部工伤中手工具与机器操作风险比升高[9]。Jacinto与Guedes Soares[4]、Molinero-Ruiz等[6]、Rey-Merchán等[7]与Pylaeva和Podshivalova[11]的单国证据为情境解释提供参照，本文将其扩展到21类材料因子的统一口径与同国同年配对差。"
))

# --- P1-7: China practice concrete examples; compress first part ---
REPL.append((
    "报告完整性是结果解释的一部分。hsw_ph3_09没有NSP或UNK类别，21类合计与官方TOTAL的差值为未分类残差。2024年有8至9个国家TOTAL有值而21类全为0，德国D_GE4达761,309例，说明这些国家未上报该变量而不是没有事故。瑞士、法国、意大利与葡萄牙的部分上报使2024年D_GE4完整度分别只有36.95%、4.69%、78.05%与63.59%。EU27官方汇总完整度仅35.19%至56.15%，按残缺部分计算的前四类排序与主样本不同，不能当作欧盟整体构成。主样本用0.90门槛与零值国排除，并在补充表S3并列敏感性结果。国内事故统计多按事故类型或伤害类型组织[12-14]，可迁移的统计实践是说明分母、区分未上报与真实零、设置同国同年对照并报告完整度与断点旗标。",
    "报告完整性决定结果解释。hsw_ph3_09无NSP或UNK类别，未分类残差为TOTAL减sum21。2024年有8至9国TOTAL有值而21类全为0，德国D_GE4达761,309例，为未上报而非无事故。瑞士、法国、意大利与葡萄牙的部分上报使2024年D_GE4完整度仅36.95%、4.69%、78.05%与63.59%。EU27汇总完整度仅35.19%至56.15%，按残缺部分计算的前四类排序与主样本不同，不能当作欧盟整体构成。主样本采用0.90门槛与零值国排除，敏感性见补充表S3。国内事故统计多按事故类型或伤害类型组织[12-14]，可迁移实践包括说明分母、区分未上报与真实零、设置同国同年对照、报告完整度与断点旗标。例如编制构成表时，表注同时给出分母定义与有效报告单位数，未上报单列而不并入零值；同地区比较不同严重度或年度时，先核对上报单位集合一致，再作同单位配对并附完整性指标。"
))

# --- P0-2: time comparison short sentence ---
REPL.append((
    "全部valid国家中物料碎片与粉尘变化−2.18通过q小于0.05，该口径包含低完整度国家，不作为主要时间结论。",
    "全部valid国家中物料碎片与粉尘变化−2.18通过q小于0.05，该口径包含低完整度国家，不作为主要时间结论。两期仅作方向比较，不表示稳定不变。"
))

# --- P1-1 + P1-2 + P1-4: limitations ---
REPL.append((
    "本研究存在局限。作为公开汇总统计的生态学分析，结果不能估计个体风险、暴露或因果效应，也不能把份额解释为发生率。2024年主样本仅D_GE4 13国、FAT 10国与配对8对，小样本下bootstrap区间与秩检验不精确。FAT主样本10国总数25至402起，单类计数小，零份额不能当作零风险。数据不含行业、年龄与性别分层，主样本不含德国、法国、意大利、荷兰、瑞典、丹麦与挪威的完整分解，不能外推到欧盟整体。未来可按行业或伤害类型分层[13]。",
    "本研究存在局限。作为汇总统计的生态学分析，结果不能估计个体风险或因果效应，份额不能解释为发生率。2024年主样本仅D_GE4 13国、FAT 10国与配对8对，bootstrap区间与秩检验近似不精确，补充表S4并列精确符号与置换检验。份额与配对差受21类单纯形约束，各类别检验不独立，BH q只作探索性参考。FAT主样本10国总数25至402起，单类计数小，零份额不能当作零风险。数据不含行业、年龄与性别分层，主样本不含德国、法国、意大利、荷兰、瑞典、丹麦与挪威的完整分解，不能外推到欧洲整体。未来可按行业或伤害类型分层[13]。"
))

# --- P0-2 + P1-4: conclusion ---
REPL.append((
    "基于Eurostat ESAW表hsw_ph3_09，2014年31国与2024年30国记录的职业事故在21类接触方式材料因子上呈现稳定构成与严重度梯度。2024年非致死主样本13国前列为地面层构筑物与表面28.00%、物料碎片与粉尘17.80%、地上层构筑物8.42%、输送运输与存储系统8.38%与非动力手工具6.55%，致死主样本10国前列为陆地车辆23.08%、地面层构筑物15.25%与物料碎片与粉尘9.37%。同国同年配对差中陆地车辆与便携或移动机器设备在致死端份额更高，地面层构筑物、物料碎片粉尘与手工具在非致死端份额更高，方向在2014与2024年一致，2014至2024年同国变化无类别通过BH校正。报告材料因子构成应说明分母、完整度门槛与零值国处理。",
    "基于Eurostat ESAW表hsw_ph3_09，2014与2024年31国与30国记录的职业事故在21类接触方式材料因子上呈现构成与严重度梯度。主样本完整分解国家中，2024年非致死13国前列为地面层构筑物与表面28.00%、物料碎片与粉尘17.80%、地上层构筑物8.42%、输送运输与存储系统8.38%与非动力手工具6.55%，致死10国前列为陆地车辆23.08%、地面层构筑物15.25%与物料碎片与粉尘9.37%。配对差中陆地车辆与便携或移动机器设备致死端份额更高，地面层构筑物、物料碎片粉尘与手工具非致死端份额更高，方向在2014与2024年一致，同国跨年变化无类别通过BH校正。两期国家集合不完全相同，不作趋势推断，结果不外推到欧洲整体。报告材料因子构成应说明分母、完整度门槛与零值国处理。"
))

# --- P1-6: repository link ---
REPL.append((
    "分析脚本、衍生数据与结果文件随稿件在公开仓库发布。",
    "分析脚本、衍生数据与结果文件见公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode 。"
))

# --- P1-1: Table 3 note ---
REPL.append((
    "95%区间为2,000次国家重采样（种子20261226），p为双侧Wilcoxon检验，q为21类内BH校正。2014年其余类别见补充表S4。",
    "95%区间为2,000次国家重采样（种子20261226），p为双侧Wilcoxon检验，q为21类内BH校正。主配对全部21类及精确符号检验与置换检验见补充表S4。"
))

# --- 3.4 sensitivity wording short trim ---
REPL.append((
    "以官方TOTAL为分母时2024年主样本D_GE4与FAT完整度中位分别为95.61%与98.99%，前五类份额差异均小于0.6个百分点，前五类名单不变。",
    "官方TOTAL分母下2024年主样本D_GE4与FAT完整度中位分别为95.61%与98.99%，前五类份额差异均小于0.6个百分点且名单不变。"
))
REPL.append((
    "按完整度不低于0.90与FAT不低于20起筛选的年度国家数D_GE4为16至13国，FAT为13至9国，中间年份部分国家带b旗标，年份间差异不作趋势解释。",
    "按完整度不低于0.90与FAT不低于20起筛选的年度国家数D_GE4为16至13国，FAT为13至9国，中间年份部分国家带b标，年份间差异不作趋势解释。"
))

# --- final polish: typo fix and word-limit trims applied on v2 ---
EXTRA = [
    ("Pylaeva与Podshovalova报告俄罗斯", "Pylaeva与Podshivalova报告俄罗斯"),
    ("threshold for the 2014–2024 paired change; no trend is inferred and results are not extrapolated to Europe as a whole.", "threshold for the paired change; no trend is inferred and results are not extrapolated to Europe."),
    ("数据于2026-12-26从Eurostat API获取", "2026-12-26从Eurostat API获取"),
    ("贡献国家数n汇总", "贡献国数n汇总"),
    ("贡献国数n汇总，四分位数按inclusive方法计算", "贡献国数n汇总，四分位数按inclusive法计算"),
    ("（含结校正正态近似）", "（含结校正近似）"),
    ("小样本近似、精确符号与置换检验", "精确符号与置换检验"),
    ("同国同年配对差中，陆地车辆在致死端份额更高", "配对差中陆地车辆致死端份额更高"),
    ("手工具与固定机器设备在非致死端份额更高", "手工具与固定机器设备非致死端份额更高"),
    ("的部分上报使2024年D_GE4完整度", "部分上报使2024年D_GE4完整度"),
    ("表注同时给出分母定义", "表注给出分母定义"),
    ("按残缺部分计算的前四类", "按残缺部分算的前四类"),
    ("份额不能解释为发生率", "份额不等同发生率"),
    ("与挪威的完整分解，不能外推到欧洲整体", "与挪威，不能外推到欧洲整体"),
    ("记录的职业事故在21类接触方式材料因子上呈现构成与严重度梯度", "记录的21类接触方式材料因子呈现构成与严重度梯度"),
    ("[12]提供情境参照；", "[12]可作参照；"),
    ("起重伤害中部件故障与违规指挥", "起重伤害部件故障与违规指挥"),
    ("。2026-12-26从Eurostat API获取", "。数据于2026-12-26从Eurostat API获取"),
    ("两横断面间", "两个横断面间"),
    ("解释为相对份额再分配", "解释为份额再分配"),
    ("按残缺部分算的前四类", "按残缺部分算前四类"),
    ("仅作敏感性对照。", "仅作敏感性对照，2024年主样本完整度中位95.61%与98.99%见3.4。"),
    ("先核对上报单位集合一致，再作同单位配对并附完整性指标", "先核对报告单位集合，再作同单位配对并附完整性指标"),
    ("本研究存在局限。", "本研究有局限。"),
    ("报告材料因子构成应说明分母", "报告构成应说明分母"),
    ("该表仅编码接触方式材料因子", "该表仅编码材料因子"),
    ("本文将其扩展到21类材料因子的统一口径与同国同年配对差。", "本文将其扩展到统一口径与同国同年配对差。"),
    ("仅作敏感性对照，2024年主样本完整度中位95.61%与98.99%见3.4。", "仅作敏感性对照（2024年主样本完整度中位95.61%与98.99%，见3.4）。"),
    ("按残缺部分算前四类排序与主样本不同", "其前四类排序与主样本不同"),
    ("[4]；Lombardi", "[4]。Lombardi"),
    ("[5]；Molinero-Ruiz", "[5]。Molinero-Ruiz"),
    ("属解释性推断；该表", "属解释性推断。该表"),
    ("可作参照；李鑫", "可作参照。李鑫"),
    ("不能分离机制；晋良海", "不能分离机制。晋良海"),
    ("未上报单列而不并入零值；同地区", "未上报单列而不并入零值。同地区"),
]

v2 = t
for old, new in REPL:
    c = v2.count(old)
    if c != 1:
        print("REPL FAIL count=", c, "old[:60]=", old[:60])
        sys.exit(1)
    v2 = v2.replace(old, new)
for old, new in EXTRA:
    c = v2.count(old)
    if c != 1:
        print("EXTRA FAIL count=", c, "old[:60]=", old[:60])
        sys.exit(1)
    v2 = v2.replace(old, new)


def wl(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s)) + len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", s))


lines = v2.splitlines()
ab = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", v2, re.S).group(1)
en = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", v2, re.S).group(1)
print("lines", len(lines), "orig_lines", len(orig_lines))
print("bytes", len(v2.encode("utf-8")), "chars", len(v2), "nonws", len(re.sub(r"\s", "", v2)))
print("wordlike", wl(v2), "han", len(re.findall(r"[\u4e00-\u9fff]", v2)), "tokens", len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", v2)))
print("zh_abstract wordlike", wl(ab), "han", len(re.findall(r"[\u4e00-\u9fff]", ab)))
print("en_abstract words", len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en))))
for i, (a, b) in enumerate(zip(orig_lines, lines), 1):
    d = wl(b) - wl(a)
    if d:
        print(" delta", i, f"{wl(a)}->{wl(b)} ({d:+d})")

if "--write" in sys.argv:
    V2.write_text(v2, encoding="utf-8", newline="\n")
    raw = V2.read_bytes()
    info = {
        "source": str(V1), "source_sha256": hashlib.sha256(V1.read_bytes()).hexdigest(),
        "output": str(V2), "output_sha256": hashlib.sha256(raw).hexdigest(),
        "lines": len(lines), "chars": len(v2), "nonws": len(re.sub(r"\s", "", v2)),
        "wordlike": wl(v2), "zh_abstract_wordlike": wl(ab),
        "en_abstract_words": len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en))),
        "replacements": len(REPL),
    }
    (SRC / "build_manuscript_zh_v2_check.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print("WROTE", V2, info["output_sha256"])
