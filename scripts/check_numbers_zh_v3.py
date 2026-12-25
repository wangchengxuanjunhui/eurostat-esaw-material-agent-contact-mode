# -*- coding: utf-8 -*-
"""数字对账与来源追踪校验：Manuscript_zh_v3_安全与环境学报.md 对 results_stage2.json 与 matagent_panel.csv。"""
import csv
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
S2 = BASE / "论文流水线" / "阶段2-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
MD = S3 / "Manuscript_zh_v3_安全与环境学报.md"
DATA = S2 / "results_stage2.json"
PANEL = S2 / "matagent_panel.csv"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        fails.append(f"{name}: {detail}")


raw = MD.read_bytes()
text = raw.decode("utf-8")
lines = text.splitlines()
data = json.loads(DATA.read_text(encoding="utf-8"))

with PANEL.open(encoding="utf-8-sig") as fh:
    rows = list(csv.DictReader(fh))
for r in rows:
    r["year"] = int(r["year"])
    for k in ["total", "sum21", "completeness", "valid", "zero_report"] + [c for c in r if c.startswith("MAT_")]:
        if k in r and r[k] != "":
            r[k] = float(r[k])

# ---------- 1. 稿件结构与规格 ----------
check("manuscript_lines_240", len(lines) == 240, len(lines))
check("manuscript_bytes_32965", len(raw) == 32965, len(raw))
check("manuscript_chars_20265", len(text) == 20265, len(text))
check("manuscript_nonws_18452", len(re.sub(r"\s", "", text)) == 18452, len(re.sub(r"\s", "", text)))
sha = hashlib.sha256(raw).hexdigest()
check("manuscript_sha", sha == "77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b", sha)
han = len(re.findall(r"[\u4e00-\u9fff]", text))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", text))
check("wordlike_le_8000", han + tokens <= 8000, f"{han}+{tokens}={han + tokens}")

m = re.search(r"^# (.+)$", text, re.M)
title = m.group(1) if m else ""
check("title_22_han", len(re.findall(r"[\u4e00-\u9fff]", title)) == 22, title)

m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", text, re.S)
ab = m.group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
check("zh_abstract_296", ab_han + ab_tok == 296, f"{ab_han}+{ab_tok}")
check("zh_abstract_han_264", ab_han == 264, ab_han)

m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", text, re.S)
en = m.group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en)))
check("en_abstract_351", en_words == 351, en_words)

kw_line = re.search(r"\*\*关键词：\*\* (.+)", text).group(1)
kw = [x.strip() for x in re.split(r"[，,]", kw_line) if x.strip()]
check("zh_keywords_6", len(kw) == 6, kw)
check("zh_keyword_first", kw[0] == "安全工程", kw[0])
en_kw = re.search(r"\*\*Keywords:\*\* (.+)", text).group(1)
check("en_keyword_first", en_kw.strip().startswith("Safety engineering"), en_kw[:40])

refs = re.findall(r"^\[(\d+)\] ", text, re.M)
check("refs_15_seq", refs == [str(i) for i in range(1, 16)], refs)
body = text.split("## 参考文献")[0]
cited = []
for mm in re.finditer(r"\[(\d+)(?:-(\d+))?\]", body):
    a = int(mm.group(1))
    b = int(mm.group(2)) if mm.group(2) else a
    cited += list(range(a, b + 1))
first = []
for c in cited:
    if c not in first:
        first.append(c)
check("citation_first_order", first == list(range(1, 16)), first)
compact = re.sub(r"\s", "", text)
for name in ["李显", "李鑫", "晋良海"]:
    check(f"selfcite_{name}", compact.count(name) == 3, compact.count(name))
refs_block = text.split("## 参考文献")[1]
check("selfcite_journal_3", refs_block.count("安全与环境学报") == 3, refs_block.count("安全与环境学报"))

# 标点与草稿残留
check("no_cn_quotes", "“" not in text and "”" not in text)
check("no_em_dash", "——" not in text and "—" not in text)
check("no_cn_semicolon", "；" not in text)
check("no_ellipsis", "……" not in text)
for marker in ["TODO", "待补", "待定", "TBD", "XXX", "草稿", "未完成"]:
    check(f"no_marker_{marker}", marker not in text, marker)

# 摘要数字全部在正文命中
ab_nums = [x for x in re.findall(r"-?\d+(?:\.\d+)?%?", ab) if len(x.replace("-", "").replace(".", "").replace("%", "")) >= 3]
body_only = text.replace(ab, "", 1)
missing = [x for x in dict.fromkeys(ab_nums) if x not in body_only]
check("abstract_numbers_in_body", not missing, missing)

# ---------- 2. 本轮修正 ----------
check("no_1516_left", "1,516" not in text)
check("L65_flag_1562", "中间年份b旗标共1,562格" in lines[64], lines[64][-40:])
flag_sum = sum(int(v["total"]) for v in data["flags"].values())
flag_breakdown = {k: int(v["total"]) for k, v in data["flags"].items() if int(v["total"]) > 0}
check("flag_total_1562", flag_sum == 1562, flag_sum)
check("flag_breakdown", flag_breakdown == {"2017": 132, "2019": 44, "2020": 1276, "2022": 44, "2023": 66}, flag_breakdown)
check("flag_2020_geos_29", int(data["flags"]["2020"]["n_geos"]) == 29, data["flags"]["2020"]["n_geos"])
check("no_sort_claim", "排序不变" not in text)
check("L83_top5_set_only", "前五类份额差异均小于0.6个百分点且名单不变" in lines[82], lines[82][-80:])

