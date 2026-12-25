# -*- coding: utf-8 -*-
import re, sys, json, hashlib
from pathlib import Path
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_material_agent\stage3")
md_path = ROOT / "Manuscript_zh_v3_安全与环境学报.md"
docx_path = ROOT / "Manuscript_zh_v3_安全与环境学报_投稿排版.docx"
pdf_path = ROOT / "Manuscript_zh_v3_安全与环境学报_投稿排版.pdf"

raw = md_path.read_text(encoding="utf-8")
lines = raw.splitlines()
abs_zh = lines[16].strip()
en_abs = lines[22].strip().replace("**", "")
zh_wordlike = len(re.findall(r"[\u4e00-\u9fff]", abs_zh)) + len(re.findall(r"[A-Za-z0-9]+(?:[.%][0-9]+)?", abs_zh))
zh_cjk = len(re.findall(r"[\u4e00-\u9fff]", abs_zh))
en_words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.=%]*", en_abs))
# full-text word-like: count cjk + alnum tokens excluding table pipes etc.
body_words = len(re.findall(r"[\u4e00-\u9fff]", raw)) + len(re.findall(r"[A-Za-z0-9]+(?:[.%][0-9]+)?", raw))
non_ws = len(re.sub(r"\s+", "", raw))
chars = len(raw)

info = {
    "md": {"bytes": md_path.stat().st_size, "chars": chars, "non_ws": non_ws,
           "lines": len(lines), "sha256": hashlib.sha256(md_path.read_bytes()).hexdigest(),
           "zh_wordlike": zh_wordlike, "zh_cjk": zh_cjk, "en_words": en_words,
           "body_wordlike": body_words},
    "docx": {"bytes": docx_path.stat().st_size, "sha256": hashlib.sha256(docx_path.read_bytes()).hexdigest()},
    "pdf": {"bytes": pdf_path.stat().st_size, "sha256": hashlib.sha256(pdf_path.read_bytes()).hexdigest()},
}
doc = pymupdf.open(pdf_path)
pages = []
for i, pg in enumerate(doc):
    t = pg.get_text()
    flat = re.sub(r"\s+", "", t)
    mark = ""
    for key in ["表1", "表2", "表3", "图1", "图2", "图3", "补充材料", "参考文献"]:
        if key in flat:
            mark += key + " "
    pages.append({"page": i + 1, "chars": len(flat), "imgs": len(pg.get_images()), "marks": mark.strip()})
info["pages"] = pages
(SRC / "zh_v3_layout_meta.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(info, ensure_ascii=False, indent=2))
