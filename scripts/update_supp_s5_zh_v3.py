# -*- coding: utf-8 -*-
"""把补充材料 S5（STROBE 报告清单）从 v1 同步为 v3，并重跑补充材料生成与独立校验。

改动范围：
1. build_supplementary_zh_v1.py 中 STROBE 与稿件引用由 v1 改为 v3（仅该脚本的
   STROBE 常量、manifest 模板标题、对应正文稿与说明行；MD_PATH 同步改为 v3）。
2. verify_supplementary_zh_v1.py 中 s5_equals_strobe 的比对对象改为 STROBE_checklist_zh_v3.md。
3. 重跑 build_supplementary_zh_v1.py 重新生成 补充材料/（S1 至 S4、图件与源数据、
   补充图注应逐字节不变，仅 S5 与补充材料清单.md 变化）。
4. 重跑 verify_supplementary_zh_v1.py 确认 0 失败。
5. 对更新后的 补充材料清单.md 跑 writing_check / gate_text / writing-gate。
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3"
SUPP = S3 / "补充材料"
PY = sys.executable
WC = str(BASE / "_ops" / "scripts" / "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"

BUILD = SRC / "build_supplementary_zh_v1.py"
VERIFY = SRC / "verify_supplementary_zh_v1.py"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


assert BUILD.exists() and VERIFY.exists(), "build/verify script missing"

# 记录改前的补充材料目录哈希
before = {p.name: sha256(p) for p in sorted(SUPP.iterdir()) if p.is_file()}

# ---------- 1. 补丁 build 脚本 ----------
bt = BUILD.read_text(encoding="utf-8")
repl_b = [
    (
        'MD_PATH = S3 / "Manuscript_zh_v1_安全与环境学报.md"',
        'MD_PATH = S3 / "Manuscript_zh_v3_安全与环境学报.md"',
    ),
    (
        'STROBE = S3 / "STROBE_checklist_zh_v1.md"',
        'STROBE = S3 / "STROBE_checklist_zh_v3.md"',
    ),
    (
        "manifest = f\"\"\"# 补充材料清单 · round-013 候选 2 中文投稿稿 v1（拟投《安全与环境学报》）",
        "manifest = f\"\"\"# 补充材料清单 · round-013 候选 2 中文投稿稿 v3（拟投《安全与环境学报》）",
    ),
    (
        "对应正文稿：`Manuscript_zh_v1_安全与环境学报.md` 的补充材料列表",
        "对应正文稿：`Manuscript_zh_v3_安全与环境学报.md` 的补充材料列表",
    ),
    (
        "| 补充材料S5 | `补充表S5_STROBE报告清单.md` | STROBE 报告清单中文版全文，与 `STROBE_checklist_zh_v1.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v1.md` |",
        "| 补充材料S5 | `补充表S5_STROBE报告清单.md` | STROBE 报告清单中文版全文，与 `STROBE_checklist_zh_v3.md` 逐字节一致 | 阶段3 `STROBE_checklist_zh_v3.md` |",
    ),
    (
        "3. 生成与校验未改 `Manuscript_zh_v1_安全与环境学报.md`、`STROBE_checklist_zh_v1.md`、`figures/` 目录、阶段1与阶段2任何文件、公开仓库、在投稿件、投稿台账与投稿锁。",
        "3. 生成与校验未改 `Manuscript_zh_v3_安全与环境学报.md`、`STROBE_checklist_zh_v3.md`、`figures/` 目录、阶段1与阶段2任何文件、公开仓库、在投稿件、投稿台账与投稿锁。",
    ),
]
for old, new in repl_b:
    assert bt.count(old) == 1, f"build pattern count != 1: {old[:50]}"
    bt = bt.replace(old, new)
BUILD.write_text(bt, encoding="utf-8")

# ---------- 2. 补丁 verify 脚本 ----------
vt = VERIFY.read_text(encoding="utf-8")
old_v = 'sha256(SUPP / "补充表S5_STROBE报告清单.md") == sha256(S3 / "STROBE_checklist_zh_v1.md")'
new_v = 'sha256(SUPP / "补充表S5_STROBE报告清单.md") == sha256(S3 / "STROBE_checklist_zh_v3.md")'
assert vt.count(old_v) == 1, "verify pattern count != 1"
vt = vt.replace(old_v, new_v)
VERIFY.write_text(vt, encoding="utf-8")


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


# ---------- 3. 重跑 build ----------
rc_b, txt_b = run([PY, str(BUILD)])
(SRC / "build_supplementary_zh_v3_s5update_stdout.txt").write_text(txt_b, encoding="utf-8", newline="\n")
print("== build exit %s ==" % rc_b)
print(txt_b.strip()[-600:])

# ---------- 4. 重跑 verify ----------
rc_v, txt_v = run([PY, str(VERIFY)])
(SRC / "verify_supplementary_zh_v3_s5update_stdout.txt").write_text(txt_v, encoding="utf-8", newline="\n")
print("== verify exit %s ==" % rc_v)
print(txt_v.strip()[-600:])

# ---------- 5. 差异确认 ----------
after = {p.name: sha256(p) for p in sorted(SUPP.iterdir()) if p.is_file()}
changed = sorted(k for k in after if before.get(k) != after[k])
unchanged = sorted(k for k in after if before.get(k) == after[k])
print("changed:", changed)
print("unchanged_count:", len(unchanged))

out = {
    "build_exit": rc_b,
    "verify_exit": rc_v,
    "changed": changed,
    "unchanged": unchanged,
    "before": before,
    "after": after,
    "s5_equals_strobe_v3": after.get("补充表S5_STROBE报告清单.md") == sha256(S3 / "STROBE_checklist_zh_v3.md"),
}
(SRC / "update_supp_s5_zh_v3_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"
)

# ---------- 6. 补充材料清单门禁 ----------
manifest = SUPP / "补充材料清单.md"
for name, cmd, suffix in [
    ("writing_check", [PY, WC, str(manifest)], "writing_check_supp_s5_v3_manifest.txt"),
    ("gate_text", [PY, GT, str(manifest)], "gate_text_supp_s5_v3_manifest.txt"),
    ("writing-gate", [PY, WG, str(manifest)], "_writing_gate_supp_s5_v3_manifest.txt"),
]:
    rc, txt = run(cmd)
    (SRC / suffix).write_text(txt, encoding="utf-8", newline="\n")
    print("== %s exit %s ==" % (name, rc))
    print(txt.strip()[-400:])

sys.exit(0 if (rc_b == 0 and rc_v == 0 and changed == sorted(["补充表S5_STROBE报告清单.md", "补充材料清单.md"])) else 1)
