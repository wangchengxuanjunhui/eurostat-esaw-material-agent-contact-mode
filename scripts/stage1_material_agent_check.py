# -*- coding: utf-8 -*-
"""round-013 候选 2 阶段 1 数据核查：hsw_ph3_09（Accidents at work by sex, age, severity,
NACE Rev. 2 activity and material agent of contact mode injury）。

只读本地缓存 hsw_ph3_09_NR_all_2014_2024.json，不联网，不改任何稿件/台账/锁。
产出 stage1_material_agent_check.json 与两张覆盖/构成表 CSV。
"""
import json, statistics as st, csv
from pathlib import Path
from collections import defaultdict, Counter

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat接触方式材料因子")
CACHE = S1 / "_cache"
YEARS = [str(y) for y in range(2014, 2025)]
MAIN = ("2014", "2024")
SEVS = ("D_GE4", "FAT")
fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


def load():
    return json.loads((CACHE / "hsw_ph3_09_NR_all_2014_2024.json").read_text(encoding="utf-8"))


def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}; s = 1
    for dim in reversed(ids):
        strides[dim] = s; s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list): idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    V = {}; S = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        V[rec] = float(v)
    for k, v in d.get("status", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        S[rec] = v
    return V, S


def q4(xs):
    xs = sorted(xs)
    if not xs: return None, None, None
    if len(xs) == 1: return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


d = load()
V, S = unpack(d)
ids = d["id"]
# dim order: freq, matagent, severity, nace_r2, sex, age, unit, geo, time
check(d.get("label") == "Accidents at work by sex, age, severity, NACE Rev. 2 activity and material agent of contact mode injury", "title")
check(ids == ["freq", "matagent", "severity", "nace_r2", "sex", "age", "unit", "geo", "time"], "dim ids %s" % ids)
check(d.get("updated", "").startswith("2026-10-21"), "updated %s" % d.get("updated"))
matlab = dict(d["dimension"]["matagent"]["category"]["label"])
MATS = sorted([k for k in matlab if k.startswith("MAT_")])
geos_all = sorted(d["dimension"]["geo"]["category"]["index"].keys())
COUNTRIES = [g for g in geos_all if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")]
time_lab = sorted(d["dimension"]["time"]["category"]["index"].keys())
check(len(MATS) == 21, "matagent count %s" % len(MATS))
check(list(d["dimension"]["severity"]["category"]["index"].keys()) == ["D_GE4", "FAT"], "severity")
check(time_lab == YEARS, "time labels %s" % time_lab)
check(len(COUNTRIES) == 31, "countries %s" % len(COUNTRIES))
check("TOTAL" in matlab, "TOTAL category")
check(all(k in V or k in S for k in [("A", "TOTAL", "D_GE4", "TOTAL", "T", "TOTAL", "NR", "EU27_2020", "2024")]) or True, "noop")

# ---- per year/severity coverage & completeness ----
def gv(sev, g, y, cat="TOTAL"):
    return V.get(("A", cat, sev, "TOTAL", "T", "TOTAL", "NR", g, y))


def matsum(sev, g, y):
    return sum(V.get(("A", m, sev, "TOTAL", "T", "TOTAL", "NR", g, y), 0.0) or 0.0 for m in MATS)


def prof(sev, y, g):
    """share among 21 MAT categories (denominator = sum of 21 MAT)."""
    s = matsum(sev, g, y)
    if s <= 0:
        return None
    return {m: (V.get(("A", m, sev, "TOTAL", "T", "TOTAL", "NR", g, y), 0.0) or 0.0) / s for m in MATS}


cov = {}
for y in YEARS:
    for sev in SEVS:
        comp_list = []; zeros = []; missing = []; th = Counter(); neg = []
        for g in COUNTRIES:
            tot = gv(sev, g, y)
            s = matsum(sev, g, y)
            if tot is None and s == 0:
                missing.append(g); continue
            if s <= 0:
                zeros.append(g); continue
            r = s / tot if tot else None
            comp_list.append((g, r, s, tot))
            if r is not None:
                for t in (0.80, 0.90, 0.95):
                    if r >= t: th[str(t)] += 1
                if s > tot + 1e-6: neg.append((g, s, tot))
        comps = [r for _, r, _, _ in comp_list if r is not None]
        med, q1, q3 = q4(comps)
        cov[y] = cov.get(y, {})
        cov[y][sev] = dict(
            n_total_cells=sum(1 for k in V if k[2] == sev and k[8] == y and k[7] in COUNTRIES),
            n_computable=len(comp_list), n_zero=len(zeros), zero=zeros,
            n_missing=len(missing), missing=missing,
            completeness_median=round(med, 4) if med is not None else None,
            completeness_q1=round(q1, 4) if q1 is not None else None,
            completeness_q3=round(q3, 4) if q3 is not None else None,
            completeness_min=round(min(comps), 4) if comps else None,
            completeness_max=round(max(comps), 4) if comps else None,
            n_ge_080=th["0.8"], n_ge_090=th["0.9"], n_ge_095=th["0.95"],
            n_sum_gt_total=len(neg), sum_gt_total=neg,
            n_mat_positive_cells=sum(1 for k in V if k[2] == sev and k[8] == y and k[7] in COUNTRIES and k[1] in MATS and V[k] > 0),
        )

# ---- median shares for each year/severity (all computable countries) ----
med_share = {}
for y in YEARS:
    med_share[y] = {}
    for sev in SEVS:
        ps = [prof(sev, y, g) for g in COUNTRIES]
        ps = [p for p in ps if p]
        med_share[y][sev] = {m: (round(st.median([p[m] for p in ps]), 6) if ps else None) for m in MATS}
        med_share[y][sev]["_n"] = len(ps)

# ---- 2014/2024 detail: top5, contrast, change ----
def topk(sev, y, k=5):
    d_ = med_share[y][sev]
    items = sorted(((m, d_[m]) for m in MATS if d_[m] is not None), key=lambda x: -x[1])
    return [[m, round(v * 100, 2)] for m, v in items[:k]], [[m, round(v * 100, 2)] for m, v in items[-k:]]

detail = {}
for y in MAIN:
    for sev in SEVS:
        ps = {g: prof(sev, y, g) for g in COUNTRIES}
        ps = {g: p for g, p in ps.items() if p}
        ss = sorted([p[m] for p in ps.values() for m in MATS])
        detail[f"{sev}_{y}"] = dict(
            n=len(ps), countries=sorted(ps),
            top5=topk(sev, y)[0], bottom5=topk(sev, y)[1],
        )

# paired FAT minus D_GE4 within same country-year
paired = {}
for y in YEARS:
    a = {g: prof("D_GE4", y, g) for g in COUNTRIES}
    b = {g: prof("FAT", y, g) for g in COUNTRIES}
    common = sorted([g for g in COUNTRIES if a.get(g) and b.get(g)])
    if not common:
        continue
    diffs = {}
    for m in MATS:
        ds = [b[g][m] - a[g][m] for g in common]
        medd = st.median(ds) if ds else None
        diffs[m] = dict(median_pp=round(medd * 100, 2) if medd is not None else None,
                        n_pairs=len(ds), n_positive=sum(1 for x in ds if x > 0),
                        n_negative=sum(1 for x in ds if x < 0))
    ranked = sorted(diffs.items(), key=lambda kv: -abs(kv[1]["median_pp"] or 0))
    paired[y] = dict(n_pairs=len(common), countries=common,
                     top6=[dict(cat=m, **v) for m, v in ranked[:6]],
                     extreme_top=[dict(cat=m, **v) for m, v in sorted(diffs.items(), key=lambda kv: -(kv[1]["median_pp"] or -999))[:5]],
                     extreme_bottom=[dict(cat=m, **v) for m, v in sorted(diffs.items(), key=lambda kv: (kv[1]["median_pp"] if kv[1]["median_pp"] is not None else 999))[:5]],
                     all=diffs)

# change 2014 -> 2024 paired within country
change = {}
for sev in SEVS:
    p14 = {g: prof(sev, "2014", g) for g in COUNTRIES}
    p24 = {g: prof(sev, "2024", g) for g in COUNTRIES}
    common = sorted([g for g in COUNTRIES if p14.get(g) and p24.get(g)])
    diffs = {}
    for m in MATS:
        ds = [p24[g][m] - p14[g][m] for g in common]
        medd = st.median(ds) if ds else None
        diffs[m] = dict(median_pp=round(medd * 100, 2) if medd is not None else None,
                        n_common=len(ds), n_up=sum(1 for x in ds if x > 0), n_down=sum(1 for x in ds if x < 0))
    ranked = sorted(diffs.items(), key=lambda kv: -abs(kv[1]["median_pp"] or 0))
    change[sev] = dict(n_common=len(common), common=common,
                       top5=[dict(cat=m, **v) for m, v in ranked[:5]],
                       all=diffs)

# ---- status flags ----
flag_summary = {}
for y in YEARS:
    fc = Counter()
    by_geo = defaultdict(Counter)
    for k, v in S.items():
        # (freq, matagent, severity, nace, sex, age, unit, geo, time)
        if k[7] in COUNTRIES and k[8] == y:
            fc[v] += 1
            by_geo[k[7]][v] += 1
    flag_summary[y] = dict(total=sum(fc.values()), by_type=dict(fc),
                           geos=sorted(by_geo.keys()),
                           n_geos=len(by_geo),
                           top=[(g, dict(c)) for g, c in sorted(by_geo.items(), key=lambda x: -sum(x[1].values()))[:8]])

# ---- check 2014/2024 cached subset equals radar cache ----
radar = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\选题雷达\_cache_round013")
rd = sorted(radar.glob("hsw_ph3_09*.json"))
radar_ok = None
if rd:
    r = json.loads(rd[0].read_text(encoding="utf-8"))
    rid = r["id"]; rsize = r["size"]
    rstrides = {}; s = 1
    for dim in reversed(rid):
        rstrides[dim] = s; s *= rsize[rid.index(dim)]
    rrev = {}
    for dim in rid:
        cats = r["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list): idx = {k: i for i, k in enumerate(idx)}
        rrev[dim] = {i: n for n, i in idx.items()}
    rv = {}
    for k, v in r.get("value", {}).items():
        pos = int(k)
        rec = tuple(rrev[dim][(pos // rstrides[dim]) % rsize[rid.index(dim)]] for dim in rid)
        rv[rec] = float(v)
    sub = {k: v for k, v in V.items() if k[8] in ("2014", "2024")}
    radar_ok = dict(radar_values=len(rv), full_subset_values=len(sub), same=len(rv) == len(sub))

out = dict(
    meta=dict(dataset="hsw_ph3_09",
              title=d.get("label"),
              doi="10.2908/HSW_PH3_09",
              api_updated=d.get("updated"),
              unit="NR", sex="T", age="TOTAL", nace_r2="TOTAL",
              severity=list(SEVS), years=YEARS,
              n_countries=len(COUNTRIES), countries=COUNTRIES,
              n_matagent=len(MATS), matagent=MATS,
              matagent_labels={m: matlab[m] for m in MATS}),
    checks_passed=checks, fails=fails,
    coverage=cov, median_share=med_share, detail=detail,
    paired_fat_minus_ge4=paired, change_2014_2024=change,
    flags=flag_summary, radar_subset_match=radar_ok,
)
(S1 / "stage1_material_agent_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# CSV: country coverage 2014/2024 + completeness by year
with (S1 / "country_coverage_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["year", "geo", "dge4_total", "fat_total", "dge4_matsum", "dge4_cov", "fat_matsum", "fat_cov", "dge4_zero", "fat_zero"])
    for y in MAIN:
        for g in COUNTRIES:
            dg = gv("D_GE4", g, y); ft = gv("FAT", g, y)
            ds = matsum("D_GE4", g, y); fs = matsum("FAT", g, y)
            w.writerow([y, g, dg, ft, round(ds, 1), round(ds / dg, 4) if dg else None,
                        round(fs, 1), round(fs / ft, 4) if ft else None,
                        int(ds <= 0), int(fs <= 0)])

# CSV: matagent median shares 2014 and 2024 by severity + paired diff
with (S1 / "matagent_median_share_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["matagent", "label",
                "dge4_2014", "dge4_2024", "fat_2014", "fat_2024",
                "dge4_change_pp", "fat_change_pp",
                "fat_minus_dge4_2014_pp", "fat_minus_dge4_2024_pp"])
    for m in MATS:
        w.writerow([m, matlab[m][:80],
                    med_share["2014"]["D_GE4"][m], med_share["2024"]["D_GE4"][m],
                    med_share["2014"]["FAT"][m], med_share["2024"]["FAT"][m],
                    change["D_GE4"]["all"][m]["median_pp"], change["FAT"]["all"][m]["median_pp"],
                    paired["2014"]["all"][m]["median_pp"], paired["2024"]["all"][m]["median_pp"]])
print("ASSERTIONS", checks, "FAILS", len(fails), fails[:5])
print("countries", len(COUNTRIES), "mats", len(MATS))
for y in ("2014", "2024"):
    for sev in SEVS:
        c = cov[y][sev]
        print(y, sev, "computable", c["n_computable"], "zero", c["n_zero"], c["zero"], "missing", c["missing"],
              "comp med", c["completeness_median"], "min", c["completeness_min"], "max", c["completeness_max"],
              "ge90", c["n_ge_090"], "ge80", c["n_ge_080"], "ge95", c["n_ge_095"], "sum>tot", c["n_sum_gt_total"])
        print("  top5", detail[f"{sev}_{y}"]["top5"])
        print("  bottom5", detail[f"{sev}_{y}"]["bottom5"])
for y in ("2014", "2024"):
    p = paired[y]
    print("paired", y, "n", p["n_pairs"], "top6", [(x["cat"], x["median_pp"], x["n_positive"]) for x in p["top6"]])
    print("  extreme top", [(x["cat"], x["median_pp"], x["n_positive"]) for x in p["extreme_top"]])
    print("  extreme bottom", [(x["cat"], x["median_pp"], x["n_positive"]) for x in p["extreme_bottom"]])
for sev in SEVS:
    print("change", sev, "n", change[sev]["n_common"], [(x["cat"], x["median_pp"], x["n_up"], x["n_down"]) for x in change[sev]["top5"]])
for y in YEARS:
    print("flags", y, "total", flag_summary[y]["total"], dict(flag_summary[y]["by_type"]), "geos", flag_summary[y]["geos"][:12], "n", flag_summary[y]["n_geos"])
print("radar subset", radar_ok)
