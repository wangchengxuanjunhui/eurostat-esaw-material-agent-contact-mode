# -*- coding: utf-8 -*-
"""Build Manuscript_en_v4_IAOEH.md from v3: implement the remaining Gate B en_v3 P2 items
(abstract 2014-2024 change wording, eight-pair regional concentration wording, non-exhaustive
exclusion list, and the analysis-plan basis of the 0.90 completeness threshold)."""
import hashlib
import json
import re
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
V3 = S3 / "Manuscript_en_v3_IAOEH.md"
V4 = S3 / "Manuscript_en_v4_IAOEH.md"
OUT = Path(__file__).resolve().parent / "manuscript_en_v4_meta.json"

old = V3.read_text(encoding="utf-8")
new = old


def rep(old_s, new_s, count=1):
    global new
    assert new.count(old_s) == count, (old_s[:120], new.count(old_s))
    new = new.replace(old_s, new_s)


# L1 version note v3 -> v4
rep(
    "> 英文投稿稿 v3（拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）",
    "> 英文投稿稿 v4（拟投 International Archives of Occupational and Environmental Health，Springer，Original Article）",
)

# L17 abstract Results: disambiguate "change" as 2014-2024 change
rep(
    "In 2014, 11 pairs were directionally consistent, and no category passed the Benjamini-Hochberg threshold for change.",
    "In 2014, 11 pairs were directionally consistent, and no category passed the Benjamini-Hochberg threshold for 2014-2024 change.",
)

# L47 Methods 2.2: state the analysis-plan basis of the 0.90 primary threshold
rep(
    "Country-years with a decomposition completeness of at least 0.90 and no status flag entered the main sample. The FAT main sample additionally required a TOTAL of at least 20 accidents. Completeness thresholds of 0.80, 0.85 and 0.95 were used in sensitivity analyses. Within-country-year pairing",
    "Country-years with a decomposition completeness of at least 0.90 and no status flag entered the main sample. The 0.90 threshold was set in the analysis plan as the primary cut-off, with 0.80, 0.85 and 0.95 examined in sensitivity analyses. The FAT main sample additionally required a TOTAL of at least 20 accidents. Within-country-year pairing",
)

# L93 limitations: non-exhaustive exclusion list (several large countries, including ...)
rep(
    "and the main sample excludes Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, so results cannot be extrapolated to Europe as a whole.",
    "and the main sample excludes several large countries, including Germany, France, Italy, the Netherlands, Sweden, Denmark and Norway, so results cannot be extrapolated to Europe as a whole.",
)

# L93 limitations: eight paired countries are predominantly Central and Eastern European (seven of eight, Spain excepted)
rep(
    "The eight countries in the 2024 paired sample (AT, BG, CZ, ES, HU, LV, PL and RO) are concentrated in Central and Eastern Europe, and their recording and coding systems may be more similar to one another than to those of the excluded countries.",
    "The eight countries in the 2024 paired sample (AT, BG, CZ, ES, HU, LV, PL and RO) are predominantly in Central and Eastern Europe (seven of the eight, with Spain excepted), and their recording and coding systems may be more similar to one another than to those of the excluded countries.",
)

assert new != old
V4.write_text(new, encoding="utf-8", newline="\n")

raw = V4.read_bytes()
text = raw.decode("utf-8")
lines = text.splitlines()
ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(lines[12:19]))
ab_words = len(ab.split())
old_ab = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", " ".join(old.splitlines()[12:19]))
old_words = len(old_ab.split())
assert ab_words <= 300, ab_words

diff = [i + 1 for i, (a, b) in enumerate(zip(lines, old.splitlines())) if a != b]
assert len(lines) == len(old.splitlines()) == 218

meta = {
    "file": str(V4),
    "lines": len(lines),
    "chars": len(text),
    "nonws": len(re.sub(r"\s", "", text)),
    "bytes": len(raw),
    "sha256": hashlib.sha256(raw).hexdigest(),
    "abstract_words": ab_words,
    "abstract_words_v3": old_words,
    "changed_lines": diff,
    "line1": lines[0],
    "line17": lines[16],
    "line47": lines[46],
    "line93": lines[92],
}
OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in meta.items() if not k.startswith("line")}, ensure_ascii=False))
print("abstract_words=%d (v3=%d) changed_lines=%s" % (ab_words, old_words, diff))
