# -*- coding: utf-8 -*-
"""round-013 候选 2 阶段 2：Eurostat ESAW hsw_ph3_09 接触方式材料因子构成与严重度梯度。

只读阶段 1 缓存 hsw_ph3_09_NR_all_2014_2024.json，不联网，不改任何稿件、台账或锁。
产出：
  阶段2-Eurostat接触方式材料因子/matagent_panel.csv
  阶段2-Eurostat接触方式材料因子/matagent_composition_2014_2024.csv
  阶段2-Eurostat接触方式材料因子/matagent_paired_diff_2014_2024.csv
  阶段2-Eurostat接触方式材料因子/matagent_change_2014_2024.csv
  阶段2-Eurostat接触方式材料因子/results_stage2.json
"""
import json, csv, math, random, statistics as st
from pathlib import Path
from collections import defaultdict, Counter

import numpy as np
from scipy import stats as sps

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S1 = ROOT / "阶段1-Eurostat接触方式材料因子"
S2 = ROOT / "阶段2-Eurostat接触方式材料因子"
CACHE = S1 / "_cache" / "hsw_ph3_09_NR_all_2014_2024.json"
S2.mkdir(parents=True, exist_ok=True)

YEARS = [str(y) for y in range(2014, 2025)]
MAIN_YEARS = ("2014", "2024")
SEVS = ("D_GE4", "FAT")
COMP_MAIN = 0.90
FAT_MIN_MAIN = 20
COMP_THRESHOLDS = (0.80, 0.85, 0.90, 0.95)
FAT_THRESHOLDS = (0, 10, 20, 30, 50)
B = 2000
N_PERM = 20000
SEED = 20261226

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


def q4(xs):
    xs = sorted(xs)
    if not xs:
        return None, None, None
    if len(xs) == 1:
        return xs[0], xs[0], xs[0]
    q = st.quantiles(xs, n=4, method="inclusive")
    return st.median(xs), q[0], q[2]


def unpack(d):
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    V = {}
    S = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        V[rec] = float(v)
    for k, v in d.get("status", {}).items():
        pos = int(k)
        rec = tuple(rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids)
        S[rec] = v
    return V, S