# ---------- 3. 表 1 与 3.1 节样本流 ----------
t1 = {}
for i in range(157, 168):
    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    t1[cells[0]] = cells[1:]
check("table1_rows_11", len(t1) == 11, len(t1))
flow = data["sample_flow"]


def pct(v):
    return round(v * 100, 2)


sf = flow
check("t1_total_present", t1["有TOTAL数据的国家数"] == [str(sf["2014"]["D_GE4"]["n_total_present"]), str(sf["2024"]["D_GE4"]["n_total_present"])], t1["有TOTAL数据的国家数"])
check("t1_zero", t1["D_GE4零值国数"] == [str(sf["2014"]["D_GE4"]["n_zero_zero_report"]), str(sf["2024"]["D_GE4"]["n_zero_zero_report"])], t1["D_GE4零值国数"])
check("t1_valid_dge4", t1["D_GE4 valid国家数"] == [str(sf["2014"]["D_GE4"]["n_valid"]), str(sf["2024"]["D_GE4"]["n_valid"])], t1["D_GE4 valid国家数"])
check("t1_valid_fat", t1["FAT valid国家数"] == [str(sf["2014"]["FAT"]["n_valid"]), str(sf["2024"]["FAT"]["n_valid"])], t1["FAT valid国家数"])
for col, y in [(0, "2014"), (1, "2024")]:
    d = sf[y]["D_GE4"]
    f = sf[y]["FAT"]
    check(f"t1_dge4_comp_{y}", t1["D_GE4完整度中位数（范围）/%"][col] == f"{pct(d['completeness_median']):.2f}（{pct(d['completeness_min']):.2f}至{pct(d['completeness_max']):.2f}）", t1["D_GE4完整度中位数（范围）/%"][col])
    check(f"t1_fat_comp_{y}", t1["FAT完整度中位数（范围）/%"][col] == f"{pct(f['completeness_median']):.2f}（{pct(f['completeness_min']):.2f}至{pct(f['completeness_max']):.2f}）", t1["FAT完整度中位数（范围）/%"][col])
    check(f"t1_dge4_thr_{y}", t1["门槛0.80/0.85/0.90/0.95的D_GE4国家数"][col] == "/".join(str(d["threshold_counts"][k]) for k in ["0.8", "0.85", "0.9", "0.95"]), t1["门槛0.80/0.85/0.90/0.95的D_GE4国家数"][col])
    check(f"t1_fat_thr_{y}", t1["门槛0.80/0.85/0.90/0.95的FAT国家数"][col] == "/".join(str(f["threshold_counts"][k]) for k in ["0.8", "0.85", "0.9", "0.95"]), t1["门槛0.80/0.85/0.90/0.95的FAT国家数"][col])
    check(f"t1_dge4_main_{y}", t1["D_GE4主样本国家数"][col] == str(d["n_main"]), t1["D_GE4主样本国家数"][col])
    check(f"t1_fat_main_{y}", t1["FAT主样本国家数（总数不低于20起）"][col] == str(f["n_main"]), t1["FAT主样本国家数（总数不低于20起）"][col])
    pp = data["paired_fat_minus_ge4"][y]["main"]["n_pairs"]
    check(f"t1_pairs_{y}", t1["同国同年主配对数"][col] == str(pp), t1["同国同年主配对数"][col])

# 表1脚注与零值国名单
note1 = lines[169]
check("t1_note_text", "完整度＝21类材料因子合计除以官方TOTAL" in note1 and "主样本与零值国名单见补充表S1" in note1)
check("zero_2014_list", "BE、DE、IS、MT、NL、NO、SE与UK" in lines[64], lines[64][:120])
check("zero_2024_dge4", "BE、DE、DK、IS、MT、NL、NO与SE" in lines[64])
check("zero_2024_fat_ie", "再加IE" in lines[64])
check("missing_uk_2024", "英国缺失" in lines[64] and sf["2024"]["D_GE4"]["missing_countries"] == ["UK"])

# 2024 FAT 主样本总数范围与中位（面板独立重算）
fat24 = sf["2024"]["FAT"]["main_countries"]
sub = [r for r in rows if r["year"] == 2024 and r["severity"] == "FAT" and r["geo"] in fat24]
tot24 = [r["total"] for r in sub]
check("fat24_main_n10", len(sub) == 10, len(sub))
check("fat24_total_min25", min(tot24) == 25, min(tot24))
check("fat24_total_max402", max(tot24) == 402, max(tot24))
check("fat24_total_median915", statistics.median(tot24) == 91.5, statistics.median(tot24))
check("text_fat24_total_range", "25至402起，中位91.5起" in lines[64])

