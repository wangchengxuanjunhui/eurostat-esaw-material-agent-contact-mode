# -*- coding: utf-8 -*-
"""独立校验 round-013 候选 2 补充材料 v1：解析 Markdown 表格并与阶段2 JSON 与面板 CSV 逐项比对。"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
S2 = BASE / "论文流水线" / "阶段2-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
SUPP = S3 / "补充材料"

checks = []
fails = []


def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
    if not cond:
        fails.append(f"{name}: {detail}")


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def f2(x):
    return f"{x:.2f}"


def c_pct(frac):
    return f"{frac * 100:.2f}"


def fp(p):
    if p is None:
        return "—"
    if p < 0.0001:
        return "<0.0001"
    return f"{p:.4f}"


data = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
with (S2 / "matagent_panel.csv").open(encoding="utf-8-sig") as fh:
    prows = list(csv.DictReader(fh))
for r in prows:
    for k in ["total", "sum21", "completeness", "valid", "zero_report", "n_flag_cells", "n_missing_mat"] + [c for c in r if c.startswith("MAT_")]:
        r[k] = float(r[k]) if r.get(k, "") != "" else None
panel = {(r["year"], r["geo"], r["severity"]): r for r in prows}

MATS = ["MAT_0100", "MAT_0200", "MAT_0300", "MAT_0400", "MAT_0500", "MAT_0600", "MAT_0700",
        "MAT_0800", "MAT_0900", "MAT_1000", "MAT_1100", "MAT_1200", "MAT_1300", "MAT_1400",
        "MAT_1500", "MAT_1600", "MAT_1700", "MAT_1800", "MAT_1900", "MAT_2000", "MAT_9900"]
LABEL = {
    "MAT_0100": "地面层构筑物与表面", "MAT_0200": "地上层构筑物与表面", "MAT_0300": "地下层构筑物与表面",
    "MAT_0400": "物料供应与分配系统", "MAT_0500": "电机与能量传输存储系统", "MAT_0600": "非动力手工具",
    "MAT_0700": "手持机械工具", "MAT_0800": "未指明动力源手工具", "MAT_0900": "便携或移动机器设备",
    "MAT_1000": "固定机器设备", "MAT_1100": "输送运输与存储系统", "MAT_1200": "陆地车辆",
    "MAT_1300": "其他运输工具", "MAT_1400": "物料、机器部件、碎片与粉尘", "MAT_1500": "化学、爆炸与生物物质",
    "MAT_1600": "安全装置与防护装备", "MAT_1700": "办公、个人与运动装备", "MAT_1800": "生物体与人",
    "MAT_1900": "大宗废弃物", "MAT_2000": "物理现象与自然要素", "MAT_9900": "其他材料因子",
}
CN = {
    "AT": "奥地利", "BE": "比利时", "BG": "保加利亚", "CH": "瑞士", "CY": "塞浦路斯", "CZ": "捷克",
    "DE": "德国", "DK": "丹麦", "EE": "爱沙尼亚", "EL": "希腊", "ES": "西班牙", "FI": "芬兰",
    "FR": "法国", "HR": "克罗地亚", "HU": "匈牙利", "IE": "爱尔兰", "IS": "冰岛", "IT": "意大利",
    "LT": "立陶宛", "LU": "卢森堡", "LV": "拉脱维亚", "MT": "马耳他", "NL": "荷兰", "NO": "挪威",
    "PL": "波兰", "PT": "葡萄牙", "RO": "罗马尼亚", "SE": "瑞典", "SI": "斯洛文尼亚",
    "SK": "斯洛伐克", "UK": "英国",
}


def parse_tables(md_text):
    """返回每个表格的表头与数据行（不把分隔行当数据）。"""
    tables = []
    cur = []
    for ln in md_text.splitlines():
        if ln.strip().startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            cur.append(cells)
        else:
            if cur:
                if len(cur) >= 2 and all(re.match(r"^:?-{3,}:?$", c) for c in cur[1]):
                    tables.append({"header": cur[0], "rows": cur[2:]})
                cur = []
    if cur and len(cur) >= 2 and all(re.match(r"^:?-{3,}:?$", c) for c in cur[1]):
        tables.append({"header": cur[0], "rows": cur[2:]})
    return tables


s1 = (SUPP / "补充表S1_各国完整度与阈值国家名单_2014_2024.md").read_text(encoding="utf-8")
s2 = (SUPP / "补充表S2_年度描述序列与旗标_2014_2024.md").read_text(encoding="utf-8")
s3 = (SUPP / "补充表S3_完整度门槛_FAT计数门槛_分母口径与EU27汇总敏感性.md").read_text(encoding="utf-8")
s4 = (SUPP / "补充表S4_全部valid配对_符号检验与置换检验.md").read_text(encoding="utf-8")
s5 = (SUPP / "补充表S5_STROBE报告清单.md").read_text(encoding="utf-8")
manifest = (SUPP / "补充材料清单.md").read_text(encoding="utf-8")
figcap = (SUPP / "补充图注.md").read_text(encoding="utf-8")

# ---------- 1. 文件与哈希 ----------
build_check = json.loads((SRC / "build_supplementary_zh_v1_check.json").read_text(encoding="utf-8"))
check("build_0_fails", build_check["n_fails"] == 0, build_check["n_fails"])
for name, meta in build_check["files"].items():
    p = SUPP / name
    check(f"file_exists_{name}", p.exists())
    if p.exists():
        check(f"file_bytes_{name}", p.stat().st_size == meta["bytes"], p.stat().st_size)
        check(f"file_sha_{name}", sha256(p) == meta["sha256"], sha256(p)[:12])
check("s5_equals_strobe", sha256(SUPP / "补充表S5_STROBE报告清单.md") == sha256(S3 / "STROBE_checklist_zh_v3.md"))
check("fig_png_equals_src", sha256(SUPP / "补充图S1_完整度与FAT计数门槛敏感性.png") == sha256(S3 / "figures" / "FigureS1_sensitivity.png"))
check("fig_tif_equals_src", sha256(SUPP / "补充图S1_完整度与FAT计数门槛敏感性.tif") == sha256(S3 / "figures" / "FigureS1_sensitivity.tif"))
check("fig_csv_equals_src", sha256(SUPP / "补充图S1_source.csv") == sha256(S3 / "figures" / "FigureS1_source.csv"))
check("manifest_lists_s5", "补充表S5_STROBE报告清单.md" in manifest)
check("figure_note_has_both_langs", "Supplementary Figure S1" in figcap and "补充图S1" in figcap)

# ---------- 2. 标点与残留 ----------
for nm, txt in [("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("manifest", manifest), ("图注", figcap)]:
    for ch, label in [("“", "中文左引号"), ("”", "中文右引号"), ("；", "分号"), ("——", "破折号"), ("……", "省略号")]:
        check(f"punct_{nm}_{label}", txt.count(ch) == 0, txt.count(ch))
    for bad in ["TODO", "待补", "待确认", "???", "草稿", "draft"]:
        check(f"residue_{nm}_{bad}", bad not in txt)

# ---------- 3. S1 表解析核对 ----------
t1 = parse_tables(s1)
check("s1_n_tables_3", len(t1) == 3, len(t1))
s1a = t1[0]
check("s1a_header", s1a["header"][:5] == ["年份", "国家代码", "国家", "严重度", "TOTAL"], s1a["header"])
check("s1a_rows_124", len(s1a["rows"]) == 124, len(s1a["rows"]))
for row in s1a["rows"]:
    yr, geo, cnn, sev, total, sum21, comp, valid, zero, main, status = row
    check(f"s1a_cn_{yr}_{sev}_{geo}", cnn == CN[geo], cnn)
    r = panel[(yr, geo, sev)]
    sf = data["sample_flow"][yr][sev]
    main_set = set(sf["main_countries"])
    zero_set = set(sf["zero_countries"])
    miss_set = set(sf["missing_countries"])
    if geo in miss_set:
        check(f"s1a_miss_{yr}_{sev}_{geo}", total == "—" and sum21 == "—" and comp == "—" and status == "原表缺失")
    elif geo in zero_set:
        check(f"s1a_zero_{yr}_{sev}_{geo}", total == f"{int(r['total']):,}" and sum21 == "0" and comp == "0.00" and zero == "是" and status == "零值上报")
    else:
        check(f"s1a_total_{yr}_{sev}_{geo}", total == f"{int(r['total']):,}", total)
        check(f"s1a_sum21_{yr}_{sev}_{geo}", sum21 == f"{int(r['sum21']):,}", sum21)
        check(f"s1a_comp_{yr}_{sev}_{geo}", comp == c_pct(r["completeness"]), comp)
        check(f"s1a_valid_{yr}_{sev}_{geo}", valid == "是" and zero == "否")
        exp_main = "是" if geo in main_set else "否"
        check(f"s1a_main_{yr}_{sev}_{geo}", main == exp_main, main)
        if geo in main_set:
            check(f"s1a_status_main_{yr}_{sev}_{geo}", status == "主样本", status)
        elif sev == "FAT" and r["completeness"] >= 0.90 and r["total"] < 20:
            check(f"s1a_status_fat20_{yr}_{sev}_{geo}", status == "完整度达标但FAT总数不足20", status)
        else:
            check(f"s1a_status_low_{yr}_{sev}_{geo}", status == "valid 完整度不足0.90", status)
# S1B
s1b = t1[1]
check("s1b_header", s1b["header"] == ["年份", "严重度", "门槛", "国家数", "国家名单"], s1b["header"])
check("s1b_rows_20", len(s1b["rows"]) == 20, len(s1b["rows"]))
for row in s1b["rows"]:
    yr, sev, thr, n, clist = row
    sf = data["sample_flow"][yr][sev]
    if thr.startswith("主样本"):
        exp = "、".join(sf["main_countries"])
        check(f"s1b_main_{yr}_{sev}", clist == exp and n == str(len(sf["main_countries"])), n)
    else:
        exp = "、".join(sf["threshold_countries"][thr])
        check(f"s1b_thr_{yr}_{sev}_{thr}", clist == exp and n == str(sf["threshold_counts"][thr]), n)
# S1C
s1c = t1[2]
check("s1c_header", s1c["header"] == ["组别", "年份", "国家数", "国家名单"], s1c["header"])
check("s1c_rows_20", len(s1c["rows"]) == 20, len(s1c["rows"]))
for row in s1c["rows"]:
    grp, yr, n, clist = row
    if grp.startswith("主样本") and not grp.startswith("跨年"):
        sev = grp.split()[-1]
        mc = data["sample_flow"][yr][sev]["main_countries"]
    elif grp.startswith("零值国"):
        sev = grp.split()[-1]
        mc = data["sample_flow"][yr][sev]["zero_countries"]
    elif grp.startswith("原表缺失"):
        sev = grp.split()[-1]
        mc = data["sample_flow"][yr][sev]["missing_countries"]
    elif grp.startswith("同国同年"):
        k = "main" if "主配对" in grp else "all_valid"
        mc = data["paired_fat_minus_ge4"][yr][k]["countries"]
    else:
        sev = grp.split()[-1]
        k = "main" if "主样本" in grp else "all_valid"
        mc = data["change_2014_2024"][sev][k]["countries"]
    exp = "、".join(mc) if mc else "无"
    check(f"s1c_{grp}_{yr}", clist == exp and n == str(len(mc)), f"{n} vs {len(mc)}")

# ---------- 4. S2 表解析核对 ----------
t2 = parse_tables(s2)
check("s2_n_tables_4", len(t2) == 4, len(t2))
s2a = t2[0]
check("s2a_rows_11", len(s2a["rows"]) == 11, len(s2a["rows"]))
for row in s2a["rows"]:
    yr, dgn, dgf, dgfc, fatn, fatf, fatfc, ft, ftypes, fng = row
    a = data["annual_series"][yr]
    fl = data["flags"][yr]
    check(f"s2a_dgn_{yr}", dgn == str(a["D_GE4"]["n"]), dgn)
    check(f"s2a_dgf_{yr}", dgf == str(a["D_GE4"]["n_flagged"]), dgf)
    check(f"s2a_dgfc_{yr}", dgfc == ("、".join(a["D_GE4"]["flagged_countries"]) or "无"))
    check(f"s2a_fatn_{yr}", fatn == str(a["FAT"]["n"]), fatn)
    check(f"s2a_fatf_{yr}", fatf == str(a["FAT"]["n_flagged"]), fatf)
    check(f"s2a_fatfc_{yr}", fatfc == ("、".join(a["FAT"]["flagged_countries"]) or "无"))
    check(f"s2a_ftot_{yr}", ft == str(fl["total"]), ft)
    exp_types = "、".join(f"{k}={v}" for k, v in fl["by_type"].items()) or "无"
    check(f"s2a_ftype_{yr}", ftypes == exp_types, ftypes)
    check(f"s2a_fng_{yr}", fng == str(fl["n_geos"]), fng)
s2b = t2[1]
for row in s2b["rows"]:
    yr, ft, types, ng = row
    fl = data["flags"][yr]
    check(f"s2b_{yr}", ft == str(fl["total"]) and ng == str(fl["n_geos"]))
for ti, sev in ((2, "D_GE4"), (3, "FAT")):
    tbl = t2[ti]
    check(f"s2{ti}_header", tbl["header"][0] == "材料因子" and tbl["header"][2:] == [str(y) for y in range(2014, 2025)], tbl["header"][:4])
    check(f"s2{ti}_rows_21", len(tbl["rows"]) == 21, len(tbl["rows"]))
    for row in tbl["rows"]:
        m = row[0]
        check(f"s2{ti}_label_{m}", row[1] == LABEL[m], row[1])
        for j, yr in enumerate(map(str, range(2014, 2025))):
            v = data["annual_series"][yr][sev]["medians_pp"].get(m)
            exp = f2(v) if v is not None else "—"
            check(f"s2{ti}_val_{sev}_{yr}_{m}", row[2 + j] == exp, f"{row[2 + j]} vs {exp}")

# ---------- 5. S3 表解析核对 ----------
t3 = parse_tables(s3)
check("s3_n_tables_7", len(t3) == 7, len(t3))
s3a = t3[0]
check("s3a_rows_5", len(s3a["rows"]) == 5, len(s3a["rows"]))
order_thr = ["all_valid", "0.8", "0.85", "0.9", "0.95"]
for row, thr in zip(s3a["rows"], order_thr):
    x = data["sensitivity"]["completeness_thresholds"][thr]
    dg, fa = x["D_GE4"], x["FAT"]
    kd, kf = dg["key_medians_pp"], fa["key_medians_pp"]
    exp = [str(dg["n"]), f2(kd["MAT_0100"]), f2(kd["MAT_1400"]), f2(kd["MAT_1100"]), f2(kd["MAT_0200"]), f2(kd["MAT_0600"]),
           str(fa["n"]), f2(kf["MAT_1200"]), f2(kf["MAT_0100"]), f2(kf["MAT_1400"]), f2(kf["MAT_0900"]), f2(kf["MAT_1800"])]
    check(f"s3a_row_{thr}", row[1:] == exp, row[1:])
s3a_lists = t3[1]
check("s3a_lists_rows_10", len(s3a_lists["rows"]) == 10, len(s3a_lists["rows"]))
for row, (thr, sev) in zip(s3a_lists["rows"], [(t, s) for t in order_thr for s in ("D_GE4", "FAT")]):
    x = data["sensitivity"]["completeness_thresholds"][thr][sev]
    check(f"s3a_list_{thr}_{sev}", row[2] == str(x["n"]) and row[3] == "、".join(x["countries"]))
s3b = t3[2]
check("s3b_rows_5", len(s3b["rows"]) == 5, len(s3b["rows"]))
for row, thr in zip(s3b["rows"], ["0", "10", "20", "30", "50"]):
    x = data["sensitivity"]["fat_count_thresholds"][thr]
    fk, pk = x["fat_key_medians_pp"], x["paired_medians_pp"]
    exp = [thr, str(x["n_fat"]), str(x["n_pairs"]),
           f2(fk["MAT_1200"]), f2(fk["MAT_0100"]), f2(fk["MAT_1400"]), f2(fk["MAT_0900"]), f2(fk["MAT_1800"]),
           f2(pk["MAT_1200"]), f2(pk["MAT_1400"]), f2(pk["MAT_0100"]), f2(pk["MAT_0900"]), f2(pk["MAT_0600"])]
    check(f"s3b_row_{thr}", row == exp, row)
s3b_lists = t3[3]
for row, thr in zip(s3b_lists["rows"], ["0", "10", "20", "30", "50"]):
    x = data["sensitivity"]["fat_count_thresholds"][thr]
    exp_pairs = "、".join("-".join(p) if isinstance(p, list) else str(p) for p in x["pairs"])
    check(f"s3b_list_{thr}", row[1] == "、".join(x["fat_countries"]) and row[2] == exp_pairs)
s3c = t3[4]
check("s3c_rows_21", len(s3c["rows"]) == 21, len(s3c["rows"]))
den = data["sensitivity"]["denominator"]
for row in s3c["rows"]:
    m = row[0]
    check(f"s3c_label_{m}", row[1] == LABEL[m])
    exp = [f2(den["D_GE4"]["sum21_medians_pp"][m]), f2(den["D_GE4"]["total_medians_pp"][m]),
           f2(den["D_GE4"]["sum21_medians_pp"][m] - den["D_GE4"]["total_medians_pp"][m]),
           f2(den["FAT"]["sum21_medians_pp"][m]), f2(den["FAT"]["total_medians_pp"][m]),
           f2(den["FAT"]["sum21_medians_pp"][m] - den["FAT"]["total_medians_pp"][m])]
    check(f"s3c_row_{m}", row[2:] == exp, row[2:])
s3d = t3[5]
check("s3d_rows_4", len(s3d["rows"]) == 4, len(s3d["rows"]))
for row in s3d["rows"]:
    yr, sev = row[0], row[1]
    e = data["sensitivity"]["eu27_reference"][yr][sev]
    check(f"s3d_ref_{yr}_{sev}", row[2] == f"{int(e['total']):,}" and row[3] == f"{int(e['sum21']):,}" and row[4] == c_pct(e["completeness"]))
s3d_shares = t3[6]
check("s3d_shares_rows_21", len(s3d_shares["rows"]) == 21, len(s3d_shares["rows"]))
for row in s3d_shares["rows"]:
    m = row[0]
    vals = [data["sensitivity"]["eu27_reference"][yr][sev]["shares_pp"][m] for yr in ("2014", "2024") for sev in ("D_GE4", "FAT")]
    check(f"s3d_share_{m}", row[2:] == [f2(v) for v in vals] and row[1] == LABEL[m], row[2:])

# ---------- 6. S4 表解析核对 ----------
t4 = parse_tables(s4)
check("s4_n_tables_6", len(t4) == 6, len(t4))
for ti, (yr, key) in enumerate((("2024", "all_valid"), ("2014", "all_valid"))):
    blk = data["paired_fat_minus_ge4"][yr][key]
    tbl = t4[ti]
    check(f"s4_{ti}_rows_21", len(tbl["rows"]) == 21, len(tbl["rows"]))
    for row in tbl["rows"]:
        m = row[0]
        c = blk["categories"][m]
        exp = [f2(c["median_pp"]), f"{f2(c['q1_pp'])} 至 {f2(c['q3_pp'])}", f"{c['n_positive']}/{c['n_negative']}/{c['n_zero']}",
               f"{f2(c['boot_ci_low_pp'])} 至 {f2(c['boot_ci_high_pp'])}", fp(c["wilcoxon_p"]), fp(c["sign_test_p"]),
               fp(c["perm_mean_p"]), fp(c["bh_q_wilcoxon"])]
        check(f"s4_{ti}_{m}", row[2:] == exp and row[1] == LABEL[m], row[2:])
for ti, sev in ((2, "D_GE4"), (3, "FAT")):
    blk = data["change_2014_2024"][sev]["all_valid"]
    tbl = t4[ti]
    for row in tbl["rows"]:
        m = row[0]
        c = blk["categories"][m]
        exp = [f2(c["median_pp"]), f"{f2(c['q1_pp'])} 至 {f2(c['q3_pp'])}", f"{c['n_up']}/{c['n_down']}/{c['n_zero']}",
               f"{f2(c['boot_ci_low_pp'])} 至 {f2(c['boot_ci_high_pp'])}", fp(c["wilcoxon_p"]), fp(c["sign_test_p"]),
               fp(c["perm_mean_p"]), fp(c["bh_q_wilcoxon"])]
        check(f"s4_{ti}_{m}", row[2:] == exp and row[1] == LABEL[m], row[2:])
s4e = t4[4]
for row in s4e["rows"]:
    m = row[0]
    a = data["paired_fat_minus_ge4"]["2024"]["main"]["categories"][m]
    b = data["paired_fat_minus_ge4"]["2014"]["main"]["categories"][m]
    exp = [f2(a["median_pp"]), fp(a["sign_test_p"]), fp(a["perm_mean_p"]), fp(a["bh_q_wilcoxon"]),
           f2(b["median_pp"]), fp(b["sign_test_p"]), fp(b["perm_mean_p"]), fp(b["bh_q_wilcoxon"])]
    check(f"s4e_{m}", row[2:] == exp, row[2:])
s4f = t4[5]
for row in s4f["rows"]:
    m = row[0]
    a = data["change_2014_2024"]["D_GE4"]["main"]["categories"][m]
    b = data["change_2014_2024"]["FAT"]["main"]["categories"][m]
    exp = [f2(a["median_pp"]), fp(a["sign_test_p"]), fp(a["perm_mean_p"]), fp(a["bh_q_wilcoxon"]),
           f2(b["median_pp"]), fp(b["sign_test_p"]), fp(b["perm_mean_p"]), fp(b["bh_q_wilcoxon"])]
    check(f"s4f_{m}", row[2:] == exp, row[2:])

# ---------- 7. 关键事实锚点 ----------
check("anchor_s1_2024_dg_main", "| 2024 | D_GE4 | 主样本" in s1)
check("anchor_main_2024_fat_10", "| 2024 | FAT | 主样本" in s1 and "| 10 |" in s1)
check("anchor_flags_2020_1276", "| 2020 | 1276 |" in s2)
check("anchor_flags_sum_1562", "1,562" in s2)
check("anchor_2024_mat1200_2308", "23.08" in s3)
check("anchor_eu27_completeness", "35.19" in s3 and "56.15" in s3)
check("anchor_2024_pair_sign_p", "0.0143" in s4 or "0.0072" in s4)

out = {"checks": checks, "fails": fails, "n_checks": len(checks), "n_fails": len(fails)}
(SRC / "verify_supplementary_zh_v1.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"checks={len(checks)} failures={len(fails)}")
for f in fails[:40]:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
