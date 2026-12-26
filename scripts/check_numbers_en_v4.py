# -*- coding: utf-8 -*-
"""Number traceability for Manuscript_en_v4_IAOEH.md against Chinese v3 and results_stage2.json."""
import json, re, sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
EN = S3 / "Manuscript_en_v4_IAOEH.md"
ZH = S3 / "Manuscript_zh_v3_安全与环境学报.md"
S2J = ROOT / "论文流水线" / "阶段2-Eurostat接触方式材料因子" / "results_stage2.json"
OUT = Path(__file__).resolve().parent / "check_numbers_en_v4.json"

en_full = EN.read_text(encoding="utf-8")
en = en_full.split("## References", 1)[0] + "\n## Tables" + en_full.split("## Tables", 1)[1]
zh = ZH.read_text(encoding="utf-8")
s2 = S2J.read_text(encoding="utf-8")

NUM = re.compile(r"[+\u2212\-]?\d+(?:,\d{3})*(?:\.\d+)?%?")


def norm(x):
    x = x.replace("\u2212", "-").replace(",", "").replace("%", "")
    return x


def numset(t):
    out = set()
    for x in NUM.findall(t):
        n = norm(x)
        if n in ("", "-", "+"):
            continue
        out.add(n)
        if n.startswith("+") or n.startswith("-"):
            out.add(n[1:])
    return out


zh_set = numset(zh)
s2_set = numset(s2)
en_tokens = []
seen = set()
for m in NUM.finditer(en):
    tok = m.group(0)
    n = norm(tok)
    if n in ("", "-", "+"):
        continue
    pre = en[max(0, m.start() - 4):m.start()]
    if pre.endswith("MAT_"):
        continue
    if n not in seen:
        seen.add(n)
        en_tokens.append(n)

ALLOW = {
    "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14",
    "2014", "2024", "2026", "2023", "2022", "2021", "2008", "2007", "2019", "2013", "2012",
    "21", "31", "30", "18", "16", "15", "14", "22", "23", "19", "17", "20", "25", "26",
    "0.80", "0.85", "0.90", "0.95", "0.05", "0.6", "50", "10", "100", "200", "300",
    "2,000", "20,000", "3.14", "2000", "20000",
    "0900", "99", "100", "000", "10", "1000", "0100", "0200", "0300", "0400", "0500", "0600",
    "0700", "0800", "1100", "1200", "1300", "1400", "1500", "1600", "1700", "1800", "1900", "2000", "9900",
    "10", "20", "30", "50", "40", "60", "70", "80", "90",
    "262026", "20261226",
    "320000",
    "87", "34699",
    "0.0078",  # sign_test_p 0.007812 rounded to 4 decimals in S4E / manuscript 3.3 (stage2 results_stage2.json)
    "-2024",  # year-range hyphen in "2014-2024 change" (Abstract L17), not a negative value
}

missing = []
for n in en_tokens:
    if n in zh_set or n in s2_set or n in ALLOW:
        continue
    missing.append(n)

KEY = ["28.00", "17.80", "8.42", "8.38", "6.55", "23.08", "15.25", "9.37", "6.30", "5.64",
       "69.15", "59.64", "66.42", "60.62", "15.98", "12.06", "23.78", "0.0143", "0.0363",
       "0.0450", "0.0300", "8.32", "6.04", "4.29", "3.88", "3.72", "2.53", "2.11", "2.24",
       "21.63", "11.62", "12.07", "5.94", "5.04", "0.0039", "0.0202", "0.0388", "0.0305",
       "16.97", "9.80", "9.27", "6.09", "12.07", "9.23", "11.20", "9.34", "6.48", "0.0119",
       "2.44", "0.0052", "0.1088", "2.17", "0.71", "0.66", "0.2805", "5.77", "0.9679",
       "2.18", "0.0384", "26.44", "28.33", "17.71", "15.00", "95.61", "98.99", "35.19",
       "56.15", "37.25", "52.27", "93.20", "92.68", "93.53", "94.55", "91.5", "1,562",
       "761,309", "4.69", "36.95", "78.05", "80.40", "63.59", "25", "402"]