# ---------------- load & structure ----------------
d = json.loads(CACHE.read_text(encoding="utf-8"))
V, S = unpack(d)
ids = d["id"]
check(ids == ["freq", "matagent", "severity", "nace_r2", "sex", "age", "unit", "geo", "time"], "dim ids")
matlab = dict(d["dimension"]["matagent"]["category"]["label"])
MATS = sorted([k for k in matlab if k.startswith("MAT_")])
geos_all = sorted(d["dimension"]["geo"]["category"]["index"].keys())
COUNTRIES = sorted([g for g in geos_all if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")])
AGG = [g for g in geos_all if g not in COUNTRIES]
check(len(MATS) == 21, "21 MAT categories")
check(len(COUNTRIES) == 31, "31 countries")
check(len(AGG) == 3, "3 aggregates")

MAT_LABEL = {m: matlab[m] for m in MATS}


def rec(m, sev, g, y):
    return ("A", m, sev, "TOTAL", "T", "TOTAL", "NR", g, y)


def cell(m, sev, g, y):
    """Return (value_or_None, status_or_None)."""
    r = rec(m, sev, g, y)
    return V.get(r), S.get(r)


# build country-year records
panel = {}  # (y, g, sev) -> dict
for y in YEARS:
    for g in COUNTRIES:
        for sev in SEVS:
            tot, tot_st = cell("TOTAL", sev, g, y)
            counts = {}
            missing_mats = []
            for m in MATS:
                v, sflag = cell(m, sev, g, y)
                if v is None:
                    counts[m] = None
                    if sflag is None:
                        missing_mats.append(m)
                else:
                    counts[m] = v
            sum21 = sum(v for v in counts.values() if v is not None)
            # flags within this country-year (all matagent categories incl TOTAL)
            flags = Counter()
            for m in ["TOTAL"] + MATS:
                _, sflag = cell(m, sev, g, y)
                if sflag:
                    flags[sflag] += 1
            n_missing = sum(1 for v in counts.values() if v is None)
            valid = (tot is not None and tot > 0 and sum21 > 0 and n_missing == 0)
            zero_report = (tot is not None and tot > 0 and sum21 <= 0)
            comp = (sum21 / tot) if (tot is not None and tot > 0) else None
            panel[(y, g, sev)] = dict(
                year=y, geo=g, severity=sev, total=tot,
                sum21=sum21, n_missing_mat=n_missing, missing_mats=missing_mats,
                completeness=comp, valid=valid, zero_report=zero_report,
                flag_cells=dict(flags), n_flag_cells=sum(flags.values()),
            )

# basic assertions
n_sum_gt_total = sum(1 for k, p in panel.items() if p["total"] is not None and p["sum21"] > p["total"] + 1e-6)
check(n_sum_gt_total == 0, "sum21 <= total for all cells (%d violations)" % n_sum_gt_total)
for k, p in panel.items():
    if p["valid"]:
        check(p["completeness"] is not None and 0 < p["completeness"] <= 1 + 1e-9, "valid completeness in (0,1] %s" % (k,))
check(all(panel[(y, g, s)]["n_flag_cells"] == 0 for y in MAIN_YEARS for g in COUNTRIES for s in SEVS),
      "no flags in 2014/2024 country cells")

# expected numbers from stage 1
exp = {
    ("2014", "D_GE4"): dict(n_valid=23, n_ge90=16),
    ("2014", "FAT"): dict(n_valid=23, n_ge90=15),
    ("2024", "D_GE4"): dict(n_valid=22, n_ge90=13),
    ("2024", "FAT"): dict(n_valid=21, n_ge90=13),
}
for (y, sev), e in exp.items():
    nv = sum(1 for g in COUNTRIES if panel[(y, g, sev)]["valid"])
    n90 = sum(1 for g in COUNTRIES if panel[(y, g, sev)]["valid"] and panel[(y, g, sev)]["completeness"] >= 0.90)
    check(nv == e["n_valid"], "stage1 n_valid %s %s %d vs %d" % (y, sev, nv, e["n_valid"]))
    check(n90 == e["n_ge90"], "stage1 n_ge90 %s %s %d vs %d" % (y, sev, n90, e["n_ge90"]))
check(sum(1 for g in COUNTRIES if panel[("2024", g, "FAT")]["valid"] and panel[("2024", g, "FAT")]["completeness"] >= 0.90 and panel[("2024", g, "FAT")]["total"] >= 20) == 10,
      "2024 FAT >=0.90 & >=20 = 10 countries")
check(sum(1 for g in COUNTRIES if panel[("2014", g, "FAT")]["valid"] and panel[("2014", g, "FAT")]["completeness"] >= 0.90 and panel[("2014", g, "FAT")]["total"] >= 20) == 13,
      "2014 FAT >=0.90 & >=20 = 13 countries")

# ---------------- sample definitions ----------------

def is_main(sev, p, comp_thr=COMP_MAIN, fat_min=FAT_MIN_MAIN):
    if not p["valid"] or p["completeness"] < comp_thr - 1e-12:
        return False
    if sev == "FAT" and (p["total"] is None or p["total"] < fat_min):
        return False
    if p["n_flag_cells"] > 0:
        return False
    return True


def shares(p, denom="sum21"):
    den = p["sum21"] if denom == "sum21" else p["total"]
    if den is None or den <= 0:
        return None
    return {m: (p["counts"][m] / den) for m in MATS}


for k, p in panel.items():
    p["counts"] = {}
    for m in MATS:
        v, _ = cell(m, p["severity"], p["geo"], p["year"])
        p["counts"][m] = v


def pct(x):
    return None if x is None else round(100.0 * x, 4)


def boot_stat(vals, statfn, rng, b=B):
    if not vals:
        return (None, None)
    n = len(vals)
    out = []
    for _ in range(b):
        idx = rng.integers(0, n, n)
        out.append(statfn([vals[i] for i in idx]))
    out.sort()
    lo = out[int(0.025 * (b - 1))]
    hi = out[int(0.975 * (b - 1))]
    return (lo, hi)


def bh_q(pvals):
    """Benjamini-Hochberg adjusted q-values; None p treated as 1.0."""
    items = [(i, (1.0 if p is None or math.isnan(p) else p)) for i, p in enumerate(pvals)]
    m = len(items)
    order = sorted(items, key=lambda x: x[1])
    q = [None] * m
    prev = 1.0
    for rank in range(m, 0, -1):
        idx, p = order[rank - 1]
        val = min(prev, p * m / rank)
        q[idx] = val
        prev = val
    return q


def paired_tests(diffs):
    """Two-sided Wilcoxon signed rank (normal approx with tie correction), sign-flip permutation (mean), sign test."""
    d = [x for x in diffs if abs(x) > 1e-12]
    nz = len(d)
    if nz == 0:
        return dict(wilcoxon_p=None, sign_test_p=None, perm_mean_p=None, n_nonzero=0)
    try:
        w = sps.wilcoxon(d, zero_method="wilcox", correction=True, alternative="two-sided", method="approx")
        wp = float(w.pvalue)
    except Exception:
        wp = None
    pos = sum(1 for x in d if x > 0)
    try:
        sp = float(sps.binomtest(pos, nz, 0.5).pvalue)
    except Exception:
        sp = None
    obs_mean = sum(d) / nz
    rng = np.random.default_rng(SEED + 17)
    arr = np.array(d)
    cnt = 0
    for _ in range(N_PERM):
        signs = rng.choice([-1.0, 1.0], size=nz)
        if abs(float(np.mean(arr * signs))) >= abs(obs_mean) - 1e-12:
            cnt += 1
    perm_p = (cnt + 1.0) / (N_PERM + 1.0)
    return dict(wilcoxon_p=round(wp, 6) if wp is not None else None,
                sign_test_p=round(sp, 6) if sp is not None else None,
                perm_mean_p=round(perm_p, 6), n_nonzero=nz)


# ---------------- sample flow ----------------
sample_flow = {}
for y in YEARS:
    sample_flow[y] = {}
    for sev in SEVS:
        grid = COUNTRIES
        n_total_present = sum(1 for g in COUNTRIES if panel[(y, g, sev)]["total"] is not None)
        n_zero = sum(1 for g in COUNTRIES if panel[(y, g, sev)]["zero_report"])
        n_valid = sum(1 for g in COUNTRIES if panel[(y, g, sev)]["valid"])
        n_flag_cy = sum(1 for g in COUNTRIES if panel[(y, g, sev)]["n_flag_cells"] > 0)
        comps = [panel[(y, g, sev)]["completeness"] for g in COUNTRIES if panel[(y, g, sev)]["valid"]]
        thr_counts = {}
        thr_lists = {}
        for t in COMP_THRESHOLDS:
            lst = sorted([g for g in COUNTRIES if panel[(y, g, sev)]["valid"] and panel[(y, g, sev)]["completeness"] >= t - 1e-12])
            thr_counts[str(t)] = len(lst)
            thr_lists[str(t)] = lst
        main_n = sum(1 for g in COUNTRIES if is_main(sev, panel[(y, g, sev)]))
        sample_flow[y][sev] = dict(
            grid=len(grid), n_total_present=n_total_present, n_zero_zero_report=n_zero,
            n_valid=n_valid, n_missing=len(grid) - n_total_present,
            n_flagged_country_years=n_flag_cy,
            completeness_median=round(st.median(comps), 4) if comps else None,
            completeness_min=round(min(comps), 4) if comps else None,
            completeness_max=round(max(comps), 4) if comps else None,
            threshold_counts=thr_counts, threshold_countries=thr_lists,
            n_main=main_n,
            main_countries=sorted([g for g in COUNTRIES if is_main(sev, panel[(y, g, sev)])]),
            zero_countries=sorted([g for g in COUNTRIES if panel[(y, g, sev)]["zero_report"]]),
            missing_countries=sorted([g for g in COUNTRIES if panel[(y, g, sev)]["total"] is None]),
        )

# ---------------- composition ----------------
def composition(sev, y, country_list, denom="sum21"):
    cats = {}
    for m in MATS:
        vals = []
        for g in country_list:
            p = panel[(y, g, sev)]
            den = p["sum21"] if denom == "sum21" else p["total"]
            if den and den > 0:
                vals.append(p["counts"][m] / den)
        if not vals:
            cats[m] = None
            continue
        med, q1, q3 = q4(vals)
        rng = np.random.default_rng(SEED + 3)
        lo, hi = boot_stat(vals, st.median, rng)
        cats[m] = dict(
            median_pp=pct(med), q1_pp=pct(q1), q3_pp=pct(q3),
            min_pp=pct(min(vals)), max_pp=pct(max(vals)),
            mean_pp=pct(st.mean(vals)),
            n_positive=sum(1 for v in vals if v > 0),
            n_zero=sum(1 for v in vals if v <= 0),
            boot_ci_low_pp=pct(lo), boot_ci_high_pp=pct(hi),
            n=len(vals),
        )
    ranked = sorted([(m, cats[m]["median_pp"]) for m in MATS if cats[m]], key=lambda x: -x[1])
    return dict(n=len(country_list), countries=sorted(country_list), denominator=denom,
                categories=cats, ranked=ranked)


composition_out = {}
for y in MAIN_YEARS:
    composition_out[y] = {}
    for sev in SEVS:
        main_countries = [g for g in COUNTRIES if is_main(sev, panel[(y, g, sev)])]
        valid_countries = [g for g in COUNTRIES if panel[(y, g, sev)]["valid"]]
        composition_out[y][sev] = dict(
            main=composition(sev, y, main_countries, "sum21"),
            all_valid=composition(sev, y, valid_countries, "sum21"),
        )

# ---------------- paired FAT minus D_GE4 within same country-year ----------------
def paired_diff(y, comp_thr=COMP_MAIN, fat_min=FAT_MIN_MAIN, label="main"):
    pairs = []
    for g in COUNTRIES:
        pg = panel[(y, g, "D_GE4")]
        pf = panel[(y, g, "FAT")]
        if not (pg["valid"] and pf["valid"]):
            continue
        if pg["completeness"] < comp_thr - 1e-12 or pf["completeness"] < comp_thr - 1e-12:
            continue
        if pf["total"] < fat_min:
            continue
        if pg["n_flag_cells"] > 0 or pf["n_flag_cells"] > 0:
            continue
        pairs.append(g)
    pairs = sorted(pairs)
    cats = {}
    for m in MATS:
        diffs = [(panel[(y, g, "FAT")]["counts"][m] / panel[(y, g, "FAT")]["sum21"]) -
                 (panel[(y, g, "D_GE4")]["counts"][m] / panel[(y, g, "D_GE4")]["sum21"]) for g in pairs]
        if not diffs:
            cats[m] = None
            continue
        med, q1, q3 = q4(diffs)
        rng = np.random.default_rng(SEED + 5)
        lo, hi = boot_stat(diffs, st.median, rng)
        tst = paired_tests(diffs)
        cats[m] = dict(
            median_pp=pct(med), q1_pp=pct(q1), q3_pp=pct(q3),
            mean_pp=pct(st.mean(diffs)),
            n_positive=sum(1 for x in diffs if x > 1e-12),
            n_negative=sum(1 for x in diffs if x < -1e-12),
            n_zero=sum(1 for x in diffs if abs(x) <= 1e-12),
            boot_ci_low_pp=pct(lo), boot_ci_high_pp=pct(hi),
            n_pairs=len(diffs),
            **tst,
        )
    # BH across 21 categories
    pv = [cats[m]["wilcoxon_p"] if cats[m] else None for m in MATS]
    qv = bh_q(pv)
    for i, m in enumerate(MATS):
        if cats[m]:
            cats[m]["bh_q_wilcoxon"] = round(qv[i], 6) if qv[i] is not None else None
    ranked = sorted([(m, cats[m]["median_pp"]) for m in MATS if cats[m]], key=lambda x: -x[1])
    ranked_abs = sorted([(m, cats[m]["median_pp"]) for m in MATS if cats[m]], key=lambda x: -abs(x[1]))
    return dict(sample=label, year=y, n_pairs=len(pairs), countries=pairs,
                categories=cats, ranked=ranked, ranked_abs=ranked_abs)


paired_out = {}
for y in MAIN_YEARS:
    paired_out[y] = dict(
        main=paired_diff(y, COMP_MAIN, FAT_MIN_MAIN, "main_comp90_fat20"),
        all_valid=paired_diff(y, 0.0, 0, "all_valid"),
        comp80=paired_diff(y, 0.80, FAT_MIN_MAIN, "comp80_fat20"),
        comp85=paired_diff(y, 0.85, FAT_MIN_MAIN, "comp85_fat20"),
        comp95=paired_diff(y, 0.95, FAT_MIN_MAIN, "comp95_fat20"),
        fat0=paired_diff(y, COMP_MAIN, 0, "comp90_fat0"),
        fat10=paired_diff(y, COMP_MAIN, 10, "comp90_fat10"),
        fat30=paired_diff(y, COMP_MAIN, 30, "comp90_fat30"),
        fat50=paired_diff(y, COMP_MAIN, 50, "comp90_fat50"),
    )

# ---------------- change 2014 -> 2024 within country ----------------
def change_1424(sev, comp_thr=COMP_MAIN, fat_min=FAT_MIN_MAIN):
    common = []
    for g in COUNTRIES:
        p14 = panel[("2014", g, sev)]
        p24 = panel[("2024", g, sev)]
        if not (p14["valid"] and p24["valid"]):
            continue
        if not (is_main(sev, p14, comp_thr, fat_min) and is_main(sev, p24, comp_thr, fat_min)):
            continue
        common.append(g)
    common = sorted(common)
    cats = {}
    for m in MATS:
        diffs = [(panel[("2024", g, sev)]["counts"][m] / panel[("2024", g, sev)]["sum21"]) -
                 (panel[("2014", g, sev)]["counts"][m] / panel[("2014", g, sev)]["sum21"]) for g in common]
        if not diffs:
            cats[m] = None
            continue
        med, q1, q3 = q4(diffs)
        rng = np.random.default_rng(SEED + 7)
        lo, hi = boot_stat(diffs, st.median, rng)
        tst = paired_tests(diffs)
        cats[m] = dict(
            median_pp=pct(med), q1_pp=pct(q1), q3_pp=pct(q3), mean_pp=pct(st.mean(diffs)),
            n_up=sum(1 for x in diffs if x > 1e-12), n_down=sum(1 for x in diffs if x < -1e-12),
            n_zero=sum(1 for x in diffs if abs(x) <= 1e-12),
            boot_ci_low_pp=pct(lo), boot_ci_high_pp=pct(hi), n_pairs=len(diffs), **tst,
        )
    pv = [cats[m]["wilcoxon_p"] if cats[m] else None for m in MATS]
    qv = bh_q(pv)
    for i, m in enumerate(MATS):
        if cats[m]:
            cats[m]["bh_q_wilcoxon"] = round(qv[i], 6) if qv[i] is not None else None
    ranked = sorted([(m, cats[m]["median_pp"]) for m in MATS if cats[m]], key=lambda x: -abs(x[1]))
    return dict(severity=sev, n_pairs=len(common), countries=common, categories=cats, ranked_abs=ranked)


change_out = {}
for sev in SEVS:
    change_out[sev] = dict(
        main=change_1424(sev, COMP_MAIN, FAT_MIN_MAIN),
        all_valid=change_1424(sev, 0.0, 0),
    )

# ---------------- sensitivity: thresholds table ----------------
key_cats = dict(
    D_GE4=["MAT_0100", "MAT_1400", "MAT_1100", "MAT_0200", "MAT_0600"],
    FAT=["MAT_1200", "MAT_0100", "MAT_1400", "MAT_0900", "MAT_1800"],
)
sens_comp = {}
for t in COMP_THRESHOLDS + (0.0,):
    key = "all_valid" if t == 0.0 else str(t)
    sens_comp[key] = {}
    for sev in SEVS:
        ctry = sorted([g for g in COUNTRIES if is_main(sev, panel[("2024", g, sev)], t, FAT_MIN_MAIN)])
        comp = composition(sev, "2024", ctry, "sum21")
        sens_comp[key][sev] = dict(
            n=len(ctry), countries=ctry,
            medians_pp={m: comp["categories"][m]["median_pp"] for m in MATS},
            key_medians_pp={m: comp["categories"][m]["median_pp"] for m in key_cats[sev]},
        )

sens_fat = {}
for fmin in FAT_THRESHOLDS:
    ctry = sorted([g for g in COUNTRIES if is_main("FAT", panel[("2024", g, "FAT")], COMP_MAIN, fmin)])
    comp = composition("FAT", "2024", ctry, "sum21")
    pd = paired_diff("2024", COMP_MAIN, fmin, "comp90_fat%d" % fmin)
    sens_fat[str(fmin)] = dict(
        n_fat=len(ctry), fat_countries=ctry,
        n_pairs=pd["n_pairs"], pairs=pd["countries"],
        fat_medians_pp={m: comp["categories"][m]["median_pp"] for m in MATS},
        fat_key_medians_pp={m: comp["categories"][m]["median_pp"] for m in key_cats["FAT"]},
        paired_medians_pp={m: (pd["categories"][m]["median_pp"] if pd["categories"][m] else None) for m in MATS},
    )

# denominator sensitivity (TOTAL vs SUM21) for 2024 main samples
denom_sens = {}
for sev in SEVS:
    ctry = [g for g in COUNTRIES if is_main(sev, panel[("2024", g, sev)])]
    c21 = composition(sev, "2024", ctry, "sum21")
    ctot = composition(sev, "2024", ctry, "total")
    denom_sens[sev] = dict(
        n=len(ctry),
        sum21_medians_pp={m: c21["categories"][m]["median_pp"] for m in MATS},
        total_medians_pp={m: ctot["categories"][m]["median_pp"] for m in MATS},
        completeness_of_sample_median=round(st.median([panel[("2024", g, sev)]["completeness"] for g in ctry]), 4) if ctry else None,
    )

# EU27 official aggregate reference
eu27 = {}
for y in MAIN_YEARS:
    eu27[y] = {}
    for sev in SEVS:
        tot, _ = cell("TOTAL", sev, "EU27_2020", y)
        cnts = {m: cell(m, sev, "EU27_2020", y)[0] or 0.0 for m in MATS}
        s21 = sum(cnts.values())
        flags = Counter()
        for m in ["TOTAL"] + MATS:
            _, fl = cell(m, sev, "EU27_2020", y)
            if fl:
                flags[fl] += 1
        eu27[y][sev] = dict(
            total=tot, sum21=s21,
            completeness=round(s21 / tot, 4) if tot else None,
            shares_pp={m: round(100 * cnts[m] / s21, 4) for m in MATS} if s21 else None,
            flags=dict(flags),
        )

# annual descriptive series (threshold-qualified, flag years noted)
annual = {}
for y in YEARS:
    annual[y] = {}
    for sev in SEVS:
        ctry = sorted([g for g in COUNTRIES if panel[(y, g, sev)]["valid"]
                       and panel[(y, g, sev)]["completeness"] >= COMP_MAIN - 1e-12
                       and (sev != "FAT" or panel[(y, g, sev)]["total"] >= FAT_MIN_MAIN)])
        med = {}
        for m in MATS:
            vals = [panel[(y, g, sev)]["counts"][m] / panel[(y, g, sev)]["sum21"] for g in ctry]
            med[m] = pct(st.median(vals)) if vals else None
        annual[y][sev] = dict(
            n=len(ctry), countries=ctry,
            n_flagged=sum(1 for g in ctry if panel[(y, g, sev)]["n_flag_cells"] > 0),
            flagged_countries=sorted([g for g in ctry if panel[(y, g, sev)]["n_flag_cells"] > 0]),
            medians_pp=med,
        )

# flags summary
flags_summary = {}
for y in YEARS:
    by_type = Counter()
    geos = set()
    for k, sidx in S.items():
        if k[7] in COUNTRIES and k[8] == y:
            by_type[sidx] += 1
            geos.add(k[7])
    flags_summary[y] = dict(total=sum(by_type.values()), by_type=dict(by_type), n_geos=len(geos))

# ---------------- CSV outputs ----------------
# panel CSV
with (S2 / "matagent_panel.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    header = ["year", "geo", "severity", "total", "sum21", "completeness", "valid", "zero_report",
              "n_missing_mat", "n_flag_cells"] + MATS
    w.writerow(header)
    for y in YEARS:
        for g in COUNTRIES:
            for sev in SEVS:
                p = panel[(y, g, sev)]
                row = [y, g, sev, p["total"], round(p["sum21"], 1),
                       round(p["completeness"], 6) if p["completeness"] is not None else None,
                       int(p["valid"]), int(p["zero_report"]), p["n_missing_mat"], p["n_flag_cells"]]
                row += [p["counts"][m] for m in MATS]
                w.writerow(row)


def write_comp_csv(path, blocks):
    """blocks: list of (label, comp_dict)."""
    cols = []
    for label, comp in blocks:
        for m in MATS:
            cols.append((label, m))
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["matagent", "label_en"] + ["%s_%s" % (lab, m) for lab, m in cols])
        for m in MATS:
            row = [m, MAT_LABEL[m]]
            for lab, comp in blocks:
                c = comp["categories"][m]
                row.append(c["median_pp"] if c else None)
            w.writerow(row)


write_comp_csv(S2 / "matagent_composition_2014_2024.csv", [
    ("ge4_2014_main", composition_out["2014"]["D_GE4"]["main"]),
    ("ge4_2024_main", composition_out["2024"]["D_GE4"]["main"]),
    ("fat_2014_main", composition_out["2014"]["FAT"]["main"]),
    ("fat_2024_main", composition_out["2024"]["FAT"]["main"]),
    ("ge4_2024_allvalid", composition_out["2024"]["D_GE4"]["all_valid"]),
    ("fat_2024_allvalid", composition_out["2024"]["FAT"]["all_valid"]),
])

with (S2 / "matagent_paired_diff_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["matagent", "label_en",
                "main2014_median_pp", "main2014_n_pos", "main2014_n_neg", "main2014_wilcoxon_p", "main2014_bh_q",
                "main2024_median_pp", "main2024_n_pos", "main2024_n_neg", "main2024_wilcoxon_p", "main2024_bh_q",
                "allvalid2014_median_pp", "allvalid2024_median_pp"])
    for m in MATS:
        c14 = paired_out["2014"]["main"]["categories"][m]
        c24 = paired_out["2024"]["main"]["categories"][m]
        a14 = paired_out["2014"]["all_valid"]["categories"][m]
        a24 = paired_out["2024"]["all_valid"]["categories"][m]
        w.writerow([m, MAT_LABEL[m],
                    c14["median_pp"] if c14 else None, c14["n_positive"] if c14 else None,
                    c14["n_negative"] if c14 else None, c14["wilcoxon_p"] if c14 else None,
                    c14["bh_q_wilcoxon"] if c14 else None,
                    c24["median_pp"] if c24 else None, c24["n_positive"] if c24 else None,
                    c24["n_negative"] if c24 else None, c24["wilcoxon_p"] if c24 else None,
                    c24["bh_q_wilcoxon"] if c24 else None,
                    a14["median_pp"] if a14 else None, a24["median_pp"] if a24 else None])

