# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v3_安全与环境学报.md from v2, fixing gate B v2 P1 items
(P1-1 country count 2024=30, P1-2 sex/age/industry stratification wording,
P1-3 narrow directional-consistency claim to 19/21 categories, P2-2 soften extension claim)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ST3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
V2 = ST3 / "Manuscript_zh_v2_安全与环境学报.md"
V3 = ST3 / "Manuscript_zh_v3_安全与环境学报.md"

t = V2.read_text(encoding="utf-8")
orig_lines = t.splitlines()

REPL = []
REPL.append(("> 中文投稿稿 v2（《安全与环境学报》）", "> 中文投稿稿 v3（《安全与环境学报》）"))

# --- P1-3: narrow direction claim in zh abstract to 19/21 ---
REPL.append((
    "【结论】主样本完整分解国家间两个横断面严重度梯度方向一致，国家集合不完全相同，",
    "【结论】主样本完整分解国家间两个横断面21类中19类方向一致，国家集合不完全相同，",
))

# --- P1-3: narrow direction claim in en abstract to 19 of 21 categories ---
REPL.append((
    "**Conclusions:** In main-sample countries with complete decomposition, the severity gradient was directionally consistent between the 2014 and 2024 cross-sections",
    "**Conclusions:** In main-sample countries with complete decomposition, the severity gradient was directionally consistent for 19 of the 21 categories between the 2014 and 2024 cross-sections",
))

# --- P1-1: intro 2024 has 30 countries ---
REPL.append((
    "本文使用该表描述2014与2024年31国记录的致死与非致死职业事故材料因子构成",
    "本文使用该表描述2014年31国与2024年30国记录的致死与非致死职业事故材料因子构成",
))

# --- P1-1: 2.2 country counts ---
REPL.append((
    "2014与2024年31国两严重度均无状态旗标",
    "2014年31国与2024年30国两严重度均无状态旗标",
))

# --- P1-2: source table contains sex/age/industry; analysis used TOTAL only ---
REPL.append((
    "零值国德国D_GE4仍达761,309例。数据不含行业、年龄与性别分层。",
    "零值国德国D_GE4仍达761,309例。源表含性别、年龄与行业分层，本文仅取TOTAL汇总。",
))

# --- discussion opening: direction 异同 instead of direction claim ---
REPL.append((
    "本研究基于Eurostat ESAW表hsw_ph3_09的2014与2024年数据，描述21类材料因子构成与严重度梯度在两个横断面间的方向一致性。",
    "基于Eurostat ESAW表hsw_ph3_09的2014与2024年数据，描述21类材料因子构成与严重度梯度在两个横断面间的方向异同。",
))

# --- P2-2: soften extension claim ---
REPL.append((
    "本文将其扩展到统一口径与同国同年配对差。",
    "本文提供跨国同国同年配对比较。",
))

# --- trim discussion china practice examples ---
REPL.append((
    "例如编制构成表时，表注给出分母定义与有效报告单位数，未上报单列而不并入零值。同地区比较不同严重度或年度时，先核对报告单位集合，再作同单位配对并附完整性指标。",
    "例如构成表表注给出分母定义与有效报告单位数，未上报单列而不并入零值。同地区比较严重度或年度时，先核对报告单位集合，再作同单位配对并附完整性指标。",
))

# --- trim time comparison disclaimer ---
REPL.append((
    "两期仅作方向比较，不表示稳定不变。",
    "两期仅作方向比较。",
))

# --- P1-2: limitations wording ---
REPL.append((
    "数据不含行业、年龄与性别分层，主样本不含德国、法国、意大利、荷兰、瑞典、丹麦与挪威，不能外推到欧洲整体。",
    "本文未纳入性别、年龄与行业分层，主样本不含德国、法国、意大利、荷兰、瑞典、丹麦与挪威，不能外推到欧洲整体。",
))

# --- trim methods S4 sentence (redundant with previous sentence) ---
REPL.append((
    "2024与2014年主配对仅8对与11对，精确符号与置换检验及全部21类见补充表S4。",
    "2024与2014年主配对仅8对与11对，全部21类见补充表S4。",
))

# --- P1-3: narrow conclusion direction to listed categories ---
REPL.append((
    "方向在2014与2024年一致，同国跨年变化无类别通过BH校正。",
    "所列类别方向在2014与2024年一致，同国跨年变化无类别通过BH校正。",
))

# --- P1-1: conclusion country-year attribution explicit ---
REPL.append((
    "基于Eurostat ESAW表hsw_ph3_09，2014与2024年31国与30国记录的21类接触方式材料因子呈现构成与严重度梯度。",
    "基于Eurostat ESAW表hsw_ph3_09，2014年31国与2024年30国记录的21类接触方式材料因子呈现构成与严重度梯度。",
))

v3 = t
for old, new in REPL:
    c = v3.count(old)
    if c != 1:
        print("REPL FAIL count=", c, "old[:70]=", old[:70])
        sys.exit(1)
    v3 = v3.replace(old, new)


def wl(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s)) + len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", s))


lines = v3.splitlines()
ab = re.search(r"## 摘要\n\n(.+?)\n\n\*\*关键词：\*\*", v3, re.S).group(1)
en = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", v3, re.S).group(1)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9\-−.'()/%]*", re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", " ", en)))
print("lines", len(lines), "orig_lines", len(orig_lines))
print("bytes", len(v3.encode("utf-8")), "chars", len(v3), "nonws", len(re.sub(r"\s", "", v3)))
print("sha256", hashlib.sha256(v3.encode("utf-8")).hexdigest())
print("wordlike", wl(v3), "han", len(re.findall(r"[\u4e00-\u9fff]", v3)), "tokens", len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", v3)))
print("zh_abstract wordlike", wl(ab), "han", len(re.findall(r"[\u4e00-\u9fff]", ab)), "tokens", len(re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", ab)))
print("en_abstract words", en_words)
for i, (a, b) in enumerate(zip(orig_lines, lines), 1):
    d = wl(b) - wl(a)
    if d:
        print(" delta", i, f"{wl(a)}->{wl(b)} ({d:+d})")
print("checks: quotes", v3.count("“"), "dash", v3.count("——"), "semi", v3.count("；"), "ell", v3.count("……"))

if "--write" in sys.argv:
    V3.write_text(v3, encoding="utf-8", newline="\n")
    raw = V3.read_bytes()
    info = {
        "source": str(V2),
        "source_sha256": hashlib.sha256(V2.read_bytes()).hexdigest(),
        "output": str(V3),
        "output_sha256": hashlib.sha256(raw).hexdigest(),
        "lines": len(lines),
        "bytes": len(raw),
        "chars": len(v3),
        "nonws": len(re.sub(r"\s", "", v3)),
        "wordlike": wl(v3),
        "zh_abstract_wordlike": wl(ab),
        "zh_abstract_han": len(re.findall(r"[\u4e00-\u9fff]", ab)),
        "en_abstract_words": en_words,
        "replacements": len(REPL),
    }
    (SRC / "build_manuscript_zh_v3_check.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print("WROTE", V3, info["output_sha256"])