# 2024 FAT 阈值下总数不低于20起的国家数
cnts = []
for th in ["0.8", "0.85", "0.9", "0.95"]:
    cs = sf["2024"]["FAT"]["threshold_countries"][th]
    s = [r for r in rows if r["year"] == 2024 and r["severity"] == "FAT" and r["geo"] in cs]
    cnts.append(sum(1 for r in s if r["total"] >= 20))
check("fat24_ge20_counts", cnts == [11, 10, 10, 8], cnts)
check("text_fat24_ge20", "其中FAT总数不低于20起的为11、10、10与8国" in lines[64])

# 2014 FAT 主样本 13 国与阈值下总数不低于20起（面板核对）
cnts14 = []
for th in ["0.8", "0.85", "0.9", "0.95"]:
    cs = sf["2014"]["FAT"]["threshold_countries"][th]
    s = [r for r in rows if r["year"] == 2014 and r["severity"] == "FAT" and r["geo"] in cs]
    cnts14.append(sum(1 for r in s if r["total"] >= 20))
check("fat14_main_ge20", sf["2014"]["FAT"]["n_main"] == cnts14[2] == 13, cnts14)

# 面板独立重算有效国家完整度中位、最小、最大与阈值国家数
for y in [2014, 2024]:
    for sev in ["D_GE4", "FAT"]:
        sub = [r for r in rows if r["year"] == y and r["severity"] == sev and r["valid"] == 1 and r["zero_report"] == 0]
        f = sf[str(y)][sev]
        check(f"panel_valid_{y}_{sev}", len(sub) == f["n_valid"], len(sub))
        check(f"panel_comp_med_{y}_{sev}", round(statistics.median([r["completeness"] for r in sub]) * 100, 2) == pct(f["completeness_median"]))
        check(f"panel_comp_min_{y}_{sev}", round(min(r["completeness"] for r in sub) * 100, 2) == pct(f["completeness_min"]))
        check(f"panel_comp_max_{y}_{sev}", round(max(r["completeness"] for r in sub) * 100, 2) == pct(f["completeness_max"]))
        th_counts = [sum(1 for r in sub if r["completeness"] >= t) for t in [0.8, 0.85, 0.9, 0.95]]
        check(f"panel_thr_{y}_{sev}", th_counts == [f["threshold_counts"][k] for k in ["0.8", "0.85", "0.9", "0.95"]], th_counts)

# 2.4 节与讨论中的完整度极值（面板独立重算）
for g, val in [("FR", 4.69), ("CH", 36.95), ("IT", 78.05), ("LT", 80.40), ("PT", 63.59)]:
    r = [x for x in rows if x["year"] == 2024 and x["geo"] == g and x["severity"] == "D_GE4"][0]
    check(f"panel_comp_2024_{g}", round(r["completeness"] * 100, 2) == val, round(r["completeness"] * 100, 2))
de = [x for x in rows if x["year"] == 2024 and x["geo"] == "DE" and x["severity"] == "D_GE4"][0]
check("panel_DE_total_761309", int(de["total"]) == 761309 and de["zero_report"] == 1, de["total"])
check("text_761309", "761,309" in lines[58] and "761,309" in lines[92])
for s in ["4.69%", "36.95%", "78.05%", "80.40%"]:
    check(f"text_lowcomp_{s}", s in lines[58], s)
for s in ["36.95%", "4.69%", "78.05%", "63.59%"]:
    check(f"text_disc_lowcomp_{s}", s in lines[92], s)

# ---------- 4. 表 2 与 3.2 节构成 ----------
def fmt2(v):
    return f"{v:.2f}"


def fmt_ci(q1, q3):
    return f"{fmt2(q1)}至{fmt2(q3)}"


def fmt_signed(v):
    return f"{v:.2f}".replace("-", "−")


def fmt_iqr_signed(q1, q3):
    return f"{fmt_signed(q1)}至{fmt_signed(q3)}"


names = {
    "MAT_0100": "地面层构筑物与表面", "MAT_0200": "地上层构筑物与表面", "MAT_0300": "地下层构筑物与表面",
    "MAT_0400": "物料供应与分配系统", "MAT_0500": "电机与能量传输存储系统", "MAT_0600": "非动力手工具",
    "MAT_0700": "手持机械工具", "MAT_0800": "未指明动力源手工具", "MAT_0900": "便携或移动机器设备",
    "MAT_1000": "固定机器设备", "MAT_1100": "输送运输与存储系统", "MAT_1200": "陆地车辆",
    "MAT_1300": "其他运输工具", "MAT_1400": "物料、机器部件、碎片与粉尘", "MAT_1500": "化学、爆炸与生物物质",
    "MAT_1600": "安全装置与防护装备", "MAT_1700": "办公、个人与运动装备", "MAT_1800": "生物体与人",
    "MAT_1900": "大宗废弃物", "MAT_2000": "物理现象与自然要素", "MAT_9900": "其他材料因子",
}
comp = data["composition"]
for i, mat in enumerate([f"MAT_{n:04d}" for n in [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000, 9900]]):
    cells = [c.strip() for c in lines[175 + i].strip().strip("|").split("|")]
    check(f"t2_row_{mat}", cells[0] == f"{mat} {names[mat]}", cells[0])
    for col, (y, sev) in enumerate([("2014", "D_GE4"), ("2024", "D_GE4"), ("2014", "FAT"), ("2024", "FAT")], start=1):
        c = comp[y][sev]["main"]["categories"][mat]
        exp = f"{fmt2(c['median_pp'])}（{fmt_ci(c['q1_pp'], c['q3_pp'])}）"
        check(f"t2_{mat}_{y}_{sev}", cells[col] == exp, f"{cells[col]} != {exp}")

