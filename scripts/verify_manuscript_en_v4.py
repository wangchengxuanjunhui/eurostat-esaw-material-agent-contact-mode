# -*- coding: utf-8 -*-
"""Verify structure, citations, tables and v4 changes of Manuscript_en_v4_IAOEH.md (round-013 candidate 2)."""
import json, re, sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
MAN = S3 / "Manuscript_en_v4_IAOEH.md"
MAN_V3 = S3 / "Manuscript_en_v3_IAOEH.md"
OUT = Path(__file__).resolve().parent / "verify_manuscript_en_v4.json"

text = MAN.read_text(encoding="utf-8")
v3 = MAN_V3.read_text(encoding="utf-8")
lines = text.splitlines()
v3_lines = v3.splitlines()
fails, checks = [], []


def ok(name, cond, detail=""):
    checks.append({"name": name, "pass": bool(cond), "detail": detail})
    if not cond:
        fails.append(name + (": " + detail if detail else ""))


# 1. required sections (level-2 headings)
heads = [l[3:].strip() for l in lines if l.startswith("## ")]
for s in ["Abstract", "1 Introduction", "2 Methods", "3 Results", "4 Discussion",
          "5 Conclusions", "Declarations", "References", "Tables", "Figure legends", "Supplementary material"]:
    ok("heading:" + s, s in heads)

# 2. abstract word count and structure
m = re.search(r"## Abstract\n(.*?)\n\*\*Keywords:\*\*", text, re.S)
ab = m.group(1).strip() if m else ""
words = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", ab).split())
ok("abstract_present", bool(ab))
ok("abstract_words_150_300", 150 <= words <= 300, "words=%d" % words)
ok("abstract_words_297", words == 297, "words=%d" % words)
for part in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    ok("abstract_part:" + part, part in ab)
mk = re.search(r"\*\*Keywords:\*\*\s*(.+)", text)
kw = [x.strip() for x in mk.group(1).split(";") if x.strip()] if mk else []
ok("keywords_6", len(kw) == 6, "n=%d" % len(kw))

# 3. references: 14 numbered entries, citation order, all cited
refsec = text.split("## References", 1)[1].split("## Tables", 1)[0]
refnums = [int(x) for x in re.findall(r"^(\d+)\.\s", refsec, flags=re.M)]
ok("references_14_numbered", refnums == list(range(1, 15)), str(refnums))
body = text.split("## References", 1)[0]
cites = []
for grp in re.findall(r"\[(\d+(?:,\s*\d+)*)\]", body):
    for x in grp.split(","):
        cites.append(int(x.strip()))
first = []
for c in cites:
    if c not in first:
        first.append(c)
ok("citation_first_appearance_order", first == list(range(1, 15)), str(first))
cited = set(cites)
ok("all_refs_cited", cited == set(range(1, 15)), "uncited=%s" % sorted(set(range(1, 15)) - cited))
ok("no_citation_out_of_range", max(cited) <= 14 and min(cited) >= 1)
iaoeh = [n for n, blk in re.findall(r"^(\d+)\.\s(.*)$", refsec, flags=re.M) if "Int Arch Occup Environ Health" in blk]
ok("iaoeh_selfcite_3", sorted(int(x) for x in iaoeh) == [9, 12, 13], str(iaoeh))
ok("no_chinese_refs", not re.search(r"[\u4e00-\u9fff]", refsec))
for token in ["Journal of Safety and Environment", "安全与环境学报"]:
    ok("no_old_selfcite:" + token, token not in text)

# 4. tables: 21-row table 2 with all MAT codes; table 3 has 12 rows; table 1 has 11 items
t2 = text.split("### Table 2", 1)[1].split("### Table 3", 1)[0]
rows2 = [l for l in t2.splitlines() if l.startswith("| MAT_")]
ok("table2_21_rows", len(rows2) == 21, "rows=%d" % len(rows2))
codes = [re.match(r"\| (MAT_\d{4})", r).group(1) for r in rows2]
expect = ["MAT_0100", "MAT_0200", "MAT_0300", "MAT_0400", "MAT_0500", "MAT_0600", "MAT_0700",
          "MAT_0800", "MAT_0900", "MAT_1000", "MAT_1100", "MAT_1200", "MAT_1300", "MAT_1400",
          "MAT_1500", "MAT_1600", "MAT_1700", "MAT_1800", "MAT_1900", "MAT_2000", "MAT_9900"]
ok("table2_codes", codes == expect, str(codes))
t3 = text.split("### Table 3", 1)[1].split("## Figure legends", 1)[0]
rows3 = [l for l in t3.splitlines() if l.startswith("| MAT_")]
ok("table3_12_rows", len(rows3) == 12, "rows=%d" % len(rows3))
t1 = text.split("### Table 1", 1)[1].split("### Table 2", 1)[0]
rows1 = [l for l in t1.splitlines() if l.startswith("| ") and not l.startswith("|---") and "Item" not in l]
ok("table1_11_rows", len(rows1) == 11, "rows=%d" % len(rows1))

