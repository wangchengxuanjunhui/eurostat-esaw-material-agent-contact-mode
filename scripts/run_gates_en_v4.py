# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on English manuscript v4 and STROBE v4, then paper_quality_gate."""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-Eurostat接触方式材料因子"
SRC = BASE / "论文流水线" / "_src" / "round013_material_agent" / "en_v1"
PY = sys.executable

WC = str(BASE / "_ops" / "scripts" / "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
PQ = str(BASE / "_ops" / "scripts" / "paper_quality_gate.py")

TARGETS = [
    ("manuscript", D3 / "Manuscript_en_v4_IAOEH.md"),
    ("strobe", D3 / "STROBE_checklist_en_v4_IAOEH.md"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


fails = []
for tag, path in TARGETS:
    rc, txt = run([PY, WC, str(path)])
    (SRC / f"writing_check_en_v4_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    if rc != 0:
        fails.append(f"writing_check {tag} rc={rc}")
    print(f"writing_check {tag}: rc={rc} {txt.strip().splitlines()[-1] if txt.strip() else ''}")

    rc, txt = run([PY, GT, str(path)])
    (SRC / f"gate_text_en_v4_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    last = [l for l in txt.splitlines() if l.startswith("结论")]
    if rc != 0 or (last and "FAIL 0" not in last[-1]):
        fails.append(f"gate_text {tag}: {last}")
    print(f"gate_text {tag}: rc={rc} {last[-1] if last else ''}")

    rc, txt = run([PY, WG, str(path)])
    (SRC / f"writing_gate_en_v4_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    verdict = [l for l in txt.splitlines() if "判定" in l]
    if rc != 0 or not verdict or "PASS" not in verdict[-1]:
        fails.append(f"writing-gate {tag}: {verdict}")
    print(f"writing-gate {tag}: rc={rc} {verdict[-1] if verdict else ''}")

rc, txt = run([PY, PQ, str(D3)])
(SRC / "paper_quality_gate_en_v4.txt").write_text(txt, encoding="utf-8", newline="\n")
print("paper_quality_gate rc=%s" % rc)
print(txt.strip()[-600:])
if rc != 0 or "PASS" not in txt:
    fails.append(f"paper_quality_gate rc={rc}")

print("GATE_FAILS=%d" % len(fails))
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