# 3.2 节正文数字与合计
r24g = comp["2024"]["D_GE4"]["main"]["ranked"][:5]
r24f = comp["2024"]["FAT"]["main"]["ranked"][:5]
r14g = comp["2014"]["D_GE4"]["main"]["ranked"][:5]
r14f = comp["2014"]["FAT"]["main"]["ranked"][:5]
check("top5_sum_2024_dge4", round(sum(v for _, v in r24g), 2) == 69.15, round(sum(v for _, v in r24g), 2))
check("top5_sum_2024_fat", round(sum(v for _, v in r24f), 2) == 59.64, round(sum(v for _, v in r24f), 2))
check("top5_sum_2014_dge4", round(sum(v for _, v in r14g), 2) == 66.42, round(sum(v for _, v in r14g), 2))
check("top5_sum_2014_fat", round(sum(v for _, v in r14f), 2) == 60.62, round(sum(v for _, v in r14f), 2))
for tag in ["69.15%", "59.64%", "66.42%", "60.62%"]:
    check(f"text_sum_{tag}", tag in lines[68] or tag in lines[70], tag)
for tag in ["28.00%", "17.80%", "8.42%", "8.38%", "6.55%", "23.08%", "15.25%", "9.37%", "6.30%", "5.64%"]:
    check(f"text_2024_top_{tag}", tag in lines[68], tag)
for tag in ["23.90%", "20.80%", "7.38%", "7.27%", "7.07%", "26.25%", "12.50%", "8.00%", "7.69%", "6.18%"]:
    check(f"text_2014_top_{tag}", tag in lines[70], tag)
# 2024 主样本中位为 0 的六个类别
zero_meds = sorted(k for k, v in comp["2024"]["FAT"]["main"]["categories"].items() if round(v["median_pp"], 2) == 0)
check("zero_med_cats", zero_meds == ["MAT_0700", "MAT_0800", "MAT_1600", "MAT_1700", "MAT_1900", "MAT_9900"], zero_meds)
short_names = {
    "MAT_0700": "手持机械工具", "MAT_0800": "未指明动力源手工具", "MAT_1600": "安全装置与防护装备",
    "MAT_1700": "办公与个人装备", "MAT_1900": "大宗废弃物", "MAT_9900": "其他材料因子",
}
for k in zero_meds:
    check(f"text_zero_med_{k}", short_names[k] in lines[68], short_names[k])
check("mat0800_all_zero_10", int(comp["2024"]["FAT"]["main"]["categories"]["MAT_0800"]["n_zero"]) == 10 and float(comp["2024"]["FAT"]["main"]["categories"]["MAT_0800"]["median_pp"]) == 0.0)
check("text_mat0800_10countries", "未指明动力源手工具在10国全部为0" in lines[68])
av24g = comp["2024"]["D_GE4"]["all_valid"]["ranked"]
av24f = comp["2024"]["FAT"]["all_valid"]["ranked"]
check("allvalid_2024_dge4_top", [round(v, 2) for _, v in av24g[:3]] == [26.44, 17.00, 8.41], av24g[:3])
check("allvalid_2024_fat_top", [round(v, 2) for _, v in av24f[:3]] == [23.08, 16.00, 8.74], av24f[:3])
for tag in ["26.44%", "17.00%", "8.41%", "23.08%", "16.00%", "8.74%"]:
    check(f"text_allvalid_{tag}", tag in lines[70], tag)

# 面板独立重算：2024 与 2014 主样本 MAT_0100 中位
def panel_median_share(year, sev, geos, mat):
    sub = [r for r in rows if r["year"] == year and r["severity"] == sev and r["geo"] in geos]
    return statistics.median([r[mat] / r["sum21"] * 100 for r in sub])


for y, sev, mat, exp in [
    (2024, "D_GE4", "MAT_0100", 28.00), (2024, "D_GE4", "MAT_1400", 17.80),
    (2024, "D_GE4", "MAT_1200", 5.12), (2024, "FAT", "MAT_1200", 23.08),
    (2014, "D_GE4", "MAT_0100", 23.90), (2014, "FAT", "MAT_1200", 26.25),
]:
    med = round(panel_median_share(y, sev, sf[str(y)][sev]["main_countries"], mat), 2)
    check(f"panel_median_{y}_{sev}_{mat}", med == exp, med)

