# -*- coding: utf-8 -*-
"""Independent verification of STROBE_checklist_zh_v3.md against manuscript v3 and stage 2 results."""
import hashlib
import json
import re
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat接触方式材料因子")
MD = S3 / "Manuscript_zh_v3_安全与环境学报.md"
CK = S3 / "STROBE_checklist_zh_v3.md"

checks = []
fails = []

def check(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        fails.append(f"{name}: {detail}")

raw = MD.read_bytes()
text = raw.decode("utf-8")
lines = text.splitlines()
ck = CK.read_text(encoding="utf-8")
sha = hashlib.sha256(raw).hexdigest()

check("manuscript_lines_240", len(lines) == 240, str(len(lines)))
check("manuscript_chars_20265", len(text) == 20265, str(len(text)))
check("manuscript_nonws_18452", len(re.sub(r"\s", "", text)) == 18452, str(len(re.sub(r"\s", "", text))))
check("manuscript_bytes_32965", len(raw) == 32965, str(len(raw)))
check("manuscript_sha", sha == "77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b", sha)

han = len(re.findall(r"[\u4e00-\u9fff]", text))
tokens = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", text))
check("wordlike_7985", han + tokens == 7985, str(han + tokens))
m = re.search(r"^# (.+)$", text, re.M)
check("title_22_han", m is not None and len(re.findall(r"[\u4e00-\u9fff]", m.group(1))) == 22, m.group(1) if m else "")
m = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", text, re.S)
ab = m.group(1)
ab_han = len(re.findall(r"[\u4e00-\u9fff]", ab))
ab_tok = len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab))
check("zh_abstract_296", ab_han + ab_tok == 296, f"{ab_han}+{ab_tok}")
check("zh_abstract_han_264", ab_han == 264, str(ab_han))
m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", text, re.S)
en = m.group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en)))
check("en_abstract_351", en_words == 351, str(en_words))
kws = [x.strip() for x in re.split(r"[，,]", re.search(r"\*\*关键词：\*\* (.+)", text).group(1)) if x.strip()]
check("zh_keywords_6", len(kws) == 6, str(kws))
refs = re.findall(r"^\[(\d+)\] ", text, re.M)
check("refs_15_seq", refs == [str(i) for i in range(1, 16)], str(refs))
body = text.split("## 参考文献")[0]
cited = []
for mm in re.finditer(r"\[(\d+)(?:-(\d+))?\]", body):
    a = int(mm.group(1)); b = int(mm.group(2)) if mm.group(2) else a
    cited += list(range(a, b + 1))
first = []
for c in cited:
    if c not in first:
        first.append(c)
check("citation_first_order", first == list(range(1, 16)), str(first))
for name in ["李显", "李鑫", "晋良海"]:
    check(f"selfcite_{name}", name in re.sub(r"\s", "", text), name)
check("table2_rows_exact", all(lines[i-1].startswith("| MAT_") for i in range(176, 197)) and len([1 for i in range(176, 197) if lines[i-1].startswith("| MAT_")]) == 21)
check("table3_rows_exact", all(lines[i-1].startswith("| MAT_") for i in range(204, 216)) and len([1 for i in range(204, 216) if lines[i-1].startswith("| MAT_")]) == 12)
check("table1_note", "完整度＝21类材料因子合计除以官方TOTAL" in lines[169])

rows = re.findall(r"^\| (\d+[a-e]?) \| .*$", ck, flags=re.M)
expected = ["1a","1b","2","3","4","5","6a","6b","7","8","9","10","11","12a","12b","12c","12d","12e","13a","13b","13c","14a","14b","14c","15","16a","16b","16c","17","18","19","20","21","22"]
check("strobe_rows_34", len(rows) == 34, str(len(rows)))
check("strobe_ids_exact", rows == expected, str(rows))
statuses = re.findall(r"^\| (\d+[a-e]?) \|[^|]*\|[^|]*\| (Reported|Partial|Pending|N/A) \|", ck, flags=re.M)
status_map = {k: v for k, v in statuses}
check("strobe_status_entries_34", len(statuses) == 34, str(len(statuses)))
counts = {s: sum(1 for _, v in statuses if v == s) for s in ["Reported", "Partial", "Pending", "N/A"]}
check("strobe_counts", counts == {"Reported": 33, "Partial": 0, "Pending": 0, "N/A": 1}, str(counts))
check("strobe_1a_reported", status_map.get("1a") == "Reported", str(status_map.get("1a")))
check("strobe_na_6b", status_map.get("6b") == "N/A", str(status_map.get("6b")))
check("strobe_coverage_text", "33/33 = 100%" in ck and "33/34 = 97.1%" in ck and "Reported 33、Partial 0、Pending 0、N/A 1" in ck)

