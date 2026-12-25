# -*- coding: utf-8 -*-
"""门 C 机械检查（round-013 候选 2 接触方式材料因子 · 改投《安全与环境学报》中文投稿稿 v3 单栏 Word 排版成品）：
Manuscript_zh_v3_安全与环境学报.md / Manuscript_zh_v3_安全与环境学报_投稿排版.docx /
Manuscript_zh_v3_安全与环境学报_投稿排版.pdf + STROBE_checklist_zh_v3.md，
含来源哈希、gate_text、PDF 文本层、DOCX 结构、数字对账、残留与作者字段、口径锚点核查。
只读，不修改任何稿件文件。"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat接触方式材料因子")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_material_agent\stage3")
GATE = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")

MD = ROOT / "Manuscript_zh_v3_安全与环境学报.md"
DOCX = ROOT / "Manuscript_zh_v3_安全与环境学报_投稿排版.docx"
PDF = ROOT / "Manuscript_zh_v3_安全与环境学报_投稿排版.pdf"
STROBE = ROOT / "STROBE_checklist_zh_v3.md"

EXPECTED_SHA = {
    "md": "77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b",
    "docx": "716b51f27fb493dbcb93050883014168aa7e08c45f78d5e867dd70ea96304524",
    "pdf": "3f4f637ed9654952ea479b258fac3ff0e172417799c363d124e9089f6a2fba98",
    "strobe": "36cba113fdf014142a560025d773d3b9b7acfdf46bf97ebd8628320bf2c357e5",
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---------- 0) 来源哈希 ----------
hashes = {"md": sha(MD), "docx": sha(DOCX), "pdf": sha(PDF), "strobe": sha(STROBE)}
hash_ok = {k: hashes[k] == EXPECTED_SHA[k] for k in EXPECTED_SHA}

# ---------- 1) gate_text ----------
gate_logs = {}
targets = {"md": MD, "docx": DOCX, "strobe": STROBE}
for key, target in targets.items():
    r = subprocess.run([sys.executable, str(GATE), str(target)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + ("\n" + r.stderr if r.stderr else "")
    logname = "gate_text_gateC_zh_v3_%s.txt" % key
    (SRC / logname).write_text(out, encoding="utf-8", newline="\n")
    tail = [ln for ln in out.splitlines() if ln.startswith("结论")]
    fails = [ln for ln in out.splitlines() if ln.startswith("[FAIL]")]
    warns = [ln for ln in out.splitlines() if ln.startswith("[WARN]")]
    gate_logs[key] = {"rc": r.returncode, "log": logname,
                      "verdict": tail[-1] if tail else "(no verdict line)",
                      "fails": fails, "warns": warns}

# ---------- 2) PDF 文本层 ----------
pdfdoc = pymupdf.open(PDF)
pages = [pg.get_text() for pg in pdfdoc]
page_images = [len(pg.get_images(full=True)) for pg in pdfdoc]
pdf_raw = "\n".join(pages)
(SRC / "gateC_zh_v3_pdftext.txt").write_text(pdf_raw, encoding="utf-8", newline="\n")
(SRC / "gateC_zh_v3_pdftext_by_page.json").write_text(
    json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
per = [len(x) for x in pages]
pdf_info = {
    "pages": pdfdoc.page_count,
    "chars": len(pdf_raw),
    "per_page": per,
    "page_images": page_images,
    "per_page_min": min(per),
    "per_page_max": max(per),
    "short_pages": [i + 1 for i, n in enumerate(per) if n < 300],
    "short_pages_without_image": [i + 1 for i, n in enumerate(per) if n < 300 and page_images[i] == 0],
    "blank_pages": [i + 1 for i, s in enumerate(pages) if not s.strip()],
    "page_starts": [re.sub(r"\s+", " ", p[:16]).strip() for p in pages],
    "page_numbers_1_to_10": all(p.strip().startswith(str(i + 1)) for i, p in enumerate(pages)),
}


def norm(s: str) -> str:
    return (s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
            .replace("\u00a0", " ").replace("\u2011", "-"))


pdf_n = norm(pdf_raw)
pdf_flat = re.sub(r"\s+", "", pdf_n)

# 残留扫描（v1 正文无源稿版本号类词，期望全部为 0）
residue_tokens = ["**", "##", "|", "---", "$", "\\frac", "\\times", "TODO", "FIXME",
                  "待补", "待确认", "待定", "XXX", "???", "占位", "v0.", "v1.", "draft",
                  "Manuscript_draft", "# "]
residues = {}
for tok in residue_tokens:
    c = pdf_n.count(tok)
    if c:
        residues[tok] = c
pdf_info["residues"] = residues
pdf_info["residue_ok"] = (len(residues) == 0)

author_expected = ["王呈瑄", "中国矿业大学", "安全工程学院", "16263597@cumt.edu.cn",
                   "15905213607", "ORCID", "0009-0002-9609-2968"]
pdf_info["author_fields"] = {t: pdf_n.count(t) for t in author_expected}

pdf_info["refs_present"] = all(("[%d]" % i) in pdf_n for i in range(1, 16))
pdf_info["ref_missing_markers"] = [i for i in range(1, 16) if ("[%d]" % i) not in pdf_n]
pdf_info["self_cites"] = {t: pdf_n.count(t) for t in ["李显", "李鑫", "晋良海"]}
pdf_info["self_cites_flat"] = {t: pdf_flat.count(t) for t in ["李显", "李鑫", "晋良海"]}
pdf_info["journal_name_cn"] = pdf_n.count("安全与环境学报")
pdf_info["journal_name_en"] = pdf_flat.count("JournalofSafetyandEnvironment")
pdf_info["table_titles"] = {("表%d" % i): pdf_n.count("表%d" % i) for i in range(1, 4)}
pdf_info["figure_captions"] = {("图%d" % i): pdf_n.count("图%d" % i) for i in range(1, 4)}

# ---------- 3) DOCX 文本与表 ----------
d = Document(DOCX)
doc_paras = [p.text for p in d.paragraphs]
doc_cells = []
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            if c.text.strip():
                doc_cells.append(c.text)
docx_text = "\n".join(doc_paras) + "\n" + "\n".join(doc_cells)
sect_cols = []
for sec in d.sections:
    num = sec._sectPr.xpath("./w:cols/@w:num")
    sect_cols.append(num[0] if num else "1")
docx_info = {
    "tables": len(d.tables),
    "table_rows": [len(t.rows) for t in d.tables],
    "paragraphs_nonempty": sum(1 for p in doc_paras if p.strip()),
    "chars_paras": len("\n".join(doc_paras)),
    "chars_all": len(docx_text),
    "images": len(d.inline_shapes),
    "image_sizes_emu": [[int(s.width), int(s.height)] for s in d.inline_shapes],
    "sections": len(d.sections),
    "section_cols": sect_cols,
}

# ---------- 4) 数字对账 ----------
NUM = re.compile(r"[+\-]?\d+(?:\.\d+)?%?")


def heal(s: str) -> str:
    s = norm(s)
    s = re.sub(r"-\s*\n\s*", "-", s)
    s = re.sub(r"(\d)-\s+(\d)", r"\1-\2", s)
    return s


md_text = MD.read_text(encoding="utf-8")
md_lines = md_text.splitlines()
h1 = next(i for i, l in enumerate(md_lines) if l.startswith("# "))
md_body = "\n".join(md_lines[h1:]).replace("**", "")

md_tokens = set(NUM.findall(heal(md_body)))
pdf_tokens = set(NUM.findall(heal(pdf_raw)))
docx_tokens = set(NUM.findall(heal(docx_text)))

# 式(1) 在源稿为 LaTeX `100\%`（数字 token 读作 100），在 DOCX/PDF 由 OMML 渲染为 `100%`；
# 统一把公式的 100% 归一为 100，属排版渲染形态差异而不是缺失或新增。
def unify_formula_100(tokens):
    out = set(tokens)
    if "100%" in out:
        out.discard("100%")
        out.add("100")
    return out

md_tokens = unify_formula_100(md_tokens)
pdf_tokens = unify_formula_100(pdf_tokens)
docx_tokens = unify_formula_100(docx_tokens)

missing_pdf = sorted(md_tokens - pdf_tokens)
extra_pdf = sorted(pdf_tokens - md_tokens)
missing_docx = sorted(md_tokens - docx_tokens)
extra_docx = sorted(docx_tokens - md_tokens)

# 排版新增（源稿正文无）：预期来自题名页/页脚/文末作者信息与节标题编号等，逐项列出供人工判
num_recon = {
    "md_tokens": len(md_tokens),
    "pdf_tokens": len(pdf_tokens),
    "docx_tokens": len(docx_tokens),
    "missing_in_pdf": missing_pdf,
    "extra_in_pdf": extra_pdf,
    "missing_in_docx": missing_docx,
    "extra_in_docx": extra_docx,
    # python-docx 的 paragraph.text 不读取 OMML 公式内部的 m:t，式(1)「×100%」的数字 100
    # 仅在 Word 原生公式内，需由排版核验（OMML 断言）单独确认，不视为 DOCX 缺失
    "missing_docx_only_omml_100": [t for t in missing_docx if t != "100"],
    "missing_pdf_empty": not missing_pdf,
    "missing_docx_empty": [t for t in missing_docx if t != "100"] == [],
}

# ---------- 5) 关键数值锚点（由结果 JSON 重算后到 PDF 文本层命中） ----------
R = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))

pdf_flat_n = re.sub(r"\s+", "", norm(pdf_raw))

anchors = []


def add_anchor(label, s):
    probe = re.sub(r"\s+", "", norm(s))
    anchors.append({"label": label, "probe": probe, "in_pdf": probe in pdf_flat_n})


def pct(x):
    return "%.2f%%" % x


def pp(x):
    return ("%.2f" % x) if x < 0 else ("%.2f" % x)


def f4(x):
    return "%.4f" % x


def med(x):
    return "%.2f" % x


# 5.1 样本流与完整度
sf14, sf24 = R["sample_flow"]["2014"], R["sample_flow"]["2024"]
for y, sf in [("2014", sf14), ("2024", sf24)]:
    for sev in ["D_GE4", "FAT"]:
        s = sf[sev]
        add_anchor("%s %s 完整度中位" % (y, sev), pct(s["completeness_median"] * 100))
        add_anchor("%s %s 完整度下界" % (y, sev), "%.2f" % (s["completeness_min"] * 100))
        add_anchor("%s %s 完整度上界" % (y, sev), "%.2f" % (s["completeness_max"] * 100))
        add_anchor("%s %s 门槛国家数" % (y, sev),
                   "/".join(str(s["threshold_counts"][k]) for k in ["0.8", "0.85", "0.9", "0.95"]))
        add_anchor("%s %s 主样本国家数" % (y, sev), str(s["n_main"]))
        add_anchor("%s %s valid 数" % (y, sev), str(s["n_valid"]))
        add_anchor("%s %s 零值国数" % (y, sev), str(s["n_zero_zero_report"]))

add_anchor("2024 FAT 总数范围", "25至402起")
add_anchor("2024 FAT 总数中位", "91.5起")
add_anchor("2024 FAT 门槛≥20 国家数", "11、10、10与8")
add_anchor("2014 DATA 31 国", "2014年31国")
add_anchor("2024 DATA 30 国", "30国（英国缺失）")
add_anchor("2024 英国缺失", "2024年30国（英国缺失）")
add_anchor("2014 零值国名单", "BE、DE、IS、MT、NL、NO、SE与UK")
add_anchor("2024 D_GE4 零值国名单", "BE、DE、DK、IS、MT、NL、NO与SE")
add_anchor("2024 FAT 零值国加 IE", "再加IE")
add_anchor("旗帜总数 1562", "1,562格")
add_anchor("2020 断点 29 国", "2020年29国断点")
add_anchor("低完整度 FR", "4.69%")
add_anchor("低完整度 CH", "36.95%")
add_anchor("低完整度 IT", "78.05%")
add_anchor("低完整度 LT", "80.40%")
add_anchor("低完整度 PT", "63.59%")
add_anchor("DE D_GE4 761,309", "761,309例")

# 5.2 构成（主样本），由 results_stage2.json 复算
comp = R["composition"]
key24 = ["MAT_0100", "MAT_1400", "MAT_0200", "MAT_1100", "MAT_0600"]
for cat in key24:
    c = comp["2024"]["D_GE4"]["main"]["categories"][cat]
    add_anchor("2024 D_GE4 %s 中位" % cat, pct(c["median_pp"]))
    add_anchor("2024 D_GE4 %s IQR低" % cat, pct(c["q1_pp"]))
    add_anchor("2024 D_GE4 %s IQR高" % cat, pct(c["q3_pp"]))
add_anchor("2024 D_GE4 前五合计", "69.15%")

key24f = ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_1800", "MAT_1100"]
for cat in key24f:
    c = comp["2024"]["FAT"]["main"]["categories"][cat]
    add_anchor("2024 FAT %s 中位" % cat, pct(c["median_pp"]))
    add_anchor("2024 FAT %s IQR低" % cat, pct(c["q1_pp"]))
    add_anchor("2024 FAT %s IQR高" % cat, pct(c["q3_pp"]))
add_anchor("2024 FAT 前五合计", "59.64%")

key14 = ["MAT_0100", "MAT_1400", "MAT_0200", "MAT_1100", "MAT_1000"]
for cat in key14:
    c = comp["2014"]["D_GE4"]["main"]["categories"][cat]
    add_anchor("2014 D_GE4 %s 中位" % cat, pct(c["median_pp"]))
add_anchor("2014 D_GE4 前五合计", "66.42%")

key14f = ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_1800", "MAT_0900"]
for cat in key14f:
    c = comp["2014"]["FAT"]["main"]["categories"][cat]
    add_anchor("2014 FAT %s 中位" % cat, pct(c["median_pp"]))
add_anchor("2014 FAT 前五合计", "60.62%")

for sev, cats in [("D_GE4", ["MAT_0100", "MAT_1400", "MAT_1100"]),
                  ("FAT", ["MAT_1200", "MAT_0100", "MAT_1400"])]:
    for cat in cats:
        c = comp["2024"][sev]["all_valid"]["categories"][cat]
        add_anchor("2024 all_valid %s %s 中位" % (sev, cat), pct(c["median_pp"]))

# 5.3 同国同年配对差
pm24 = R["paired_fat_minus_ge4"]["2024"]["main"]["categories"]
pm14 = R["paired_fat_minus_ge4"]["2014"]["main"]["categories"]
for cat in ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_0600", "MAT_0900", "MAT_1100", "MAT_1000",
            "MAT_2000", "MAT_0700", "MAT_1500", "MAT_1700", "MAT_1300"]:
    c = pm24[cat]
    add_anchor("2024 配对 %s 中位" % cat, med(c["median_pp"]))
    add_anchor("2024 配对 %s IQR低" % cat, med(c["q1_pp"]))
    add_anchor("2024 配对 %s IQR高" % cat, med(c["q3_pp"]))
    add_anchor("2024 配对 %s CI低" % cat, med(c["boot_ci_low_pp"]))
    add_anchor("2024 配对 %s CI高" % cat, med(c["boot_ci_high_pp"]))
    add_anchor("2024 配对 %s 正负 %d/%d" % (cat, c["n_positive"], c["n_negative"]),
               "%d/%d" % (c["n_positive"], c["n_negative"]))
    add_anchor("2024 配对 %s p" % cat, f4(c["wilcoxon_p"]))
    add_anchor("2024 配对 %s q" % cat, f4(c["bh_q_wilcoxon"]))
for cat in ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_0600", "MAT_0900", "MAT_1100", "MAT_1000",
            "MAT_2000", "MAT_0700", "MAT_1500", "MAT_1700", "MAT_1300"]:
    c = pm14[cat]
    add_anchor("2014 配对 %s 中位" % cat, med(c["median_pp"]))
    add_anchor("2014 配对 %s 正负 %d/%d" % (cat, c["n_positive"], c["n_negative"]),
               "%d/%d" % (c["n_positive"], c["n_negative"]))
    add_anchor("2014 配对 %s q" % cat, f4(c["bh_q_wilcoxon"]))
add_anchor("2024 配对国家 8", "AT、BG、CZ、ES、HU、LV、PL与RO")
add_anchor("2024 主配对 8", "2024年主配对8对")
add_anchor("2014 主配对 11", "2014年主配对11对")

av34 = R["paired_fat_minus_ge4"]["2024"]["all_valid"]["categories"]
av14 = R["paired_fat_minus_ge4"]["2014"]["all_valid"]["categories"]
for cat in ["MAT_1200", "MAT_1400", "MAT_0100", "MAT_0600"]:
    c = av34[cat]
    add_anchor("2024 all_valid 配对 %s 中位" % cat, med(c["median_pp"]))
    add_anchor("2024 all_valid 配对 %s 正数" % cat, "%d对为正" % c["n_positive"])
    c14 = av14[cat]
    add_anchor("2014 all_valid 配对 %s 中位" % cat, med(c14["median_pp"]))
f0 = R["paired_fat_minus_ge4"]["2024"]["fat0"]["categories"]
for cat in ["MAT_1200", "MAT_0100", "MAT_1400", "MAT_0600"]:
    add_anchor("2024 fat0 %s 中位" % cat, med(f0[cat]["median_pp"]))
add_anchor("2024 fat0 MAT_1200 q", f4(f0["MAT_1200"]["bh_q_wilcoxon"]))
add_anchor("2024 fat0 配对数 11", "11对陆地车辆16.97")
add_anchor("all valid 2024 配对数 21", "2024年21对")
add_anchor("all valid 2014 配对数 23", "2014年23对")

# 5.4 变化与一致性
ch = R["change_2014_2024"]
for sev, cats in [("D_GE4", ["MAT_0100"])]:
    m = ch[sev]["main"]["categories"]
    for cat in cats:
        c = m[cat]
        add_anchor("变化 %s %s 中位" % (sev, cat), med(c["median_pp"]))
        add_anchor("变化 %s %s 上升/下降" % (sev, cat), "%d升%d降" % (c["n_up"], c["n_down"]))
        add_anchor("变化 %s %s p" % (sev, cat), f4(c["wilcoxon_p"]))
        add_anchor("变化 %s %s q" % (sev, cat), f4(c["bh_q_wilcoxon"]))
# FAT 变化只报中位、升降与 q（稿件未报 p）
cfat = ch["FAT"]["main"]["categories"]["MAT_1200"]
add_anchor("变化 FAT MAT_1200 中位", med(cfat["median_pp"]))
add_anchor("变化 FAT MAT_1200 上升/下降", "%d升%d降" % (cfat["n_up"], cfat["n_down"]))
add_anchor("变化 FAT MAT_1200 q", f4(cfat["bh_q_wilcoxon"]))
# 其余变化类别稿件只报中位与升降数（MAT_1000/MAT_1100 报 q=0.2805），逐项对照
m = ch["D_GE4"]["main"]["categories"]
for cat in ["MAT_1400", "MAT_1000", "MAT_1100"]:
    c = m[cat]
    add_anchor("变化 D_GE4 %s 中位" % cat, med(c["median_pp"]))
    add_anchor("变化 D_GE4 %s 上升/下降" % cat, "%d升%d降" % (c["n_up"], c["n_down"]))
add_anchor("变化 D_GE4 MAT_1000/1100 q 均为 0.2805", "0.2805")
avchg = ch["D_GE4"]["all_valid"]["categories"]["MAT_1400"]
add_anchor("变化 all_valid D_GE4 MAT_1400 中位", med(avchg["median_pp"]))
add_anchor("变化 all_valid D_GE4 MAT_1400 q", f4(avchg["bh_q_wilcoxon"]))

# 跨年方向一致性：按两类主样本配对中位符号
def sign_of(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


same_pos = same_neg = flips = 0
flip_cats = []
for cat in R["meta"]["matagent"]:
    s24 = sign_of(pm24[cat]["median_pp"])
    s14 = sign_of(pm14[cat]["median_pp"])
    if s24 == s14 and s24 > 0:
        same_pos += 1
    elif s24 == s14 and s24 < 0:
        same_neg += 1
    else:
        flips += 1
        flip_cats.append(cat)
add_anchor("跨年同号正 %d" % same_pos, "%d类均为正" % same_pos)
add_anchor("跨年同号负 %d" % same_neg, "%d类均为负" % same_neg)
add_anchor("跨年同号合计 %d" % (same_pos + same_neg), "%d类" % (same_pos + same_neg))
add_anchor("跨年异号 MAT_0300/1800", "地下层构筑物与生物体与人异号")

# 5.5 敏感性
sens = R["sensitivity"]
thr = sens["completeness_thresholds"]
add_anchor("门槛敏感性 MAT_0100 2024 D_GE4 低端", pct(thr["0.9"]["D_GE4"]["medians_pp"]["MAT_0100"]))
add_anchor("门槛敏感性 MAT_0100 2024 D_GE4 高端", pct(thr["0.8"]["D_GE4"]["medians_pp"]["MAT_0100"]))
for k in ["0.8", "0.85", "0.9", "0.95", "all_valid"]:
    add_anchor("门槛敏感性 %s FAT MAT_1200" % k, pct(thr[k]["FAT"]["medians_pp"]["MAT_1200"]))
fatthr = sens["fat_count_thresholds"]
add_anchor("FAT门槛 0 国家数", "13、12、10、9与9")
add_anchor("FAT门槛 0 配对数", "11、10、8、7与7")
add_anchor("FAT门槛 0/10/20/30/50 配对中位",
           "、".join(med(fatthr[k]["paired_medians_pp"]["MAT_1200"]) for k in ["0", "10", "20", "30"])
           + "与" + med(fatthr["50"]["paired_medians_pp"]["MAT_1200"]))
den = sens["denominator"]
add_anchor("TOTAL 分母 2024 D_GE4 完整度中位", pct(den["D_GE4"]["completeness_of_sample_median"] * 100))
add_anchor("TOTAL 分母 2024 FAT 完整度中位", pct(den["FAT"]["completeness_of_sample_median"] * 100))
maxdiff = max(abs(den[sev]["sum21_medians_pp"][c] - den[sev]["total_medians_pp"][c])
              for sev in ["D_GE4", "FAT"] for c in R["meta"]["matagent"])
add_anchor("分母口径最大差 <0.6（复算 %.4f）" % maxdiff, "小于0.6个百分点")
eu = sens["eu27_reference"]
add_anchor("EU27 2014 D_GE4 完整度", pct(eu["2014"]["D_GE4"]["completeness"] * 100))
add_anchor("EU27 2014 FAT 完整度", pct(eu["2014"]["FAT"]["completeness"] * 100))
add_anchor("EU27 2024 D_GE4 完整度", pct(eu["2024"]["D_GE4"]["completeness"] * 100))
add_anchor("EU27 2024 FAT 完整度", pct(eu["2024"]["FAT"]["completeness"] * 100))
ann = R["annual_series"]
dge_n = [ann[str(y)]["D_GE4"]["n"] for y in range(2014, 2025)]
fat_n = [ann[str(y)]["FAT"]["n"] for y in range(2014, 2025)]
add_anchor("年度筛选 D_GE4 n 范围", "%d至%d国" % (max(dge_n), min(dge_n)))
add_anchor("年度筛选 FAT n 范围", "%d至%d国" % (max(fat_n), min(fat_n)))
flags = R["flags"]
flag_total = sum(flags[str(y)]["total"] for y in range(2014, 2025))
add_anchor("旗标合计数 %d" % flag_total, "{:,}".format(flag_total))

anchor_fail = [a for a in anchors if not a["in_pdf"]]

# ---------- 6) STROBE v1 校验结果 ----------
strobe_verify = json.loads((ROOT / "verify_strobe_zh_v3.json").read_text(encoding="utf-8"))

# ---------- 7) 检查项与结论 ----------
checks = {
    "sha_md_unchanged": hash_ok["md"],
    "sha_docx_unchanged": hash_ok["docx"],
    "sha_pdf_unchanged": hash_ok["pdf"],
    "sha_strobe_unchanged": hash_ok["strobe"],
    "gate_text_all_ok": all(v["rc"] == 0 and not v["fails"] and not v["warns"] for v in gate_logs.values()),
    "pdf_pages_10": pdf_info["pages"] == 10,
    "pdf_no_blank_or_short": not pdf_info["blank_pages"] and not pdf_info["short_pages_without_image"],
    "pdf_no_residues": pdf_info["residue_ok"],
    "pdf_refs_1_to_15": pdf_info["refs_present"],
    "pdf_self_cites_ge_2_each": all(v >= 2 for v in pdf_info["self_cites_flat"].values()),
    "pdf_journal_name_cn_ge_3": pdf_info["journal_name_cn"] >= 3,
    "pdf_journal_name_en_ge_3": pdf_info["journal_name_en"] >= 3,
    "pdf_page_numbers": pdf_info["page_numbers_1_to_10"],
    "docx_tables_3": docx_info["tables"] == 3,
    "docx_table_rows": docx_info["table_rows"] == [12, 22, 13],
    "docx_images_3": docx_info["images"] == 3,
    "docx_sections_1_col_1": docx_info["sections"] == 1 and docx_info["section_cols"] == ["1"],
    "num_pdf_missing_none": num_recon["missing_pdf_empty"],
    "num_docx_missing_none": num_recon["missing_docx_empty"],
    "anchors_all_in_pdf": not anchor_fail,
    "strobe_verify_pass": (strobe_verify.get("failures", strobe_verify.get("failed", 1)) == 0),
    "consistency_sign_counts": (same_pos == 6 and same_neg == 13 and flips == 2),
}
verdict = "PASS" if all(checks.values()) else "FAIL"

result = {
    "hashes": hashes,
    "hash_ok": hash_ok,
    "gate_text": gate_logs,
    "pdf": pdf_info,
    "docx": docx_info,
    "number_reconciliation": num_recon,
    "anchors": anchors,
    "anchor_fail": anchor_fail,
    "sign_consistency": {"positive": same_pos, "negative": same_neg, "flips": flips,
                         "flip_cats": flip_cats},
    "strobe_verify": {"total": strobe_verify.get("checks_total"),
                      "failed": strobe_verify.get("failures", strobe_verify.get("failed"))},
    "checks": checks,
    "verdict": verdict,
}
(SRC / "gateC_zh_v3_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

lines = []
lines.append("=== HASHES ===")
lines.append(json.dumps(hash_ok, ensure_ascii=False))
lines.append("=== GATE_TEXT ===")
for k, v in gate_logs.items():
    lines.append("%s rc=%s | %s | fails %d warns %d" % (k, v["rc"], v["verdict"], len(v["fails"]), len(v["warns"])))
lines.append("=== PDF ===")
lines.append("pages %s chars %s per_page %s" % (pdf_info["pages"], pdf_info["chars"], per))
lines.append("min/max %s/%s short %s blank %s" % (pdf_info["per_page_min"], pdf_info["per_page_max"], pdf_info["short_pages"], pdf_info["blank_pages"]))
lines.append("residues %s residue_ok %s" % (pdf_info["residues"], pdf_info["residue_ok"]))
lines.append("author_fields %s" % json.dumps(pdf_info["author_fields"], ensure_ascii=False))
lines.append("refs_missing %s self_cites %s self_cites_flat %s journal_cn %s journal_en %s" % (pdf_info["ref_missing_markers"], pdf_info["self_cites"], pdf_info["self_cites_flat"], pdf_info["journal_name_cn"], pdf_info["journal_name_en"]))
lines.append("tables %s figs %s" % (pdf_info["table_titles"], pdf_info["figure_captions"]))
lines.append("=== DOCX ===")
lines.append(json.dumps(docx_info, ensure_ascii=False))
lines.append("=== NUMBERS ===")
lines.append(json.dumps(num_recon, ensure_ascii=False, indent=1))
lines.append("=== ANCHORS === %d fail %d" % (len(anchors), len(anchor_fail)))
for a in anchor_fail:
    lines.append("  MISSING ANCHOR: " + json.dumps(a, ensure_ascii=False))
lines.append("=== SIGN CONSISTENCY === %s" % json.dumps(result["sign_consistency"], ensure_ascii=False))
lines.append("=== STROBE VERIFY === total %s failed %s" % (result["strobe_verify"]["total"], result["strobe_verify"]["failed"]))
lines.append("=== CHECKS ===")
for k, v in checks.items():
    lines.append(("OK   " if v else "FAIL ") + k)
lines.append("VERDICT: " + verdict)
out_txt = "\n".join(lines) + "\n"
(SRC / "gateC_zh_v3_stdout.txt").write_text(out_txt, encoding="utf-8", newline="\n")
print(out_txt)