# ---------- 5. 表 3 与 3.3 节配对差 ----------
pair = data["paired_fat_minus_ge4"]
for i in range(12):
    cells = [c.strip() for c in lines[203 + i].strip().strip("|").split("|")]
    mat = cells[0].split()[0]
    c24 = pair["2024"]["main"]["categories"][mat]
    c14 = pair["2014"]["main"]["categories"][mat]
    t3_label_ok = cells[0] in (f"{mat} {names[mat]}", f"{mat} 物料碎片与粉尘") or cells[0] == f"{mat} {names[mat]}"
    check(f"t3_row_{mat}", t3_label_ok and cells[0].startswith(mat + " "), cells[0])
    check(f"t3_iqr_{mat}", cells[1] == f"{fmt_signed(c24['median_pp'])}（{fmt_iqr_signed(c24['q1_pp'], c24['q3_pp'])}）", cells[1])
    check(f"t3_posneg_{mat}", cells[2] == f"{c24['n_positive']}/{c24['n_negative']}", cells[2])
    check(f"t3_ci_{mat}", cells[3] == fmt_iqr_signed(c24["boot_ci_low_pp"], c24["boot_ci_high_pp"]), cells[3])
    check(f"t3_p_{mat}", cells[4] == f"{c24['wilcoxon_p']:.4f}", cells[4])
    check(f"t3_q_{mat}", cells[5] == f"{c24['bh_q_wilcoxon']:.4f}", cells[5])
    check(f"t3_2014_med_{mat}", cells[6] == fmt_signed(c14["median_pp"]), cells[6])
    check(f"t3_2014_posneg_{mat}", cells[7] == f"{c14['n_positive']}/{c14['n_negative']}", cells[7])
    check(f"t3_2014_q_{mat}", cells[8] == f"{c14['bh_q_wilcoxon']:.4f}", cells[8])

# 3.3 节正文锚点
t33 = lines[74]
for tag in ["15.98个百分点", "14.06至20.04", "12.06至23.78", "8对全正", "p=0.0143", "q=0.0363", "−12.17", "1正7负", "q=0.0450", "−8.32", "0正8负", "−6.04", "4.29", "0.90至7.11", "2.53", "2.11", "1.88", "−3.88", "−3.72", "1正7负"]:
    check(f"text33_{tag}", tag in t33, tag)
t33b = lines[74]
for tag in ["21.63", "11对全正", "p=0.0039", "q=0.0202", "−11.62", "q=0.0388", "−12.07", "−5.94", "5.04", "q=0.0305", "19类", "6类均为正", "13类均为负", "地下层构筑物与生物体与人异号"]:
    check(f"text33_2014_{tag}", tag in t33b, tag)

# 方向一致性由 JSON 复核
p24 = pair["2024"]["main"]["categories"]
p14 = pair["2014"]["main"]["categories"]
same_pos = sum(1 for k in p24 if p24[k]["median_pp"] * p14[k]["median_pp"] > 0 and p24[k]["median_pp"] > 0)
same_neg = sum(1 for k in p24 if p24[k]["median_pp"] * p14[k]["median_pp"] > 0 and p24[k]["median_pp"] < 0)
flips = sorted(k for k in p24 if p24[k]["median_pp"] * p14[k]["median_pp"] < 0)
check("sign_same_pos_6", same_pos == 6, same_pos)
check("sign_same_neg_13", same_neg == 13, same_neg)
check("sign_same_total_19", same_pos + same_neg == 19)
check("sign_flips", flips == ["MAT_0300", "MAT_1800"], flips)

# 全部 valid 与 fat0
for tag in ["16.97", "20对为正", "−9.80", "3对为正", "−9.27", "4对为正", "−6.09", "0对为正"]:
    check(f"text_allvalid_pair_{tag}", tag in lines[76], tag)
for tag in ["23对", "21.63", "−12.07", "−9.23", "−5.94"]:
    check(f"text_allvalid_2014_{tag}", tag in lines[76], tag)
check("allvalid_pairs_2024_21", pair["2024"]["all_valid"]["n_pairs"] == 21 and pair["2014"]["all_valid"]["n_pairs"] == 23)
c24av = pair["2024"]["all_valid"]["categories"]
check("allvalid_2024_MAT1200", round(c24av["MAT_1200"]["median_pp"], 2) == 16.97 and c24av["MAT_1200"]["n_positive"] == 20)
check("allvalid_2024_MAT1400", round(c24av["MAT_1400"]["median_pp"], 2) == -9.80 and c24av["MAT_1400"]["n_positive"] == 3)
check("allvalid_2024_MAT0100", round(c24av["MAT_0100"]["median_pp"], 2) == -9.27 and c24av["MAT_0100"]["n_positive"] == 4)
check("allvalid_2024_MAT0600", round(c24av["MAT_0600"]["median_pp"], 2) == -6.09 and c24av["MAT_0600"]["n_positive"] == 0)
c14av = pair["2014"]["all_valid"]["categories"]
check("allvalid_2014_MAT", [round(c14av[m]["median_pp"], 2) for m in ["MAT_1200", "MAT_1400", "MAT_0100", "MAT_0600"]] == [21.63, -12.07, -9.23, -5.94])
f0 = pair["2024"]["fat0"]
check("fat0_npairs_11", f0["n_pairs"] == 11)
for m, e in [("MAT_1200", 16.97), ("MAT_0100", -11.20), ("MAT_1400", -9.34), ("MAT_0600", -6.48)]:
    check(f"fat0_{m}", round(f0["categories"][m]["median_pp"], 2) == e, round(f0["categories"][m]["median_pp"], 2))