check("strobe_header_stats", "240 行" in ck and "20,265 字符" in ck and "18,452 字符" in ck and "32,965 字节" in ck and sha in ck)
check("strobe_abstract_stats", "296 word-like" in ck and "汉字 264" in ck and "351 实词" in ck)
check("strobe_15_refs", "参考文献 15 条" in ck and "[15] von Elm" in ck)
check("strobe_three_selfcite", "3 条《安全与环境学报》本刊自引" in ck and "[12][13][14]" in ck)

pos_rows = re.findall(r"^\| (\d+[a-e]?) \|[^|]*\| ([^|]*) \| (?:Reported|Partial|Pending|N/A) \|", ck, flags=re.M)
for sid, pos in pos_rows:
    for n in re.findall(r"L(\d+)", pos):
        check(f"anchor_range_{sid}_{n}", 1 <= int(n) <= 240, pos)

key_expect = {
    3: ["欧洲职业事故接触方式材料因子构成与严重度梯度"],
    17: ["【目的】", "【方法】", "【结果】", "【结论】", "横断面", "19类方向一致", "不作趋势推断"],
    23: ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**", "cross-sections", "directionally consistent for 19 of the 21 categories"],
    35: ["描述性生态学分析", "STROBE", "2014年31国与2024年30国"],
    41: ["hsw_ph3_09", "2026-12-26", "2026-10-21"],
    47: ["sum21/TOTAL", "主口径用sum21", "95.61%"],
    51: ["0.90", "20", "旗标", "2014年31国与2024年30国"],
    55: ["20261226", "Wilcoxon", "Benjamini-Hochberg", "Python 3.14", "精确符号检验", "20维单纯形", "补充表S4"],
    59: ["761,309", "4.69%", "36.95%", "78.05%", "80.40%", "源表含性别、年龄与行业分层，本文仅取TOTAL汇总"],
    65: ["1,562", "29国", "91.5", "402"],
    83: ["26.44%至28.33%", "前五类名单不变", "95.61%"],
    69: ["28.00%", "17.80%", "69.15%", "23.08%", "15.25%", "9.37%", "59.64%"],
    71: ["23.90%", "20.80%", "26.25%", "12.50%", "60.62%"],
    75: ["15.98", "0.0363", "−12.17", "4.29", "21.63", "0.0202"],
    77: ["16.97", "−9.80", "−11.20", "16.97"],
    81: ["2.44", "0.1088", "−5.77", "0.9679"],
    83: ["EU27_2020", "35.19%", "56.15%", "37.25%", "52.27%"],
    87: ["方向异同", "方向在2014与2024年一致", "横断面", "不作趋势推断", "不外推到欧洲整体"],
    93: ["EU27", "国内事故统计"],
    95: ["趋势", "两期仅作方向比较"],
    97: ["局限", "13国", "10国", "不能外推", "单纯形", "本文未纳入性别、年龄与行业分层"],
    101: ["基于Eurostat", "分母", "完整度门槛", "不外推到欧洲整体", "所列类别方向在2014与2024年一致"],
    105: ["伦理声明"],
    107: ["数据与代码可用性", "公开仓库", "github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode"],
    109: ["利益冲突声明与基金项目"],
    111: ["作者贡献"],
    113: ["AI使用声明"],
    115: ["STROBE"],
    154: ["表1"],
    172: ["表2"],
    200: ["表3"],
    221: ["图1"],
    225: ["图2"],
    229: ["图3"],
    233: ["补充材料"],
}
for ln, needles in key_expect.items():
    for needle in needles:
        check(f"line_{ln}_{needle}", needle in lines[ln-1], lines[ln-1][:80])

check("line87_no_stable", "稳定" not in lines[86], lines[86][:80])
check("line95_no_stable_negation", "不表示稳定不变" not in lines[94] and "两期仅作方向比较" in lines[94], lines[94][-40:])
check("line86_v3_wording", lines[86].startswith("基于Eurostat ESAW表hsw_ph3_09的2014与2024年数据，描述21类材料因子构成与严重度梯度在两个横断面间的方向异同。"), lines[86][:40])
check("line107_repo_link", "https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode" in lines[106])
check("ref1_line119", lines[118].startswith("[1] "))
check("ref15_line150", lines[149].startswith("[15] "))
check("supp_lines_6", all(lines[i-1].startswith("- ") for i in range(235, 241)) and len(lines) == 240)

data = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
flag_total = sum(int(v["total"]) for v in data["flags"].values())
flag_breakdown = {k: int(v["total"]) for k, v in data["flags"].items() if int(v["total"]) > 0}
check("flags_total_1562", flag_total == 1562, str(flag_total))
check("flags_breakdown", flag_breakdown == {"2017": 132, "2019": 44, "2020": 1276, "2022": 44, "2023": 66}, str(flag_breakdown))
check("checklist_flags_1562", "1,562 格" in ck and "2017 年 132、2019 年 44、2020 年 1,276、2022 年 44、2023 年 66" in ck)
check("checklist_flags_history", "1,516 格" in ck and "已把 L65 改为 1,562" in ck)
check("manuscript_has_1562_not_1516", "1,562" in lines[64] and "1,516" not in text, lines[64][-60:])
check("manuscript_L83_wording", "且名单不变" in lines[82] and "排序不变" not in text)
check("checklist_L83_note", "排序不变改为前五类名单不变" in ck)
check("checklist_v3_numbers", "check_numbers_zh_v3.py" in ck and "526 项检查 0 失败 PASS" in ck)
check("checklist_v3_edits", "21 类中 19 类" in ck and "2024 年国家数统一为 30 国" in ck and "本文仅取 TOTAL 汇总" in ck)
check("checklist_v3_no_old_stats", "20,244 字符" not in ck and "汉字 266" not in ck and "345 实词" not in ck and "d8ace80b11225ea5af044a5674d65d5f60853f1668ca13ce2bcc132ee49bfe24" not in ck)
check("checklist_v3_updated_rows", "21 类中 19 类方向一致" in ck and "源表含性别、年龄与行业分层而本文仅取 TOTAL 汇总" in ck and "21 类中 19 类方向一致。 |" in ck)
check("checklist_v3_no_old_claims", ("数据无年龄、性别与行业分层" not in ck) and ("数据无行业年龄性别分层" not in ck) and ("不表示稳定不变" not in ck), "")

check("table2_MAT0100", lines[175].startswith("| MAT_0100 地面层构筑物与表面 | 23.90（18.08至27.08） | 28.00（21.16至28.89） | 12.50（6.84至23.72） | 15.25（13.30至26.70） |"))
check("table2_MAT1200", lines[186].startswith("| MAT_1200 陆地车辆 | 5.91（3.43至8.13） | 5.12（2.98至7.09） | 26.25（18.75至32.00） | 23.08（18.68至25.70） |"))
check("table3_MAT1200", lines[203].startswith("| MAT_1200 陆地车辆 | 15.98（14.06至20.04） | 8/0 | 12.06至23.78 | 0.0143 | 0.0363 | 21.63 | 11/0 | 0.0202 |"))
comp = data["composition"]["2024"]["D_GE4"]["main"]["categories"]["MAT_0100"]
check("source_2024_D_GE4_MAT0100_median", abs(comp["median_pp"] - 28.0018) < 1e-9, str(comp["median_pp"]))
pair = data["paired_fat_minus_ge4"]["2024"]["main"]["categories"]["MAT_1200"]
check("source_2024_paired_MAT1200_median", abs(pair["median_pp"] - 15.98) < 0.005, str(pair["median_pp"]))
check("checklist_mentions_repo", "eurostat-esaw-material-agent-contact-mode" in ck)

check("ck_no_cn_semicolon", "；" not in ck)
check("ck_no_curly_quotes", "“" not in ck and "”" not in ck)
check("ck_no_ellipsis", "……" not in ck and "..." not in ck)
check("ck_no_em_dash_pair", "——" not in ck)
check("ck_mentions_verifier", "verify_strobe_zh_v3.py" in ck)

result = {
    "checklist": str(CK),
    "checklist_sha256": hashlib.sha256(CK.read_bytes()).hexdigest(),
    "manuscript_sha256": sha,
    "checks_total": len(checks),
    "failures": len(fails),
    "failed": fails,
    "status_counts": counts,
    "flag_breakdown": flag_breakdown,
    "flag_total": flag_total,
    "status": "PASS" if not fails else "FAIL",
}
out = S3 / "verify_strobe_zh_v3.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks={len(checks)} failures={len(fails)} status={result['status']}")
print(f"checklist_sha256={result['checklist_sha256']}")
print(f"flag_total={flag_total}")
for f in fails:
    print("FAIL:", f)
raise SystemExit(0 if not fails else 1)