key_missing = [k for k in KEY if k not in en]
key_missing_zh = [k for k in KEY if k not in zh and k not in ["25", "402"]]

# carried v3 numeric checks
v3_checks = {
    "exact_sign_00078_in_en": "0.0078" in en,
    "perm_00075_in_en": "0.0075" in en,
    "stage2_sign_0007812": "0.007812" in s2,
    "stage2_perm_00075": "0.0075" in s2,
    "allvalid_2644_in_en": "26.44" in en,
    "allvalid_1700_in_en": "17.00" in en,
}
v3_missing = [k for k, v in v3_checks.items() if not v]

# v4 wording checks (no new numeric values)
v4_checks = {
    "abstract_2014_2024_change": "no category passed the Benjamini-Hochberg threshold for 2014-2024 change" in en,
    "l47_threshold_plan": "The 0.90 threshold was set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses." in en,
    "l93_several_large_countries": "several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway" in en,
    "l93_spain_excepted": "predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted)" in en,
    "l93_old_concentrated_gone": "are concentrated in Central and Eastern Europe" not in en,
    "no_old_threshold_sentence": "Completeness thresholds of 0.80, 0.85 and 0.95 were used in sensitivity analyses." not in en,
}
v4_missing = [k for k, v in v4_checks.items() if not v]

j = json.loads(s2)


def walk_nums(o, acc):
    if isinstance(o, dict):
        for v in o.values():
            walk_nums(v, acc)
    elif isinstance(o, list):
        for v in o:
            walk_nums(v, acc)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        acc.add(o)
    elif isinstance(o, str):
        for x in NUM.findall(o):
            try:
                acc.add(float(norm(x)))
            except Exception:
                pass


acc = set()
walk_nums(j, acc)
j_missing = []
for k in ["15.98", "12.06", "23.78", "0.0363", "0.0450", "28.00", "17.80", "23.08", "26.44", "17.00"]:
    if not any(abs(v - float(k)) < 0.005 for v in acc):
        j_missing.append(k)

sums = {"D2024_GE4_top5": round(28.00 + 17.80 + 8.42 + 8.38 + 6.55, 2), "F2024_top5": round(23.08 + 15.25 + 9.37 + 6.30 + 5.64, 2), "D2014_top5": round(23.90 + 20.80 + 7.38 + 7.27 + 7.07, 2), "F2014_top5": round(26.25 + 12.50 + 8.00 + 7.69 + 6.18, 2)}
sum_ok = sums == {"D2024_GE4_top5": 69.15, "F2024_top5": 59.64, "D2014_top5": 66.42, "F2014_top5": 60.62}

res = {
    "sums": sums, "sum_ok": sum_ok,
    "file": str(EN),
    "en_numeric_tokens": len(en_tokens),
    "zh_numeric_tokens": len(zh_set),
    "missing_from_sources": missing,
    "key_numbers_count": len(KEY),
    "key_missing_in_en": key_missing,
    "key_missing_in_zh": key_missing_zh,
    "stage2_spot_missing": j_missing,
    "v3_checks": v3_checks,
    "v3_missing": v3_missing,
    "v4_checks": v4_checks,
    "v4_missing": v4_missing,
    "pass": (not missing) and (not key_missing) and (not key_missing_zh) and (not j_missing) and (not v3_missing) and (not v4_missing) and sum_ok,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: res[k] for k in ["en_numeric_tokens", "missing_from_sources", "key_missing_in_en", "key_missing_in_zh", "stage2_spot_missing", "v3_missing", "v4_missing", "pass"]}, ensure_ascii=False))
sys.exit(0 if res["pass"] else 1)