check("fat0_MAT1200_allpos", f0["categories"]["MAT_1200"]["n_positive"] == 11 and f0["categories"]["MAT_1200"]["n_negative"] == 0)
check("fat0_MAT1200_q", f"{f0['categories']['MAT_1200']['bh_q_wilcoxon']:.4f}" == "0.0119", f0["categories"]["MAT_1200"]["bh_q_wilcoxon"])
for tag in ["11对", "16.97（11对全正，q=0.0119）", "−11.20", "−9.34", "−6.48"]:
    check(f"text_fat0_{tag}", tag in lines[76], tag)

# 面板独立重算 2024 与 2014 配对差 MAT_1200
for y, exp_med, exp_pos in [(2024, 15.98, 8), (2014, 21.63, 11)]:
    cs = pair[str(y)]["main"]["countries"]
    diffs = []
    for g in cs:
        f = [r for r in rows if r["year"] == y and r["geo"] == g and r["severity"] == "FAT"][0]
        n = [r for r in rows if r["year"] == y and r["geo"] == g and r["severity"] == "D_GE4"][0]
        diffs.append(f["MAT_1200"] / f["sum21"] * 100 - n["MAT_1200"] / n["sum21"] * 100)
    check(f"panel_pair_{y}", round(statistics.median(diffs), 2) == exp_med and sum(1 for x in diffs if x > 0) == exp_pos, (round(statistics.median(diffs), 2), sum(1 for x in diffs if x > 0)))
check("paired_2024_countries_8", pair["2024"]["main"]["countries"] == ["AT", "BG", "CZ", "ES", "HU", "LV", "PL", "RO"], pair["2024"]["main"]["countries"])
check("paired_2014_n_11", pair["2014"]["main"]["n_pairs"] == 11)

# ---------- 6. 3.4 节变化与敏感性 ----------
ch = data["change_2014_2024"]
d24 = ch["D_GE4"]["main"]["categories"]
check("change_MAT0100", round(d24["MAT_0100"]["median_pp"], 2) == 2.44 and d24["MAT_0100"]["n_up"] == 12 and d24["MAT_0100"]["n_down"] == 1 and f"{d24['MAT_0100']['wilcoxon_p']:.4f}" == "0.0052" and f"{d24['MAT_0100']['bh_q_wilcoxon']:.4f}" == "0.1088")
check("change_MAT1400", round(d24["MAT_1400"]["median_pp"], 2) == -2.17 and d24["MAT_1400"]["n_up"] == 2 and d24["MAT_1400"]["n_down"] == 11 and f"{d24['MAT_1400']['bh_q_wilcoxon']:.4f}" == "0.2805")
check("change_MAT1000", round(d24["MAT_1000"]["median_pp"], 2) == -0.71 and d24["MAT_1000"]["n_up"] == 2 and d24["MAT_1000"]["n_down"] == 11 and f"{d24['MAT_1000']['bh_q_wilcoxon']:.4f}" == "0.2805")
check("change_MAT1100", round(d24["MAT_1100"]["median_pp"], 2) == 0.66 and d24["MAT_1100"]["n_up"] == 9 and d24["MAT_1100"]["n_down"] == 4 and f"{d24['MAT_1100']['bh_q_wilcoxon']:.4f}" == "0.2805")
f24ch = ch["FAT"]["main"]["categories"]
check("change_FAT_MAT1200", round(f24ch["MAT_1200"]["median_pp"], 2) == -5.77 and f24ch["MAT_1200"]["n_up"] == 1 and f24ch["MAT_1200"]["n_down"] == 7 and f"{f24ch['MAT_1200']['bh_q_wilcoxon']:.4f}" == "0.9679")
check("change_FAT_no_sig", min(v["bh_q_wilcoxon"] for v in f24ch.values()) >= 0.05, min(v["bh_q_wilcoxon"] for v in f24ch.values()))
avch = ch["D_GE4"]["all_valid"]["categories"]["MAT_1400"]
check("change_allvalid_MAT1400", round(avch["median_pp"], 2) == -2.18 and f"{avch['bh_q_wilcoxon']:.4f}" == "0.0384")
for tag in ["+2.44个百分点", "12升1降", "p=0.0052", "q=0.1088", "−2.17", "2升11降", "−0.71", "+0.66", "9升4降", "−5.77", "1升7降", "q=0.9679", "−2.18", "q=0.0384"]:
    check(f"text34_change_{tag}", tag in lines[80], tag)
check("text34_no_bh_sig", "无类别通过BH q小于0.05" in lines[80])

# 阈值敏感性
ct = data["sensitivity"]["completeness_thresholds"]
mats_a = [ct[k]["D_GE4"]["medians_pp"]["MAT_0100"] for k in ["0.8", "0.85", "0.9", "0.95", "all_valid"]]
rng = (round(min(mats_a), 2), round(max(mats_a), 2))
check("sens_MAT0100_range", rng == (26.44, 28.33), rng)
mf = [ct[k]["FAT"]["medians_pp"]["MAT_1200"] for k in ["0.8", "0.85", "0.9", "0.95", "all_valid"]]
check("sens_FAT_MAT1200_const", all(round(x, 2) == 23.08 for x in mf), mf)
check("text34_sens_comp", "26.44%至28.33%" in lines[82] and "恒为23.08%" in lines[82])

