# -*- coding: utf-8 -*-
"""核验 Manuscript_zh_v3_安全与环境学报_投稿排版.docx / .pdf 与 Manuscript_zh_v3_安全与环境学报.md 的排版一致性。"""
import re, json, hashlib, sys, zipfile
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
MD = ROOT / "Manuscript_zh_v3_安全与环境学报.md"
DOCX = ROOT / "Manuscript_zh_v3_安全与环境学报_投稿排版.docx"
PDF = ROOT / "Manuscript_zh_v3_安全与环境学报_投稿排版.pdf"
OUT_JSON = SRC / "verify_zh_aqhj_layout_v3.json"
FIGZ = ROOT / "figures"

MD_SHA_EXPECT = "77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b"
EN_TITLE = ("Composition and severity gradient of material agents of contact mode "
            "in European occupational accidents")

md_bytes = MD.read_bytes()
md_sha = hashlib.sha256(md_bytes).hexdigest()
md_lines = md_bytes.decode("utf-8").splitlines()

d = Document(DOCX)
doc_text = "\n".join(p.text for p in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        doc_text += "\n" + "\t".join(c.text for c in row.cells)
doc_norm = re.sub(r"\s+", "", doc_text)

pdf = pymupdf.open(PDF)
pdf_pages = pdf.page_count
pdf_text = "\n".join(pg.get_text() for pg in pdf)


def body_text_blocks(pg):
    """只取版心内文本块（剔除页脚页码与页眉），避免页码插入正文导致误判。"""
    out = []
    for b in pg.get_text("blocks"):
        if b[6] != 0:
            continue
        x0, y0, x1, y1 = b[:4]
        if y1 > 780 or y0 < 60:
            continue
        out.append(b[4])
    return out


pdf_body_text = "\n".join(t for pg in pdf for t in body_text_blocks(pg))
pdf_norm = re.sub(r"\s+", "", pdf_body_text)

checks = []
def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL:", name, detail)

# 1) manuscript unchanged
chk("md_sha_unchanged", md_sha == MD_SHA_EXPECT, md_sha)
chk("md_lines_240", len(md_lines) == 240, len(md_lines))

# 2) layout / page geometry
chk("pdf_pages_8_to_14", 8 <= pdf_pages <= 14, pdf_pages)
chk("sections_1", len(d.sections) == 1, len(d.sections))
cols = [s._sectPr.xpath("./w:cols/@w:num") or ["1"] for s in d.sections]
chk("section_single_column", cols == [["1"]], cols)
s0 = d.sections[0]
chk("a4_page", abs(s0.page_width.cm - 21.0) < 0.01 and abs(s0.page_height.cm - 29.7) < 0.01)
chk("margins_2.5cm", all(abs(x.cm - 2.5) < 0.01 for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]),
    [round(x.cm, 2) for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]])

# 3) title block
title = md_lines[2][2:].strip()
chk("title_22_cjk", len(re.findall(r"[\u4e00-\u9fff]", title)) == 22, len(re.findall(r"[\u4e00-\u9fff]", title)))
chk("title_le_25_chars", len(title) <= 25, len(title))
chk("title_in_docx", title in doc_text)
chk("english_title_in_docx", EN_TITLE in doc_text)
chk("english_title_in_pdf", re.sub(r"\s+", "", EN_TITLE) in pdf_norm)
chk("author_present", "王呈瑄" in doc_text and "WANG Chengxuan" in doc_text)
chk("affiliation_present", "中国矿业大学 安全工程学院，江苏 徐州 221116" in doc_text
    and "China University of Mining and Technology" in doc_text)
chk("corresponding_present", "通信作者" in doc_text and "16263597@cumt.edu.cn" in doc_text
    and "0009-0002-9609-2968" in doc_text and "15905213607" in doc_text)
chk("cn_classification", "中图分类号：X928" in doc_norm and "文献标志码：A" in doc_norm)

