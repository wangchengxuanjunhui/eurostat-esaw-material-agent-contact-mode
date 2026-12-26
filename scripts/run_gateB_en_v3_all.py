# -*- coding: utf-8 -*-
"""Run four Gate B v3 re-review vendor calls for Manuscript_en_v3_IAOEH.md
concurrently: deepseek-v4-pro adversarial, Kimi-K2.6 independent, GLM-4-flash
verification, ByteDance Seed-OSS-36B-Instruct new-vendor independent. Reuses the
round-013 vendor caller (keys read at runtime from ~/.dsh/.credentials.yaml)."""
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_material_agent\en_v1")
DEST = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat接触方式材料因子"
CALLER = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round013_material_agent\stage3\run_gateB_zh_v1_vendor.py")
PY = sys.executable

JOBS = [
    ("deepseek", ["deepseek", "deepseek-v4-pro",
                  DEST + r"\gateB_en_v3_prompt_deepseek.txt",
                  DEST + r"\gateB_en_v3_deepseek_raw.json", "16000", "1200", "0.2"]),
    ("kimi", ["siliconflow", "Pro/moonshotai/Kimi-K2.6",
              DEST + r"\gateB_en_v3_prompt_kimi.txt",
              DEST + r"\gateB_en_v3_kimi_raw.json", "16000", "1200", "0.2"]),
    ("zhipu", ["zhipu", "glm-4-flash",
               DEST + r"\gateB_en_v3_prompt_zhipu.txt",
               DEST + r"\gateB_en_v3_zhipu_raw.json", "6000", "300", "0.2"]),
    ("seed", ["siliconflow", "ByteDance-Seed/Seed-OSS-36B-Instruct",
              DEST + r"\gateB_en_v3_prompt_seed.txt",
              DEST + r"\gateB_en_v3_seed_raw.json", "16000", "1200", "0.2"]),
]

lock = threading.Lock()
results = {}


def run_one(tag, args):
    t0 = time.time()
    try:
        p = subprocess.run([PY, str(CALLER)] + args, capture_output=True, timeout=1500)
        out = (p.stdout or b"") + (p.stderr or b"")
        try:
            txt = out.decode("utf-8")
        except UnicodeDecodeError:
            txt = out.decode("gbk", errors="replace")
        rc = p.returncode
    except Exception as e:
        txt = "EXC " + repr(e)
        rc = -1
    txt = txt + "\n[elapsed_wall %.1fs rc %s]\n" % (time.time() - t0, rc)
    (SRC / ("gateB_en_v3_%s_run.log" % tag)).write_text(txt, encoding="utf-8", newline="\n")
    with lock:
        results[tag] = (rc, txt.strip()[:600])
        print("DONE", tag, "rc", rc, "wall %.1fs" % (time.time() - t0), flush=True)
        print(txt.strip()[:600], flush=True)


threads = []
for tag, args in JOBS:
    th = threading.Thread(target=run_one, args=(tag, args), daemon=False)
    th.start()
    threads.append(th)
for th in threads:
    th.join()
print("ALL DONE", {k: v[0] for k, v in results.items()})