# 5. only the planned v4 lines differ from v3; all other lines byte-identical
changed_lines = [1, 17, 47, 93]
diff = [i + 1 for i, (a, b) in enumerate(zip(lines, v3_lines)) if a != b]
ok("lines_count_218", len(lines) == 218 and len(v3_lines) == 218, "%d vs %d" % (len(lines), len(v3_lines)))
ok("changed_lines_exact", diff == changed_lines, str(diff))

# 6. v4 change assertions (Gate B en_v3 residual P2)
ok("dash1_version_note", lines[0].startswith("> 英文投稿稿 v4"))
ok("abstract_2014_2024_change", "no category passed the Benjamini-Hochberg threshold for 2014-2024 change" in lines[16])
ok("abstract_old_change_phrase_gone", "threshold for change." not in lines[16])
ok("l47_analysis_plan_threshold", "The 0.90 threshold was set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses." in lines[46])
ok("l47_old_sensitivity_sentence_gone", "Completeness thresholds of 0.80, 0.85 and 0.95 were used in sensitivity analyses." not in lines[46])
ok("l93_spain_excepted", "predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted)" in lines[92])
ok("l93_old_concentrated_phrase_gone", "are concentrated in Central and Eastern Europe" not in lines[92])
ok("l93_several_large_countries", "excludes several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway" in lines[92])
# carried-over v3 assertions
title = lines[2]
ok("title_reporting_complete", "reporting-complete European countries" in title)
ok("abstract_purpose_reporting_complete", "in reporting-complete European countries" in lines[12])
ok("abstract_exploratory_q", "exploratory q = 0.0363 unless stated" in lines[16])
ok("abstract_handtools_minus604", "−6.04 for non-powered hand tools (0 of 8 positive)" in lines[16])
ok("abstract_full_machine_name_results", "+4.29 for portable or mobile machines and equipment (q = 0.0363)" in lines[16])
ok("abstract_full_machine_name_conclusions", "land vehicles and portable or mobile machines and equipment" in lines[18])
ok("abstract_directionally_consistent", "directionally consistent for 19 of 21 categories" in lines[18])
ok("l47_zero_report_validity", "because sum21 was 0 they failed the validity rule and were excluded from all shares" in lines[46])
ok("l71_exact_sign_00078", "exact sign-test p = 0.0078 and permutation p = 0.0075" in lines[70])
ok("l79_allvalid_comparison", "28.00% versus 26.44%" in lines[78] and "17.80% versus 17.00%" in lines[78])
ok("l97_conclusions_narrowed", "among reporting-complete European countries the listed material agents" in lines[96] and "directionally consistent severity gradients in 2014 and 2024" in lines[96])
ok("l133_advance_online", lines[132].endswith("Advance online publication"))
ok("l154_median_note", "Median completeness and range are among valid country-years (zero-reporting countries excluded)." in lines[153])
ok("l201_wilcoxon_approx", "p is the two-sided Wilcoxon signed-rank test (tie-corrected normal approximation)" in lines[200])

# 7. figures referenced and legends exist
for f in ["Fig. 1", "Fig. 2", "Fig. 3"]:
    ok("figure_referenced:" + f, f in text.split("## Figure legends")[0])
for f in ["**Fig. 1**", "**Fig. 2**", "**Fig. 3**"]:
    ok("figure_legend:" + f, f in text)
# 8. declarations
for d in ["Ethics approval", "Funding", "Competing interests", "Data availability", "Code availability",
          "Author contributions", "Use of artificial intelligence", "Reporting guideline"]:
    ok("declaration:" + d, d in text)
ok("data_repo_url", "https://github.com/wangchengxuanjunhui/eurostat-esaw-material-agent-contact-mode" in text)
ok("orcid", "0009-0002-9609-2968" in text)
ok("corresponding_email", "16263597@cumt.edu.cn" in text)
# 9. no placeholders
ok("no_placeholders", not re.search(r"TODO|FIXME|待补|待确认|XXX|\?\?\?", text))
# 10. Chinese characters only in header note (title line)
cn_lines = [i + 1 for i, l in enumerate(lines) if re.search(r"[\u4e00-\u9fff]", l)]
ok("only_first_line_chinese", cn_lines == [1], str(cn_lines[:10]))

res = {"file": str(MAN), "bytes": MAN.stat().st_size, "lines": len(lines),
       "abstract_words": words, "keywords": kw, "changed_lines": diff,
       "checks": len(checks), "passed": sum(1 for c in checks if c["pass"]),
       "failed": len(fails), "fails": fails, "detail": checks}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("checks=%d passed=%d failed=%d" % (len(checks), res["passed"], len(fails)))
for f in fails:
    print("FAIL:", f)
sys.exit(0 if not fails else 1)