with (S2 / "matagent_change_2014_2024.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["severity", "matagent", "label_en", "main_median_change_pp", "main_n_up", "main_n_down",
                "main_wilcoxon_p", "main_bh_q", "allvalid_median_change_pp"])
    for sev in SEVS:
        for m in MATS:
            c = change_out[sev]["main"]["categories"][m]
            a = change_out[sev]["all_valid"]["categories"][m]
            w.writerow([sev, m, MAT_LABEL[m],
                        c["median_pp"] if c else None, c["n_up"] if c else None, c["n_down"] if c else None,
                        c["wilcoxon_p"] if c else None, c["bh_q_wilcoxon"] if c else None,
                        a["median_pp"] if a else None])

# ---------------- write results JSON ----------------
out = dict(
    meta=dict(
        dataset="hsw_ph3_09",
        title=d.get("label"),
        doi="10.2908/HSW_PH3_09",
        api_updated=d.get("updated"),
        unit="NR", sex="T", age="TOTAL", nace_r2="TOTAL",
        years=YEARS, main_years=list(MAIN_YEARS),
        n_countries=len(COUNTRIES), countries=COUNTRIES,
        n_matagent=len(MATS), matagent=MATS, matagent_labels=MAT_LABEL,
        main_rules=dict(
            denominator="share of 21 MAT sum (sum21)",
            completeness_rule="completeness = sum21 / TOTAL >= %.2f" % COMP_MAIN,
            fat_rule="FAT additionally TOTAL >= %d" % FAT_MIN_MAIN,
            flags_rule="exclude country-years with any status flag (none in 2014/2024)",
            bootstrap=dict(B=B, seed=SEED, unit="country"),
            permutation=dict(N=N_PERM),
            main_years=list(MAIN_YEARS),
        ),
    ),
    checks_passed=checks, fails=fails,
    sample_flow=sample_flow,
    composition=composition_out,
    paired_fat_minus_ge4=paired_out,
    change_2014_2024=change_out,
    sensitivity=dict(completeness_thresholds=sens_comp, fat_count_thresholds=sens_fat,
                     denominator=denom_sens, eu27_reference=eu27),
    annual_series=annual,
    flags=flags_summary,
)
(S2 / "results_stage2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- console summary ----------------
print("ASSERTIONS", checks, "FAILS", len(fails), fails[:5])
for y in MAIN_YEARS:
    for sev in SEVS:
        c = composition_out[y][sev]["main"]
        print("COMP", y, sev, "main n=", c["n"], "top5=", c["ranked"][:5], "bottom3=", c["ranked"][-3:])
        av = composition_out[y][sev]["all_valid"]
        print("  all-valid n=", av["n"], "top5=", av["ranked"][:5])
for y in MAIN_YEARS:
    for lab in ("main", "all_valid"):
        pd = paired_out[y][lab]
        print("PAIR", y, lab, "n=", pd["n_pairs"], "top_abs=", [(m, pd["categories"][m]["median_pp"], pd["categories"][m]["n_positive"], pd["categories"][m]["wilcoxon_p"]) for m, _ in pd["ranked_abs"][:6]])
for sev in SEVS:
    ch = change_out[sev]["main"]
    print("CHANGE", sev, "n=", ch["n_pairs"], "top_abs=", [(m, ch["categories"][m]["median_pp"], ch["categories"][m]["n_up"], ch["categories"][m]["n_down"], ch["categories"][m]["wilcoxon_p"]) for m, _ in ch["ranked_abs"][:6]])
for t in ["all_valid", "0.8", "0.85", "0.9", "0.95"]:
    print("SENS comp", t, "ge4 n=", sens_comp[t]["D_GE4"]["n"], sens_comp[t]["D_GE4"]["key_medians_pp"], "fat n=", sens_comp[t]["FAT"]["n"], sens_comp[t]["FAT"]["key_medians_pp"])
for fmin in ["0", "10", "20", "30", "50"]:
    print("SENS fat", fmin, "n_fat=", sens_fat[fmin]["n_fat"], "n_pairs=", sens_fat[fmin]["n_pairs"], sens_fat[fmin]["fat_key_medians_pp"], sens_fat[fmin]["paired_medians_pp"]["MAT_1200"])
print("EU27 2024", {sev: (eu27["2024"][sev]["completeness"], eu27["2024"][sev]["flags"]) for sev in SEVS})
print("DENOM", {sev: denom_sens[sev]["completeness_of_sample_median"] for sev in SEVS})
print("ANNUAL main n D_GE4", [(y, annual[y]["D_GE4"]["n"], annual[y]["D_GE4"]["n_flagged"]) for y in YEARS])
print("ANNUAL main n FAT", [(y, annual[y]["FAT"]["n"], annual[y]["FAT"]["n_flagged"]) for y in YEARS])