ft = data["sensitivity"]["fat_count_thresholds"]
check("sens_fat_n_fat", [ft[k]["n_fat"] for k in ["0", "10", "20", "30", "50"]] == [13, 12, 10, 9, 9], [ft[k]["n_fat"] for k in ["0", "10", "20", "30", "50"]])
check("sens_fat_n_pairs", [ft[k]["n_pairs"] for k in ["0", "10", "20", "30", "50"]] == [11, 10, 8, 7, 7], [ft[k]["n_pairs"] for k in ["0", "10", "20", "30", "50"]])
meds = []
for k in ["0", "10", "20", "30", "50"]:
    v = ft[k]["paired_medians_pp"]
    meds.append(round(v["MAT_1200"]["median_pp"] if isinstance(v.get("MAT_1200"), dict) else v["MAT_1200"], 2))
check("sens_fat_paired_medians", meds == [16.97, 17.71, 15.98, 15.00, 15.00], meds)
check("text34_sens_fat", "13、12、10、9与9" in lines[82] and "11、10、8、7与7" in lines[82] and "16.97、17.71、15.98、15.00与15.00" in lines[82])

den = data["sensitivity"]["denominator"]
check("den_completeness_med", round(den["D_GE4"]["completeness_of_sample_median"] * 100, 2) == 95.61 and round(den["FAT"]["completeness_of_sample_median"] * 100, 2) == 98.99)
maxdiff = max(abs(den[sev]["sum21_medians_pp"][k] - den[sev]["total_medians_pp"][k]) for sev in ["D_GE4", "FAT"] for k in den[sev]["sum21_medians_pp"])
check("den_maxdiff_lt_06", maxdiff < 0.6, round(maxdiff, 4))
for sev in ["D_GE4", "FAT"]:
    s = den[sev]["sum21_medians_pp"]
    t = den[sev]["total_medians_pp"]
    top_s = sorted(s, key=s.get, reverse=True)[:5]
    top_t = sorted(t, key=t.get, reverse=True)[:5]
    check(f"den_top5_set_{sev}", set(top_s) == set(top_t), (top_s, top_t))
check("den_dge4_top5_order_swaps", sorted(den["D_GE4"]["sum21_medians_pp"], key=den["D_GE4"]["sum21_medians_pp"].get, reverse=True)[:5] != sorted(den["D_GE4"]["total_medians_pp"], key=den["D_GE4"]["total_medians_pp"].get, reverse=True)[:5])
check("text34_den", "95.61%与98.99%" in lines[82] and "小于0.6个百分点" in lines[82] and "名单不变" in lines[82])

eu = data["sensitivity"]["eu27_reference"]
check("eu27_2014", round(eu["2014"]["D_GE4"]["completeness"] * 100, 2) == 35.19 and round(eu["2014"]["FAT"]["completeness"] * 100, 2) == 56.15)
check("eu27_2024", round(eu["2024"]["D_GE4"]["completeness"] * 100, 2) == 37.25 and round(eu["2024"]["FAT"]["completeness"] * 100, 2) == 52.27)
check("text34_eu27", "35.19%与FAT为56.15%" in lines[82] and "37.25%与52.27%" in lines[82])

ann = data["annual_series"]
dge4_n = [ann[str(y)]["D_GE4"]["n"] for y in range(2014, 2025)]
fat_n = [ann[str(y)]["FAT"]["n"] for y in range(2014, 2025)]
check("annual_dge4_range", (min(dge4_n), max(dge4_n)) == (13, 16), dge4_n)
check("annual_fat_range", (min(fat_n), max(fat_n)) == (9, 13), fat_n)
check("text34_annual", "16至13国" in lines[82] and "13至9国" in lines[82])

# 图注与补充材料
check("fig_captions", all(tag in text for tag in ["**图1**", "**图2**", "**图3**", "Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv"]))
for tag in ["补充表S1", "补充表S2", "补充表S3", "补充表S4", "补充图S1", "补充材料S5"]:
    check(f"supp_ref_{tag}", tag in text, tag)

