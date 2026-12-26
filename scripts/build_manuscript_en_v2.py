# -*- coding: utf-8 -*-
"""Build Manuscript_en_v2_IAOEH.md from v1: add cross-sectional design term to Abstract Methods (STROBE 1a)."""
import hashlib
import json
import re
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
V1 = S3 / "Manuscript_en_v1_IAOEH.md"
V2 = S3 / "Manuscript_en_v2_IAOEH.md"
OUT = Path(__file__).resolve().parent / "manuscript_en_v2_meta.json"

old = V1.read_text(encoding="utf-8")
new = old

OLD_L1 = "> 英文投稿稿 v1（原拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）"
NEW_L1 = "> 英文投稿稿 v2（拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）"
assert new.count(OLD_L1) == 1, new.count(OLD_L1)
new = new.replace(OLD_L1, NEW_L1, 1)

OLD_M = "**Methods:** Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) used the sum of the 21 categories as denominator. Country-years"
NEW_M = "**Methods:** This descriptive cross-sectional comparison used two cross-sections (2014 and 2024) and Eurostat ESAW table hsw_ph3_09 (DOI: 10.2908/HSW_PH3_09) with the sum of the 21 categories as denominator. Country-years"
assert new.count(OLD_M) == 1, new.count(OLD_M)
new = new.replace(OLD_M, NEW_M, 1)

assert new != old
V2.write_text(new, encoding="utf-8", newline="\n")

raw = V2.read_bytes()
text = raw.decode("utf-8")
lines = text.splitlines()
ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(lines[12:19]))
ab_words = len(ab.split())
old_ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(old.splitlines()[12:19]))
old_words = len(old_ab.split())

meta = {
    "file": str(V2),
    "lines": len(lines),
    "chars": len(text),
    "nonws": len(re.sub(r"\s", "", text)),
    "bytes": len(raw),
    "sha256": hashlib.sha256(raw).hexdigest(),
    "abstract_words": ab_words,
    "abstract_words_v1": old_words,
    "line1": lines[0],
    "line15": lines[14],
}
OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in meta.items() if k not in ("line1", "line15")}, ensure_ascii=False))
