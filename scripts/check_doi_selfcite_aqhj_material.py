# -*- coding: utf-8 -*-
"""核验《安全与环境学报》本刊自引候选 DOI（doi.org handle API）。"""
import json, urllib.request, urllib.parse, sys, datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
OUT = BASE / "论文流水线" / "_src" / "round013_material_agent" / "stage3" / "selfcite_doi_check.json"

DOIS = {
    "selected_1_lixian_2024": "10.13637/j.issn.1009-6094.2024.0477",
    "selected_2_lixin_2026": "10.13637/j.issn.1009-6094.2025.1225",
    "selected_3_jinlianghai_2026": "10.13637/j.issn.1009-6094.2025.0831",
    "excluded_liushu_2026": "10.13637/j.issn.1009-6094.2025.2055",
}
res = {"checked_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "items": {}}
for key, doi in DOIS.items():
    url = "https://doi.org/api/handles/" + urllib.parse.quote(doi)
    item = {"doi": doi}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8"))
        item["responseCode"] = data.get("responseCode")
        item["handle"] = data.get("handle")
        item["values"] = [v.get("data", {}).get("value") for v in data.get("values", [])][:3]
    except Exception as e:
        item["error"] = repr(e)
    res["items"][key] = item
    print(key, "|", doi, "|", item.get("responseCode", item.get("error")))
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
print("saved", OUT)