# 4) Chinese abstract / keywords
abs_zh = md_lines[16].strip()
chk("zh_abstract_present", abs_zh[:50] in doc_text and abs_zh[-50:] in doc_text)
chk("zh_abstract_4labels", all(x in doc_text for x in ["【目的】", "【方法】", "【结果】", "【结论】"]))
zh_wordlike = len(re.findall(r"[\u4e00-\u9fff]", abs_zh)) + len(re.findall(r"[A-Za-z0-9]+(?:[.%][0-9]+)?", abs_zh))
chk("zh_abstract_wordlike_le_300", zh_wordlike <= 300, zh_wordlike)
kw_zh = md_lines[18].replace("**关键词：**", "").strip()
kw_zh_list = [x for x in re.split(r"[，；]", kw_zh) if x.strip()]
chk("zh_keywords_6", len(kw_zh_list) == 6, kw_zh)
chk("zh_keywords_first_safety_engineering", kw_zh_list[0] == "安全工程", kw_zh_list[0])
chk("zh_keywords_in_docx", all(x.strip() in doc_text for x in kw_zh_list))

# 5) English abstract / keywords
en_abs = md_lines[22].strip().replace("**", "")
chk("en_abstract_4labels", all(x in doc_text for x in ["Purpose:", "Methods:", "Results:", "Conclusions:"]))
chk("en_abstract_present", en_abs[:60] in doc_text and en_abs[-60:] in doc_text)
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.=%]*", en_abs))
chk("en_abstract_ge_300_words", en_words >= 300, en_words)
en_kw = md_lines[24].replace("**Keywords:**", "").strip()
en_kw_list = [x for x in en_kw.split(";") if x.strip()]
chk("en_keywords_6", len(en_kw_list) == 6, en_kw)
chk("en_keywords_first_safety_engineering", en_kw_list[0] == "Safety engineering", en_kw_list[0])
chk("en_keywords_in_docx", all(x.strip() in doc_text for x in en_kw_list))

# 6) body paragraphs complete (from ## 1 引言 to before ## 参考文献)
body_start = next(i for i, l in enumerate(md_lines) if l.startswith("## 1 "))
refs_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 参考文献")
refs_end = next(i for i, l in enumerate(md_lines) if l.strip() == "## 表")
body_lines = md_lines[body_start:refs_start]
missing = []
skipped = []
for s in body_lines:
    s = s.strip()
    if not s:
        continue
    if s.startswith("## ") or s.startswith("### "):
        skipped.append(s)
        continue
    if s == "$$" or s.startswith("\\"):
        continue
    t = s.replace("**", "")
    tn = re.sub(r"\s+", "", t)
    if tn and tn not in doc_norm:
        missing.append(t[:80])
chk("all_body_paragraphs_present", len(missing) == 0, missing[:5])

# 7) headings
headings = [s.strip()[3:].strip() for s in body_lines if s.strip().startswith("## ")] + \
           [s.strip()[4:].strip() for s in body_lines if s.strip().startswith("### ")]
for h in headings:
    chk("heading:" + h, re.sub(r"\s+", "", h) in doc_norm, h)
chk("headings_count_14", len(headings) == 14, len(headings))

# 8) OMML formula
xml = d.element.xml
chk("omml_formula_present", "<m:oMath" in xml or xml.count("oMath") >= 1, xml.count("oMath"))
chk("omml_contains_share", "Share" in xml and "<m:f>" in xml)
chk("no_linear_latex_residue", "\\frac" not in doc_text and "Share_{m}" not in doc_text)
chk("formula_label_eq1", "式(1)" in doc_text and "(1)" in doc_text)

# 9) superscript citations
CITE_RE = re.compile(r"\[\d+(?:\s*[,\-–]\s*\d+)*\]")
expected_cites = 0
for s in body_lines:
    s = s.strip()
    if not s or s.startswith("## ") or s.startswith("### ") or s == "$$" or s.startswith("\\"):
        continue
    if s.startswith("|"):
        continue
    expected_cites += len(CITE_RE.findall(s))
sup_cites = 0
for p in d.paragraphs:
    for r in p.runs:
        if r.font.superscript and re.fullmatch(r"\[\d+(?:\s*[,\-–]\s*\d+)*\]", r.text or ""):
            sup_cites += 1
chk("superscript_citation_runs_ge_20", sup_cites >= 20, sup_cites)
chk("superscript_citation_runs_match_md", sup_cites == expected_cites, (sup_cites, expected_cites))

# 10) references
ref_lines = [l.strip() for l in md_lines[refs_start:refs_end] if l.strip().startswith("[")]
chk("refs_15", len(ref_lines) == 15, len(ref_lines))
refs_missing = [r[:40] for r in ref_lines if re.sub(r"\s+", "", r) not in doc_norm]
chk("all_refs_in_docx", len(refs_missing) == 0, refs_missing[:3])
chk("refs_numbering_1_to_15", [int(re.match(r"\[(\d+)\]", r).group(1)) for r in ref_lines] == list(range(1, 16)))
zh_ref_extra = [l.strip() for l in md_lines[refs_start:refs_end]
                if l.strip() and not l.strip().startswith("[") and l.strip()[:2].isupper()]
