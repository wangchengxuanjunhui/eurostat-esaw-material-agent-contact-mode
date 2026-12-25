# -*- coding: utf-8 -*-
"""Build STROBE_checklist_zh_v3.md from STROBE_checklist_zh_v2.md, synced to Manuscript_zh_v3."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ST3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
MD = ST3 / "Manuscript_zh_v3_安全与环境学报.md"
V2 = ST3 / "STROBE_checklist_zh_v2.md"
V3 = ST3 / "STROBE_checklist_zh_v3.md"

raw = MD.read_bytes()
text = raw.decode("utf-8")
lines_md = text.splitlines()
sha = hashlib.sha256(raw).hexdigest()
assert len(lines_md) == 240
assert len(text) == 20265
assert len(re.sub(r"\s", "", text)) == 18452
assert len(raw) == 32965
assert sha == "77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b"

ck_lines = V2.read_text(encoding="utf-8").splitlines()
assert len(ck_lines) == 64


def repl_line(idx, old_sub, new_sub, expect=1):
    s = ck_lines[idx - 1]
    c = s.count(old_sub)
    if c != expect:
        raise SystemExit(f"L{idx} expect count={expect} got {c}: {old_sub[:60]}")
    ck_lines[idx - 1] = s.replace(old_sub, new_sub)


# L1 title
repl_line(1, "中文投稿稿 v2（round-013 候选 2", "中文投稿稿 v3（round-013 候选 2")

# L3 header stats
repl_line(3, "对应稿件 `Manuscript_zh_v2_安全与环境学报.md`（240 行，20,244 字符，非空白 18,437 字符，32,984 字节，SHA-256 d8ace80b11225ea5af044a5674d65d5f60853f1668ca13ce2bcc132ee49bfe24，题名 22 个汉字，中文摘要 296 word-like 含汉字 266 个，英文摘要 345 实词",
          "对应稿件 `Manuscript_zh_v3_安全与环境学报.md`（240 行，20,265 字符，非空白 18,452 字符，32,965 字节，SHA-256 77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b，题名 22 个汉字，中文摘要 296 word-like 含汉字 264 个，英文摘要 351 实词")

# L9 1a
repl_line(9, "英文摘要 L23 Conclusions 写明 between the 2014 and 2024 cross-sections",
          "英文摘要 L23 Conclusions 写明 directionally consistent for 19 of the 21 categories between the 2014 and 2024 cross-sections")
repl_line(9, "v1 判 Partial 建议补通用设计术语，v2 已在中英文摘要补横断面表述，转 Reported。",
          "v1 判 Partial 建议补通用设计术语，v2 与 v3 已在中英文摘要补横断面表述，转 Reported。")

# L10 1b
repl_line(10, "中文摘要 L17 为 296 word-like（汉字 266）", "中文摘要 L17 为 296 word-like（汉字 264）")
repl_line(10, "移动机器设备 4.29", "便携或移动机器设备 4.29")
repl_line(10, "结论写明主样本完整分解国家间两个横断面方向一致、国家集合不完全相同、不作趋势推断。英文摘要 L23 四要素同口径，345 实词",
          "结论写明主样本完整分解国家间两个横断面 21 类中 19 类方向一致、国家集合不完全相同、不作趋势推断。英文摘要 L23 四要素同口径，351 实词")
repl_line(10, "最高与最低类别及主要配对差与中文稿一致。",
          "最高与最低类别及主要配对差与中文稿一致，结论写明 directionally consistent for 19 of the 21 categories。")

# L12 3
repl_line(12, "① 2014 与 2024 年 31 国 D_GE4 与 FAT 的 21 类材料因子构成",
          "① 2014 年 31 国与 2024 年 30 国 D_GE4 与 FAT 的 21 类材料因子构成")

# L15 6a
repl_line(15, "2014 与 2024 年无旗标，中间年份 b 旗标仅作描述。",
          "2014 年 31 国与 2024 年 30 国两严重度均无旗标，中间年份 b 旗标仅作描述。")

# L19 9
repl_line(19, "以及无行业、年龄与性别分层。",
          "以及源表含性别、年龄与行业分层而本文仅取 TOTAL 汇总。")

# L31 14b
repl_line(31, "v2 稿件 L65 已写 1,562 格并与之一致。", "v2 与 v3 稿件 L65 均写 1,562 格并与之一致。")

# L32 14c
repl_line(32, "两期仅作方向比较，不表示稳定不变。", "两期仅作方向比较。")

# L35 16b
repl_line(35, "数据无年龄、性别与行业分层，无 NSP 或 UNK 类别。",
          "源表含性别、年龄与行业分层而本文仅取 TOTAL 汇总，无 NSP 或 UNK 类别。")

# L38 18
repl_line(38, "严重度梯度的方向一致性，", "严重度梯度的方向异同，")
repl_line(38, "方向在两年一致并在全部 valid 配对与 11 对不设门槛样本中一致，",
          "方向在 2014 与 2024 年一致并在全部 valid 配对与 11 对不设门槛样本中一致，")
repl_line(38, "结果限于完整分解国家、不外推到欧洲整体。 |",
          "结果限于完整分解国家、不外推到欧洲整体。中文摘要 L17 与英文摘要 L23 已收窄为 21 类中 19 类方向一致。 |")

# L39 19
repl_line(39, "FAT 小计数、数据无行业年龄性别分层、", "FAT 小计数、本文未纳入性别、年龄与行业分层、")

# L41 21
repl_line(41, "§5 L101 强调报告构成应说明分母、完整度门槛与零值国处理，并写明不作趋势推断、结果不外推到欧洲整体。",
          "§5 L101 强调报告构成应说明分母、完整度门槛与零值国处理，并写所列类别方向在 2014 与 2024 年一致、不作趋势推断、结果不外推到欧洲整体。")

# L53 summary
repl_line(53, "v2 已在中英文摘要补横断面表述并转 Reported。", "v2 与 v3 已在中英文摘要补横断面表述并转 Reported。")

# redo L53 stat fragment with exact v3 hash
s53 = ck_lines[52]
old53 = "核对依据：`Manuscript_zh_v2_安全与环境学报.md` 240 行（20,244 字符，非空白 18,437 字符，32,984 字节，SHA-256 d8ace80b11225ea5af044a5674d65d5f60853f1668ca13ce2bcc132ee49bfe24，题名 22 个汉字，中文摘要 296 word-like 含汉字 266 个，英文摘要 345 实词"
new53 = "核对依据：`Manuscript_zh_v3_安全与环境学报.md` 240 行（20,265 字符，非空白 18,452 字符，32,965 字节，SHA-256 77b31e918aa6c05e43a400a4a2e34a45f85b690f4573876f4f3cde5ac704046b，题名 22 个汉字，中文摘要 296 word-like 含汉字 264 个，英文摘要 351 实词"
if s53.count(old53) != 1:
    raise SystemExit("L53 stat fragment count != 1")
ck_lines[52] = s53.replace(old53, new53)
repl_line(53, "`verify_strobe_zh_v2.py`", "`verify_strobe_zh_v3.py`")

# Insert v3 note after L58 (v2 note). Locate anchor line.
anchor = "- 1a 已于 v2 转 Reported"
idx = next(i for i, x in enumerate(ck_lines) if x.startswith(anchor))
v3_note = ("- v3 按门 B 复评意见修订 DeepSeek P1 三项与 P2-2，数字对账脚本 `check_numbers_zh_v3.py` 526 项检查 0 失败 PASS。"
           "v3 未改表 1 至表 3 数值、图注数据与参考文献 15 条，主要修改为摘要与结论的方向一致表述收窄为 21 类中 19 类、2024 年国家数统一为 30 国、"
           "源表分层表述改为源表含性别年龄与行业分层而本文仅取 TOTAL 汇总、扩展表述改为提供跨国同国同年配对比较，并压缩讨论与方法约 30 词，word-like 7,985。")
ck_lines.insert(idx, v3_note)

# Rewrite the two final bullets
for i, x in enumerate(ck_lines):
    if x.startswith("- 本清单对照中文投稿稿 v2 生成"):
        ck_lines[i] = ("- 本清单对照中文投稿稿 v3 生成，未改 `Manuscript_zh_v3_安全与环境学报.md`（SHA-256 77b31e91…c704046b）、"
                       "`Manuscript_zh_v2_安全与环境学报.md`（SHA-256 d8ace80b…bfe24）、`Manuscript_zh_v1_安全与环境学报.md`（SHA-256 edc12113…23a0b23d）、"
                       "v2 排版 DOCX 与 PDF、`STROBE_checklist_zh_v1.md`、`STROBE_checklist_zh_v2.md`、`数字对账_zh_v3.md`、`数字对账_zh_v2.md`、"
                       "`中文投稿稿_v3_修订与核验记录.md`、`中文投稿稿_v2_修订与核验记录.md`、`创新性评估.md`、`目标刊推荐.md`、"
                       "`本刊自引检索与核验_安全与环境学报.md`、`figures/` 图件与源数据、补充材料、阶段 1 与阶段 2 任何文件、其他候选稿件、"
                       "公开仓库、在投稿件、投稿台账与 `_ops/submission-locks.json`，未投稿，未推飞书。")
    if x.startswith("- 下一步：按 v2 重排单栏 Word 投稿 DOCX 与 PDF"):
        ck_lines[i] = ("- 下一步：按 v3 重排单栏 Word 投稿 DOCX 与 PDF，重做门 A 逐页目检与门 C 机械检查，完成公开仓库 v3 素材同步并回读验证，"
                       "复核在投锁并按 PENDING 2026-12-26 条目办理投稿（审稿费 400 元与按 10 页口径估算版面费 6,900 元合计 7,300 元以作者确认为准）。")

out = "\n".join(ck_lines) + "\n"
V3.write_text(out, encoding="utf-8", newline="\n")

# guard punctuation/style constraints
for bad in ["；", "“", "”", "……", "——"]:
    if bad in out:
        raise SystemExit(f"forbidden punctuation in output: {bad}")

meta = {
    "source_checklist": str(V2),
    "source_checklist_sha256": hashlib.sha256(V2.read_bytes()).hexdigest(),
    "manuscript": str(MD),
    "manuscript_sha256": sha,
    "output": str(V3),
    "output_sha256": hashlib.sha256(V3.read_bytes()).hexdigest(),
    "output_lines": len(out.splitlines()),
    "output_bytes": len(out.encode("utf-8")),
    "output_chars": len(out),
    "output_nonws": len(re.sub(r"\s", "", out)),
}
(SRC / "build_strobe_zh_v3_check.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