# ---------- 7. v2 修订专项：门 B P0 两项与 P1 七项 ----------
# P0-1 中文摘要五类齐列且顺序与正文/表2一致
ab_order = ["地面层构筑物28.00%", "物料碎片与粉尘17.80%", "地上层构筑物8.42%", "输送运输与存储系统8.38%", "非动力手工具6.55%"]
pos = [ab.find(x) for x in ab_order]
check("P0_1_zh_abstract_top5_present", all(p >= 0 for p in pos), pos)
check("P0_1_zh_abstract_top5_order", pos == sorted(pos) and all(p >= 0 for p in pos), pos)
check("P0_1_zh_abstract_top5_sum", round(sum([28.00, 17.80, 8.42, 8.38, 6.55]), 2) == 69.15)
check("P0_1_en_abstract_top5_present", all(x in en for x in ["28.00%", "17.80%", "8.42%", "8.38%", "6.55%"]))
# P0-2 去除稳定表述，改为两横断面方向一致
check("P0_2_no_stable_zh_abstract", "稳定" not in ab)
check("P0_2_no_stable_en_abstract", "stable" not in en)
check("P0_2_no_stable_claim_anywhere", all(x not in text for x in ["两年稳定", "两年间稳定", "稳定构成", "稳定与严重度", "were stable across the two years"]))
check("P0_2_zh_abstract_direction", "方向一致" in ab and "两个横断面" in ab and "国家集合不完全相同" in ab and "不作趋势推断" in ab)
check("P0_2_en_abstract_direction", "directionally consistent" in en and "cross-sections" in en and "not extrapolated to Europe" in en and "no trend is inferred" in en)
check("P0_2_discussion_direction", "两个横断面间的方向异同" in lines[86] and "两期主样本国家集合不完全相同" in lines[86] and "不作趋势推断" in lines[86] and "不外推到欧洲整体" in lines[86])
check("P0_2_conclusion_direction", "主样本完整分解国家中" in lines[100] and "两期国家集合不完全相同" in lines[100] and "不作趋势推断" in lines[100] and "结果不外推到欧洲整体" in lines[100] and "稳定" not in lines[100])
check("P0_2_time_disclaimer", "两期仅作方向比较" in lines[94] and "稳定" not in lines[94])
# P1-1 小样本推断与补充表S4
check("P1_1_methods_small_sample", "精确符号检验与20,000次符号翻转置换检验" in lines[54] and "8对与11对" in lines[54] and "补充表S4" in lines[54])
check("P1_1_limitations_small_sample", "精确符号与置换检验" in lines[96] and "补充表S4" in lines[96])
check("P1_1_table3_note_all21", "主配对全部21类及精确符号检验与置换检验见补充表S4" in lines[216])
# P1-2 组成数据约束
check("P1_2_simplex_methods", "20维单纯形" in lines[54] and "解释为份额再分配" in lines[54] and "各类别不独立" in lines[54])
check("P1_2_simplex_limitations", "21类单纯形约束" in lines[96] and "各类别检验不独立" in lines[96])
# P1-3 分母口径理由
check("P1_3_denominator_rationale", "主口径用sum21反映21类内部相对构成" in lines[46] and "官方TOTAL含未分类残差" in lines[46] and "95.61%与98.99%" in lines[46])
# P1-4 欧洲外推限制
check("P1_4_zh_abstract_main_sample", "主样本完整分解国家间" in ab)
check("P1_4_limitations_europe", "不能外推到欧洲整体" in lines[96])
# P1-5 接触方式解释限定
check("P1_5_contact_inference", "属解释性推断" in lines[88] and "不含接触方式或伤害类型" in lines[88] and "对应同一平面跌倒" not in text)
# P1-6 公开仓库链接
check("P1_6_repo_link", "https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode" in lines[106])
# P1-7 中国统计实践具体示例
check("P1_7_china_examples", "有效报告单位数" in lines[92] and "未上报单列而不并入零值" in lines[92] and "同单位配对" in lines[92])
# 标点复检
check("no_cn_semicolon_v2", "；" not in text)
check("no_cn_quotes_v2", "“" not in text and "”" not in text)
check("no_em_dash_v2", "——" not in text and "—" not in text)

# ---------- 8. v3 修订专项：门 B v2 复评 P1 三项与 P2-2 ----------
check("v3_P1_1_no_both_year_31", "2014与2024年31国" not in text)
check("v3_P1_1_intro_30", "2014年31国与2024年30国记录的" in lines[34])
check("v3_P1_1_methods_30", "2014年31国与2024年30国两严重度均无状态旗标" in lines[50])
check("v3_P1_2_source_table_strata", "源表含性别、年龄与行业分层，本文仅取TOTAL汇总" in lines[58])
check("v3_P1_2_limitations_strata", "本文未纳入性别、年龄与行业分层" in lines[96] and "数据不含行业、年龄与性别分层" not in text)
check("v3_P1_3_zh_abstract_19of21", "21类中19类方向一致" in ab)
check("v3_P1_3_en_abstract_19of21", "19 of the 21 categories" in en)
check("v3_P1_3_discussion_softened", "两个横断面间的方向异同" in lines[86] and "方向一致性" not in lines[86])
check("v3_P1_3_conclusion_listed", "所列类别方向在2014与2024年一致" in lines[100])
check("v3_P2_2_extension_softened", "扩展到统一口径" not in text and "提供跨国同国同年配对比较" in lines[90])

result = {
    "manuscript": str(MD),
    "manuscript_sha256": sha,
    "data": str(DATA),
    "checks_total": len(checks),
    "failures": len(fails),
    "failed": fails,
    "status": "PASS" if not fails else "FAIL",
    "checks": checks,
}
(SRC / "check_numbers_zh_v3_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks={len(checks)} failures={len(fails)} status={result['status']}")
print(f"manuscript_sha256={sha}")
for f in fails:
    print("FAIL:", f)
raise SystemExit(0 if not fails else 1)