chk("zh_refs_english_lines_3", len(zh_ref_extra) == 3, len(zh_ref_extra))
chk("zh_refs_english_present", all(re.sub(r"\s+", "", x) in doc_norm for x in zh_ref_extra))
chk("zh_refs_selfcite_en_3", doc_norm.count("JournalofSafetyandEnvironment") == 3,
    doc_norm.count("JournalofSafetyandEnvironment"))
chk("zh_refs_selfcite_zh_3", doc_norm.count("安全与环境学报") == 3, doc_norm.count("安全与环境学报"))
chk("cn_refs_present", all(x in doc_text for x in ["李显", "李鑫", "晋良海"]))

# 11) tables structure
chk("tables_3", len(d.tables) == 3, len(d.tables))
chk("table_rows_pattern", [len(t.rows) for t in d.tables] == [12, 22, 13],
    [len(t.rows) for t in d.tables])
chk("tables_have_content", all(len(t.rows) > 1 and all(any(c.text.strip() for c in r.cells) for r in t.rows) for t in d.tables))


def md_tables():
    """从 md 解析三张表的二维单元格（与文档表顺序一致）。"""
    out = []
    i = next(k for k, l in enumerate(md_lines) if l.strip() == "## 表")
    end = next(k for k, l in enumerate(md_lines) if l.strip() == "## 图注")
    while i < end:
        if md_lines[i].strip().startswith("|"):
            rows = []
            j = i
            while j < end and md_lines[j].strip().startswith("|"):
                raw = md_lines[j].strip()
                cells = [c.strip() for c in raw.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
                    rows.append(cells)
                j += 1
            out.append(rows)
            i = j
        else:
            i += 1
    return out


mdt = md_tables()
chk("md_tables_3", len(mdt) == 3, len(mdt))
for ti, (mt, dt) in enumerate(zip(mdt, d.tables)):
    same = len(mt) == len(dt.rows) and all(
        len(mr) == len(dr.cells) and all(
            re.sub(r"\s+", "", mc) == re.sub(r"\s+", "", dc.text) for mc, dc in zip(mr, dr.cells))
        for mr, dr in zip(mt, dt.rows))
    chk(f"table{ti+1}_cells_match_md", same, ti + 1)

t1, t2, t3 = d.tables
row_valid = next(r for r in t1.rows if r.cells[0].text.startswith("D_GE4 valid"))
chk("t1_valid_row", row_valid.cells[1].text == "23" and row_valid.cells[2].text == "22", "|".join(c.text for c in row_valid.cells))
row_fat = next(r for r in t1.rows if r.cells[0].text.startswith("门槛0.80/0.85/0.90/0.95的FAT"))
chk("t1_fat_threshold_row", row_fat.cells[1].text == "16/16/15/9" and row_fat.cells[2].text == "14/13/13/10", "|".join(c.text for c in row_fat.cells))
row_pair = next(r for r in t1.rows if "同国同年主配对数" in r.cells[0].text)
chk("t1_pair_row", row_pair.cells[1].text == "11" and row_pair.cells[2].text == "8", "|".join(c.text for c in row_pair.cells))
row1200 = next(r for r in t2.rows if r.cells[0].text.startswith("MAT_1200"))
chk("t2_row1200_values", all(x in "|".join(c.text for c in row1200.cells) for x in ["5.91（3.43至8.13）", "5.12（2.98至7.09）", "26.25（18.75至32.00）", "23.08（18.68至25.70）"]), "|".join(c.text for c in row1200.cells))
row0100 = next(r for r in t2.rows if r.cells[0].text.startswith("MAT_0100"))
chk("t2_row0100_values", all(x in "|".join(c.text for c in row0100.cells) for x in ["23.90（18.08至27.08）", "28.00（21.16至28.89）", "12.50（6.84至23.72）", "15.25（13.30至26.70）"]), "|".join(c.text for c in row0100.cells))
row1400 = next(r for r in t2.rows if r.cells[0].text.startswith("MAT_1400"))
chk("t2_row1400_values", all(x in "|".join(c.text for c in row1400.cells) for x in ["20.80（18.19至22.11）", "17.80（15.89至20.66）", "8.00（7.69至10.81）", "9.37（6.61至12.90）"]), "|".join(c.text for c in row1400.cells))
row3a = next(r for r in t3.rows if r.cells[0].text.startswith("MAT_1200"))
chk("t3_row1200_values", all(x in "|".join(c.text for c in row3a.cells) for x in ["15.98（14.06至20.04）", "8/0", "12.06至23.78", "0.0143", "0.0363", "21.63", "11/0", "0.0202"]), "|".join(c.text for c in row3a.cells))
row3b = next(r for r in t3.rows if r.cells[0].text.startswith("MAT_0100"))
chk("t3_row0100_values", all(x in "|".join(c.text for c in row3b.cells) for x in ["−12.17（−15.54至−5.82）", "1/7", "−15.67至−0.89", "0.0300", "0.0450", "−11.62", "3/8", "0.0388"]), "|".join(c.text for c in row3b.cells))


def three_line_ok(t):
    tblPr = t._tbl.tblPr
    tb = tblPr.find(qn("w:tblBorders"))
    if tb is None:
        return False
    for edge, val in [("top", "single"), ("bottom", "single"), ("insideH", "none"), ("insideV", "none"),
                      ("left", "none"), ("right", "none")]:
        el = tb.find(qn("w:" + edge))
        if el is None or el.get(qn("w:val")) != val:
            return False
    for cell in t.rows[0].cells:
        tcPr = cell._tc.find(qn("w:tcPr"))
        tcb = tcPr.find(qn("w:tcBorders")) if tcPr is not None else None
        if tcb is None or tcb.find(qn("w:bottom")) is None or tcb.find(qn("w:bottom")).get(qn("w:val")) != "single":
            return False
    return True
chk("tables_three_line_all", all(three_line_ok(t) for t in d.tables))
cell_sizes = set()
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.text.strip():
                        cell_sizes.add(round(r.font.size.pt, 2) if r.font.size else None)
chk("table_cell_font_8pt", cell_sizes == {8.0}, sorted(x for x in cell_sizes if x is not None))
hdr_ok = all(t.rows[0]._tr.trPr is not None and t.rows[0]._tr.trPr.find(qn("w:tblHeader")) is not None for t in d.tables)
chk("table_header_repeat", hdr_ok)
cant_ok = all(row._tr.trPr is not None and row._tr.trPr.find(qn("w:cantSplit")) is not None for t in d.tables for row in t.rows)
chk("table_rows_cant_split", cant_ok)
tbl_widths = []
for t in d.tables:
    grid = t._tbl.find(qn("w:tblGrid"))
    w_sum = sum(int(gc.get(qn("w:w"))) for gc in grid.findall(qn("w:gridCol"))) / 567.0
    tbl_widths.append(round(w_sum, 2))
chk("table_total_width_le_16cm", all(w <= 16.05 for w in tbl_widths), tbl_widths)

# 12) figures
chk("images_3", len(d.inline_shapes) == 3, len(d.inline_shapes))
img_widths = [round(sh.width.cm, 2) for sh in d.inline_shapes]
chk("images_width_15.0cm", all(abs(w - 15.0) < 0.05 for w in img_widths), img_widths)
img_heights = [round(sh.height.cm, 2) for sh in d.inline_shapes]
chk("image_heights_ratio", abs(img_heights[0] - 12.77) < 0.1 and abs(img_heights[1] - 10.56) < 0.1 and abs(img_heights[2] - 10.56) < 0.1, img_heights)
src_names = ["Figure1_completeness.png", "Figure2_2024_composition.png", "Figure3_paired_difference.png"]
src_hashes = {hashlib.sha256((FIGZ / f).read_bytes()).hexdigest() for f in src_names}
with zipfile.ZipFile(DOCX) as z:
    media = [n for n in z.namelist() if n.startswith("word/media/")]
    media_hashes = {hashlib.sha256(z.read(n)).hexdigest() for n in media}
chk("media_3_files", len(media) == 3, media)
chk("media_match_source_png", media_hashes == src_hashes, len(media_hashes & src_hashes))

fig_caps = {}
supp_start = next(i for i, l in enumerate(md_lines) if l.strip() == "## 补充材料")
for s in md_lines[supp_start - 20:supp_start]:
    m = re.match(r"\*\*(图|Figure)\s*(\d+)\*\*\s*(.*)", s.strip())
    if m:
        fig_caps.setdefault(int(m.group(2)), {})["zh" if m.group(1) == "图" else "en"] = s.strip().replace("**", "")
for n in (1, 2, 3):
    chk(f"fig_caption_zh_{n}", re.sub(r"\s+", "", fig_caps[n]["zh"]) in doc_norm)
    chk(f"fig_caption_en_{n}", re.sub(r"\s+", "", fig_caps[n]["en"]) in doc_norm)
    chk(f"fig_caption_pair_{n}", f"图{n}" in doc_text and f"Figure {n}" in doc_text)
chk("fig_sources_mentioned", all(x in doc_norm for x in ["Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv"]))

# 13) declarations / supplementary / author info
decl_labels = ["伦理声明：", "数据与代码可用性：", "利益冲突声明与基金项目：", "作者贡献：", "AI使用声明：", "报告规范："]
for lab in decl_labels:
    chk("decl:" + lab, lab in doc_text)
chk("repo_statement_in_docx", "公开仓库" in doc_text)
supp_lines = [s.strip()[2:].strip() for s in md_lines[supp_start:] if s.strip().startswith("- ")]
chk("supp_items_6", len(supp_lines) == 6, len(supp_lines))
chk("supp_items_present", all(re.sub(r"\s+", "", x) in doc_norm for x in supp_lines))
for txt in ["收稿日期：2026-12-26", "基金项目：无", "作者简介：王呈瑄", "通信作者：王呈瑄",
            "通信地址：江苏省徐州市大学路1号中国矿业大学安全工程学院（221116）", "电话：15905213607"]:
    chk("author_info:" + txt, txt in doc_text)

# 14) markdown artifacts
chk("no_md_artifacts", all(x not in doc_text for x in ["**", "## ", "$$", "|---", "`"]))
chk("no_todo_placeholders", all(x not in doc_text for x in ["TODO", "待补", "???", "TBD"]))

# 15) PDF text sanity
chk("pdf_title_page1", re.sub(r"\s+", "", title) in re.sub(r"\s+", "", pdf[0].get_text()))
chk("pdf_tables_present", all(x in pdf_norm for x in ["表1", "表2", "表3"]))
chk("pdf_figures_present", "图3" in pdf_norm and "Figure3" in pdf_norm)
chk("pdf_author_info_present", "作者简介" in pdf_norm and "收稿日期" in pdf_norm)
chk("pdf_no_todo", all(x not in pdf_text for x in ["TODO", "待补", "???", "TBD"]))
page_text_lens = [len(re.sub(r"\s+", "", pg.get_text())) for pg in pdf]
page_has_content = [(n > 150 or len(pg.get_images()) > 0) for n, pg in zip(page_text_lens, pdf)]
chk("pdf_all_pages_have_content", all(page_has_content), page_text_lens)
body_missing_pdf = []
for s in body_lines:
    s = s.strip()
    if not s or s.startswith("## ") or s.startswith("### ") or s == "$$" or s.startswith("\\"):
        continue
    tn = re.sub(r"\s+", "", s.replace("**", ""))
    if tn and tn not in pdf_norm:
        body_missing_pdf.append(tn[:80])
chk("all_body_paragraphs_in_pdf", len(body_missing_pdf) == 0, body_missing_pdf[:3])
chk("pdf_total_images_3", sum(len(pg.get_images()) for pg in pdf) == 3,
    sum(len(pg.get_images()) for pg in pdf))
chk("pdf_page_numbers_1_to_n", all(
    re.search(r"^\s*%d\s*$" % (k + 1), pg.get_text(), re.M) for k, pg in enumerate(pdf)))

n_fail = sum(1 for c in checks if not c["ok"])
summary = {
    "checks": len(checks),
    "failed": n_fail,
    "pass": n_fail == 0,
    "pdf_pages": pdf_pages,
    "docx_bytes": DOCX.stat().st_size,
    "pdf_bytes": PDF.stat().st_size,
    "md_sha256": md_sha,
    "docx_sha256": hashlib.sha256(DOCX.read_bytes()).hexdigest(),
    "pdf_sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
    "checks_detail": checks,
}
OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in summary.items() if k != "checks_detail"}, ensure_ascii=False))
for c in checks:
    if not c["ok"]:
        print("FAILED:", c["name"], "->", c["detail"])
sys.exit(0 if n_fail == 0 else 1)
